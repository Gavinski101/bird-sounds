// App shell and data: network first (so updates arrive), cache as the offline fallback.
// Photos: served from the media cache filled by "Download for offline", else network.
// Audio is not handled here; the app plays offline audio from blob URLs itself.
const SHELL = 'bird-sounds-shell-v2.5.6';
const MEDIA = 'bird-sounds-media';
const PHOTOS = 'bird-sounds-photos';
const PHOTO_HOST = 'inaturalist-open-data.s3.amazonaws.com';
const PHOTO_MAX = 600; // oldest dropped beyond this (answer photos ~100 KB, thumbnails ~25 KB)
const FILES = [
  './',
  'index.html',
  'styles.css',
  'js/app.js',
  'js/learn.js',
  'js/sync.js',
  'js/config.js',
  'data/species.json',
  'data/calls.json',
  'data/areas.json',
  'data/guide.json',
  'data/habitats.json',
  'data/clips.json',
  'manifest.webmanifest',
  'icons/icon.svg?v=2',
  'icons/icon-192.png?v=2',
  'icons/icon-512.png?v=2',
  'icons/icon-180.png?v=2',
];

self.addEventListener('install', (e) => {
  e.waitUntil(caches.open(SHELL).then((c) => c.addAll(FILES.map((f) => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k.startsWith('bird-sounds-shell-') && k !== SHELL).map((k) => caches.delete(k))))
      .then(() => self.clients.claim()),
  );
});

self.addEventListener('fetch', (e) => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);

  // Our short recording copies (v2.4.8): left to the browser (no respondWith: iPhones won't play
  // media through a service worker reliably) and not copied into the app-shell cache; the app
  // keeps its own saved copies in the media cache and plays those as blobs.
  if (url.origin === location.origin && url.pathname.includes('/clips/')) return;

  if (url.origin === location.origin) {
    // no-cache: always revalidate with the server, so app files from different versions
    // never mix (GitHub Pages lets browsers reuse files for 10 minutes otherwise).
    e.respondWith(
      fetch(req, { cache: 'no-cache' })
        .then((res) => {
          if (res.ok) {
            const copy = res.clone();
            caches.open(SHELL).then((c) => c.put(req, copy));
          }
          return res;
        })
        .catch(() => caches.match(req, { ignoreSearch: true }).then((hit) => hit || caches.match('index.html'))),
    );
    return;
  }

  // Bird photos (v2.1.1): every photo seen is kept in PHOTOS, so it shows at once next time,
  // also in later sessions. iNat's bucket sends no Cache-Control, so the browser cache alone
  // kept them only as long as it guessed. CORS fetch: a real response, not an opaque one
  // (opaque entries count as ~7 MB each against the storage quota in Chrome).
  if (req.destination === 'image' && url.hostname === PHOTO_HOST) {
    e.respondWith((async () => {
      const hit = await caches.match(req.url);
      if (hit) return hit;
      try {
        const res = await fetch(req.url, { mode: 'cors', credentials: 'omit' });
        if (res.ok) {
          const copy = res.clone();
          e.waitUntil(caches.open(PHOTOS).then((c) => c.put(req.url, copy)).then(trimPhotos));
        }
        return res;
      } catch {
        return fetch(req);
      }
    })());
    return;
  }

  if (req.destination === 'image') {
    e.respondWith(
      caches.open(MEDIA).then((c) => c.match(req.url)).then((hit) => hit || fetch(req)),
    );
  }
});

async function trimPhotos() {
  const c = await caches.open(PHOTOS);
  const keys = await c.keys();
  for (const k of keys.slice(0, Math.max(0, keys.length - PHOTO_MAX))) await c.delete(k);
}

// Offline download in the background (v2.4.5, Android / desktop Chrome): the browser keeps
// downloading after the app closes; finished files go into the media cache here. Range answers
// (206 = only the playing part) are stored as normal responses marked x-part, like the app does.
self.addEventListener('backgroundfetchsuccess', (e) => e.waitUntil(saveBackground(e, true)));
self.addEventListener('backgroundfetchfail', (e) => e.waitUntil(saveBackground(e, false)));
self.addEventListener('backgroundfetchclick', (e) => e.waitUntil(self.clients.openWindow('./')));

async function saveBackground(e, ok) {
  const cache = await caches.open(MEDIA);
  let saved = 0;
  for (const rec of await e.registration.matchAll()) {
    try {
      const res = await rec.responseReady;
      if (!res || !res.ok) continue;
      const blob = await res.blob();
      const want = +(/bytes=0-(\d+)/.exec(rec.request.headers.get('range') || '') || [])[1] + 1 || 0;
      const headers = { 'content-type': res.headers.get('content-type') || blob.type || 'audio/mpeg', 'content-length': String(blob.size) };
      if (res.status === 206 && !(want && blob.size < want)) headers['x-part'] = '1';
      await cache.put(rec.request.url, new Response(blob, { headers }));
      saved++;
    } catch { /* that file failed: the app tries it again later */ }
  }
  try { await e.updateUI({ title: ok ? 'Bird Sounds: saved for offline' : `Bird Sounds: saved ${saved} files (some failed, the app retries later)` }); } catch { /* fine */ }
  for (const c of await self.clients.matchAll()) c.postMessage({ type: 'offline-saved' });
}
