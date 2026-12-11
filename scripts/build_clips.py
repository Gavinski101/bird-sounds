"""Short, compressed copies of each bird's study recordings, to host with the app (plan 2026-12-10).

Why: xeno-canto's original files are ~24 KB per second of sound and people listen ~8 s, so on slow
lines sounds start late and saving a study set for offline use is ~165 MB. A 12 s mono copy at a
low bitrate is several times smaller and can be served from GitHub Pages.

Licences: only recordings that allow changes (CC BY-NC-SA, BY, BY-SA, CC0 and BY-NC). BY-NC-ND
recordings are never altered; those birds keep streaming from xeno-canto. Copies keep the
original's licence and credit (the app shows them) and are marked as shortened and compressed.

Which recordings: per bird, the first 2 allowed ones in calls.json order that nobody has flagged
or rated 1-2 stars and that aren't often answered wrong (shared scores, rec_scores() in Supabase:
public totals, read with the app's public key).

Downloads go one at a time with a pause (--delay, default 15 s: about one card's worth of a
normal user), resume where they stopped, and stop at the first sign of being refused.

  python scripts/build_clips.py --plan               # list what would be fetched
  python scripts/build_clips.py --sample             # 20 test birds: fetch + all test encodings + comparison page
  python scripts/build_clips.py --fetch [--limit N]  # download originals into _cache/xc_orig/
  python scripts/build_clips.py --encode             # AAC 48 kbps copies into clips/ + data/clips.json

Chosen encoding (user 2026-12-10, by ear): AAC 48 kbps mono, 12 s with a 0.4 s fade-out. 32 kbps
sounded the same except Cape White-eye; 48 is the comfortable margin. AAC plays on every phone.
"""
import argparse
import html
import json
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CLIPS = ROOT / 'clips'
CLIP_ARGS = ['-c:a', 'aac', '-b:a', '48k']
ORIG = ROOT / '_cache' / 'xc_orig'
TEST = ROOT / '_cache' / 'clip_test'
LOGS = ROOT / '_logs'
CLIP_SECS = 12
ALLOWED = ('CC BY-NC-SA', 'CC BY-SA', 'CC BY-NC', 'CC BY', 'CC0')  # never ND
UA = 'BirdSoundsApp-build/1.0 (free non-commercial learning app; one file at a time)'
# Test encodings: (name, ffmpeg args, extension)
ENCODINGS = [
    ('aac32', ['-c:a', 'aac', '-b:a', '32k'], 'm4a'),
    ('aac48', ['-c:a', 'aac', '-b:a', '48k'], 'm4a'),
    ('aac64', ['-c:a', 'aac', '-b:a', '64k'], 'm4a'),
    ('opus32', ['-c:a', 'libopus', '-b:a', '32k'], 'webm'),
]
# Sample: high-pitched and tricky birds first (by English name, en_ZA), then common ones.
SAMPLE_NAMES = ['Southern Double-collared Sunbird', 'Malachite Sunbird', 'Amethyst Sunbird', 'Levaillant\'s Cisticola',
                'Zitting Cisticola', 'Cape White-eye', 'Bar-throated Apalis', 'Karoo Prinia', 'Cape Canary', 'Neddicky',
                'Fiery-necked Nightjar', 'Hadeda Ibis', 'Cape Robin-Chat', 'Cape Bulbul', 'Southern Boubou',
                'Red-eyed Dove', 'Cape Weaver', 'Olive Thrush', 'Sombre Greenbul', 'Knysna Turaco']


def log(msg):
    print(f'{datetime.now():%H:%M:%S} {msg}', flush=True)


def licence_ok(lic):
    lic = (lic or '').upper()
    return 'ND' not in lic and any(lic.startswith(a.upper()) for a in ALLOWED)


def shared_scores():
    cfg = (ROOT / 'js' / 'config.js').read_text(encoding='utf-8')
    url = re.search(r"SUPABASE_URL = '([^']+)'", cfg).group(1)
    key = re.search(r"SUPABASE_KEY = '([^']+)'", cfg).group(1)
    req = urllib.request.Request(f'{url}/rest/v1/rpc/rec_scores', data=b'{}', method='POST',
                                 headers={'apikey': key, 'Content-Type': 'application/json'})
    for attempt in range(5):  # Supabase sometimes answers 500 once; a retry a minute later works
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return {x['rec']: x for x in json.load(r)}
        except Exception as e:
            if attempt == 4:
                raise
            log(f'shared scores failed ({e}), retrying in 60 s')
            time.sleep(60)


