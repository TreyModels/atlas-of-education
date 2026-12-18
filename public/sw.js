const CACHE = 'atlas-static-v2'
const scoped = path => new URL(path, self.registration.scope).href
self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll([scoped('icons/icon-192.png'), scoped('icons/icon-512.png')])).then(() => self.skipWaiting()))
})
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key !== CACHE).map(key => caches.delete(key)))).then(() => self.clients.claim()))
})
self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET' || event.request.mode === 'navigate') return
  const url = new URL(event.request.url)
  if (url.origin !== self.location.origin || !['/fonts/', '/icons/'].some(path => url.pathname.includes(path))) return
  event.respondWith(caches.match(event.request).then(cached => {
    const fresh = fetch(event.request).then(response => {
      if (response.ok) caches.open(CACHE).then(cache => cache.put(event.request, response.clone()))
      return response
    }).catch(() => cached)
    return cached || fresh
  }))
})
