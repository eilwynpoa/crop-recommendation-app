const CACHE_NAME = 'crop-rec-v2';  // Updated version to force cache refresh
const urlsToCache = [
  '/',
  '/manifest.json',
  // Add more static assets if possible (e.g., Streamlit's CSS/JS, but these are dynamic)
  // Note: Streamlit generates URLs dynamically, so we cache what we can
  // You can inspect your app's network tab to find more URLs to add here
];

// Install event: Cache initial resources
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      return cache.addAll(urlsToCache);
    })
  );
  self.skipWaiting();  // Force activation of new service worker
});

// Fetch event: Serve from cache if available, else fetch and cache
self.addEventListener('fetch', (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      // Return cached version if available
      if (response) {
        return response;
      }
      // Otherwise, fetch from network and cache
      return fetch(event.request).then((response) => {
        // Only cache successful GET requests
        if (!response || response.status !== 200 || response.type !== 'basic' || event.request.method !== 'GET') {
          return response;
        }
        const responseToCache = response.clone();
        caches.open(CACHE_NAME).then((cache) => {
          cache.put(event.request, responseToCache);
        });
        return response;
      }).catch(() => {
        // If offline and no cache, show a fallback (optional)
        if (event.request.destination === 'document') {
          return caches.match('/');  // Fallback to cached home page
        }
      });
    })
  );
});

// Activate event: Clean up old caches
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((cacheNames) => {
      return Promise.all(
        cacheNames.map((cacheName) => {
          if (cacheName !== CACHE_NAME) {
            return caches.delete(cacheName);
          }
        })
      );
    })
  );
  self.clients.claim();  // Take control of all open clients
});