def bad(score):
    if not score:
        return False
    if (score.get('flags') or 0) > 0 or (score.get('bad_votes') or 0) > 0:
        return True
    if score.get('avg_stars') is not None and float(score['avg_stars']) <= 2:
        return True
    ok, no = score.get('right_answers') or 0, score.get('wrong_answers') or 0
    return ok + no >= 5 and (ok + 0.6 * 5) / (ok + no + 5) < 0.3  # same as the app's "often answered wrong"


def plan(scores):
    calls = json.loads((ROOT / 'data' / 'calls.json').read_text(encoding='utf-8'))
    out = {}
    for bird, recs in calls.items():
        picks = [r for r in recs if r.get('xc') and licence_ok(r.get('lic')) and not bad(scores.get(str(r['xc'])))][:2]
        if picks:
            out[bird] = picks
    return out


def fetch(r, delay):
    """Original file for one recording (resumes: skips files already saved)."""
    ORIG.mkdir(parents=True, exist_ok=True)
    path = ORIG / f"{r['xc']}.mp3"
    if path.exists() and path.stat().st_size > 1000:
        return path, False
    req = urllib.request.Request(f"https://xeno-canto.org/{r['xc']}/download", headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=120) as res:
        ctype = res.headers.get('content-type', '')
        data = res.read()
    if 'text/html' in ctype or len(data) < 1000:
        raise RuntimeError(f"xeno-canto answered with a page instead of audio for XC{r['xc']} ({ctype}): stopping, not retrying")
    tmp = path.with_suffix('.part')
    tmp.write_bytes(data)
    tmp.replace(path)
    time.sleep(delay)
    return path, True


def encode(src, dst, args):
    dst.parent.mkdir(parents=True, exist_ok=True)
    fade = CLIP_SECS - 0.4
    # -vn / -map: some originals carry a cover picture, which ffmpeg otherwise treats as video
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-map', '0:a:0', '-vn', '-t', str(CLIP_SECS), '-ac', '1',
           '-af', f'afade=t=out:st={fade}:d=0.4', *args, '-map_metadata', '-1', str(dst)]
    subprocess.run(cmd, check=True)
    return dst.stat().st_size


def sample(picks, delay):
    species = json.loads((ROOT / 'data' / 'species.json').read_text(encoding='utf-8'))['species']
    by_name = {s['names'].get('en_ZA', ''): s for s in species}
    rows = []
    for name in SAMPLE_NAMES:
        sp = by_name.get(name)
        if not sp or sp['id'] not in picks:
            print('  skip (no allowed recording):', name)
            continue
        r = picks[sp['id']][0]
        src, new = fetch(r, delay)
        print(f"  {name}: XC{r['xc']} {r['secs']} s {r['lic']} {'downloaded' if new else 'already here'}")
        row = {'name': name, 'r': r, 'orig': src, 'orig_kb': src.stat().st_size / 1024, 'enc': []}
        for tag, args, ext in ENCODINGS:
            dst = TEST / f"{r['xc']}.{tag}.{ext}"
            row['enc'].append((tag, dst, encode(src, dst, args) / 1024))
        rows.append(row)
    write_page(rows)


