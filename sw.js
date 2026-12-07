// Network-first service worker: always try the latest content, fall back to the cached copy when offline.
const CACHE = 'bible-books-v2';
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith(
    fetch(req).then(res => {
      const copy = res.clone();
      const u = new URL(req.url); u.search = '';  // one cached copy per file, not one per ?v= build
      if (res.ok) caches.open(CACHE).then(c => c.put(u.href, copy));
      return res;
    }).catch(() => caches.match(req, { ignoreSearch: true }))
  );
});
