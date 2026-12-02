"""Dev tool (v2.3.7): simulate a small / zoomed phone viewport and screenshot the study card stages.
Usage: python -m http.server 8765, then python scripts/sim_phone.py 320 615 tag
Needs: pip install playwright (uses the installed Chrome). Screenshots go to _logs/shots/ (gitignored).
The user's mother's phone (display zoom) is about 320 x 615 CSS px."""
import json
import os
import sys
from playwright.sync_api import sync_playwright

W, H, TAG = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "_logs", "shots") + "/"
os.makedirs(OUT, exist_ok=True)
store = {"learn": None, "prefs": {"nameSet": "en_ZA", "autoplay": False, "intros": True, "welcomeDone": True,
         "surveyDone": True, "area": "george", "level": "new", "privacy": None, "theme": "black"}, "recs": {}, "streak": {"run": 0, "best": 0}}

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": W, "height": H}, device_scale_factor=3, is_mobile=True, has_touch=True,
                        color_scheme="dark")
    ctx.add_init_script(f"""if (!localStorage.getItem('bird-sounds-v1')) {{
      const s = {json.dumps(store)}; delete s.learn; delete s.prefs.privacy;
      localStorage.setItem('bird-sounds-v1', JSON.stringify(s)); }}""")
    pg = ctx.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("http://localhost:8765/")
    pg.wait_for_timeout(2500)
    shots = {"intro": 0, "pick": 0, "graded": 0, "guess": 0, "revealed": 0}
    for i in range(40):
        card = pg.eval_on_selector("#card", "c => c.className")
        label = pg.inner_text("#cardLabel")
        acts = pg.inner_text("#actions")
        if "Got it" in acts:
            if shots["intro"] < 1:
                pg.screenshot(path=f"{OUT}{TAG}_intro.png"); shots["intro"] += 1
            pg.click("[data-act=introDone]")
        elif "picking" in card and pg.query_selector("[data-choice]"):
            if shots["pick"] < 2:
                pg.screenshot(path=f"{OUT}{TAG}_pick{shots['pick']}.png"); shots["pick"] += 1
            pg.click("[data-choice]")
            pg.wait_for_timeout(900)
            if shots["graded"] < 2:
                pg.screenshot(path=f"{OUT}{TAG}_graded{shots['graded']}.png"); shots["graded"] += 1
            pg.click("[data-act=next]")
        elif "Show the bird" in acts:
            if shots["guess"] < 1:
                pg.screenshot(path=f"{OUT}{TAG}_guess.png"); shots["guess"] += 1
            pg.click("[data-act=reveal]")
            pg.wait_for_timeout(900)
            if shots["revealed"] < 1:
                pg.screenshot(path=f"{OUT}{TAG}_revealed.png"); shots["revealed"] += 1
            pg.click("[data-act=got]")
        elif "Next bird" in acts:
            pg.click("[data-act=next]")
        elif "Done listening" in acts:
            pg.click("[data-act=compared]")
        else:
            pg.click("[data-act]")
        pg.wait_for_timeout(500)
        if all(v >= 1 for k, v in shots.items() if k != "guess") and shots["pick"] >= 2:
            break
    print(TAG, shots, "errors:", errs[:3])
    b.close()
