// Offline-Speicher für die installierte Web-App (Netlify oder jeder andere Webserver).
// Spiel, Bilder und Sprachaufnahmen landen nach dem ersten Besuch im Cache und laufen danach ohne Internet.
// Spielseite, version.json und Add-ons werden zuerst online geholt (für Updates), sonst aus dem Cache.
const CACHE = 'kk-dev'; // wird beim Packen (tools/build_dist.py) durch die Spielversion ersetzt
const FRESH = /(\/|index\.html|version\.json|addons\/[^/]+)$/;
self.addEventListener('install', e => {
  self.skipWaiting();
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(['./', './index.html', './version.json', './manifest.webmanifest'])
    .then(() => fetch('precache.json').then(r => r.json()).catch(() => []))
    .then(list => Promise.all(list.map(u => c.add(u).catch(() => null))))));
});
self.addEventListener('activate', e => e.waitUntil(caches.keys()
  .then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => clients.claim())));
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  const path = new URL(req.url).pathname;
  if (path === '/sig' || path.startsWith('/.netlify/')) return; // Mehrspieler-Briefkasten nie zwischenspeichern
  if (FRESH.test(path)) {
    e.respondWith(fetch(req).then(r => { if (r.ok) { const k = r.clone(); caches.open(CACHE).then(c => c.put(req, k)); } return r; })
      .catch(() => caches.match(req, {ignoreSearch: true})));
    return;
  }
  e.respondWith(caches.match(req, {ignoreSearch: true}).then(hit => hit || fetch(req).then(r => {
    if (r.ok && r.status === 200) { const k = r.clone(); caches.open(CACHE).then(c => c.put(req, k)); }
    return r;
  })));
});
