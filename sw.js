/* Opens the calculator with no internet. The newest version always comes first; the saved copy is only a fallback. */
const C = "nasiya-1", PAGES = ["/", "/ru/", "/icon-192.png"];
self.addEventListener("install", e => e.waitUntil(caches.open(C).then(c => c.addAll(PAGES)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== C).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url), own = u.origin === location.origin, font = /^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
  if (e.request.method !== "GET" || !(own || font)) return;
  const key = own ? u.pathname : e.request;
  e.respondWith((async () => {
    const c = await caches.open(C), old = await c.match(key);
    const net = fetch(e.request).then(r => { if (r.ok || r.type === "opaque") c.put(key, r.clone()); return r; });
    if (!old) return net;
    net.catch(() => {});
    /* on a very slow connection show the saved copy after 3 seconds */
    return Promise.race([net.catch(() => old), new Promise(f => setTimeout(() => f(old), 3000))]);
  })());
});