def write_page(rows):
    LOGS.mkdir(exist_ok=True)
    out = LOGS / f"{datetime.now():%Y%m%d_%Hh%M}_Clip_compression_test.html"
    tot = {'orig': sum(r['orig_kb'] for r in rows)}
    for tag, _, _ in ENCODINGS:
        tot[tag] = sum(kb for r in rows for t, _, kb in r['enc'] if t == tag)
    def player(path, label, kb):
        return f'<div class="p"><b>{label}</b> <span>{kb:.0f} KB</span><audio controls preload="none" src="{path.as_uri()}"></audio></div>'
    body = []
    for r in rows:
        rec = r['r']
        cells = [player(r['orig'], f"Original ({rec['secs']} s)", r['orig_kb'])]
        cells += [player(p, f'{t} ({CLIP_SECS} s)', kb) for t, p, kb in r['enc']]
        body.append(f"<section><h2>{html.escape(r['name'])}</h2><p class=m>XC{rec['xc']} · {html.escape(rec['rec'])} · {html.escape(rec['lic'])}</p>{''.join(cells)}</section>")
    summary = ' · '.join([f"original {tot['orig'] / 1024:.1f} MB"] + [f"{t} {tot[t] / 1024:.2f} MB" for t, _, _ in ENCODINGS])
    out.write_text(f"""<!doctype html><meta charset=utf-8><title>Clip compression test</title>
<style>body{{font:15px system-ui;margin:20px;max-width:900px;background:#111;color:#eee}}section{{border-top:1px solid #333;padding:10px 0}}
h2{{margin:0;font-size:17px}}.m{{color:#999;margin:2px 0 8px;font-size:13px}}.p{{display:inline-block;margin:4px 12px 4px 0}}
.p b{{display:inline-block;width:110px}}.p span{{color:#9c9;display:inline-block;width:60px}}audio{{height:32px;vertical-align:middle}}</style>
<h1>Clip compression test</h1><p>{len(rows)} birds. Totals: {summary}.</p>
<p>Listen to the high birds first (sunbirds, cisticolas, white-eye): do the small versions still sound like the bird? Opus may not play on older iPhones; AAC (m4a) plays everywhere.</p>
{''.join(body)}""", encoding='utf-8')
    print('comparison page:', out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--plan', action='store_true')
    ap.add_argument('--sample', action='store_true')
    ap.add_argument('--fetch', action='store_true')
    ap.add_argument('--encode', action='store_true')
    ap.add_argument('--limit', type=int, default=0)
    ap.add_argument('--delay', type=float, default=15)
    a = ap.parse_args()
    scores = shared_scores()
    picks = plan(scores)
    recs = [r for rs in picks.values() for r in rs]
    print(f'{len(picks)} birds, {len(recs)} recordings allowed and not voted bad; {sum(1 for r in recs if (ORIG / (str(r["xc"]) + ".mp3")).exists())} already downloaded')
    if a.encode:
        made = 0
        for r in recs:
            src = ORIG / f"{r['xc']}.mp3"
            dst = CLIPS / f"{r['xc']}.m4a"
            if src.exists() and not (dst.exists() and dst.stat().st_size > 1000):  # empty = an earlier failed try
                try:
                    encode(src, dst, CLIP_ARGS)
                    made += 1
                except subprocess.CalledProcessError:  # that recording keeps streaming from xeno-canto
                    dst.unlink(missing_ok=True)
                    log(f'  could not encode XC{r["xc"]}: left out')
        manifest = {}
        secs = {str(r['xc']): r['secs'] for rs in json.loads((ROOT / 'data' / 'calls.json').read_text(encoding='utf-8')).values() for r in rs if r.get('xc')}
        for f in sorted(CLIPS.glob('*.m4a')):
            manifest[f.stem] = {'s': min(CLIP_SECS, secs.get(f.stem, CLIP_SECS))}
        (ROOT / 'data' / 'clips.json').write_text(json.dumps(manifest, separators=(',', ':')), encoding='utf-8')
        total = sum(f.stat().st_size for f in CLIPS.glob('*.m4a'))
        log(f'encoded {made} new; {len(manifest)} clips, {total / 1e6:.1f} MB in clips/')
    elif a.sample:
        sample(picks, a.delay)
    elif a.fetch:
        species = json.loads((ROOT / 'data' / 'species.json').read_text(encoding='utf-8'))['species']
        names = {x['id']: x['names'].get('en_ZA', x['id']) for x in species}
        items = [(bird, r) for bird, rs in picks.items() for r in rs]
        have = lambda r: (ORIG / f"{r['xc']}.mp3").exists()
        todo = [(b, r) for b, r in items if not have(r)]
        log(f'start: {len(items) - len(todo)} of {len(items)} already here, {len(todo)} to go, one every {a.delay:g} s')
        done = 0
        for i, (bird, r) in enumerate(todo, 1):
            try:
                path, new = fetch(r, a.delay)
            except RuntimeError as e:
                log(f'STOPPED: {e}')
                return 3  # refused: anything restarting this script must not try again
            except Exception as e:  # network hiccup: note it, carry on (retried next run)
                log(f'  failed XC{r["xc"]} {names.get(bird, bird)}: {e}')
                time.sleep(a.delay)
                continue
            done += 1
            left = (len(todo) - i) * (a.delay + 1) / 60
            log(f'  {len(items) - len(todo) + i}/{len(items)}  XC{r["xc"]}  {names.get(bird, bird)}  {path.stat().st_size // 1024} KB  ~{left // 60:.0f} h {left % 60:.0f} min left')
            if a.limit and done >= a.limit:
                break
        log(f'done: {done} downloaded this run')

if __name__ == '__main__':
    sys.exit(main())
