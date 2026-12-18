const CACHE_NAME = "golden-tree-app-v2";
const ASSETS = [
  "./",
  "./index.html",
  "./styles.css",
  "./app.js",
  "./manifest.json",
  "../web-thumbs/golden-tree-hero.webp",
  "../web-thumbs/logo-circular-seal.webp",
  "../web-thumbs/logo-crest-badge.webp",
  "../web-thumbs/gift-card-front.webp",
  "../web-thumbs/loyalty-card-front.webp",
  "../web-thumbs/qr-mobile-app.webp",
  "../web-thumbs/sample-1-png.webp",
  "../web-thumbs/sample-2-png.webp",
  "../web-thumbs/sample-3-png.webp",
  "../web-thumbs/sample-4-png.webp",
  "../web-thumbs/sample-5-png.webp",
  "../web-thumbs/sample-6-png.webp"
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS)).catch(() => {})
  );
  self.skipWaiting();
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;
  event.respondWith(
    caches.match(event.request).then((cached) => cached || fetch(event.request))
  );
});
