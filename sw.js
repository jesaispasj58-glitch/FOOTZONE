const CACHE_NAME = "kicklira-foot-v1";

self.addEventListener("install", event => {
    self.skipWaiting();
});

self.addEventListener("activate", event => {
    event.waitUntil(self.clients.claim());
});

self.addEventListener("fetch", event => {
    // Les requêtes sont gérées normalement par le réseau.
});
