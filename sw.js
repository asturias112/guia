/* SEPA Guía — service worker.
   Estrategia: red primero y, si no hay conexión, lo último guardado.
   Así el contenido se actualiza solo cuando hay red y la guía sigue
   funcionando en zonas sin cobertura. Subir CACHE al cambiar la estructura. */
var CACHE = 'sepa-guia-v7';
var BASE = [
  './',
  'index.html',
  'css/app.css?v=0.5.0',
  'js/app.js?v=0.5.0',
  'manifest.webmanifest',
  'icons/icon.svg',
  'img/logo-sepa.png',
  'img/logo-bomberos.png',
  'img/icono-portofono.svg',
  'img/icono-procedimiento.svg',
  'icons/icon-192.png',
  'icons/icon-512.png',
  'data/indice.json',
  'mapas/repetidores.svg',
  'mapas/parques.svg'
];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(BASE); }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== self.location.origin) return;
  e.respondWith(
    fetch(req, { cache: 'no-cache' }).then(function (res) {
      if (res && res.ok) {
        var copia = res.clone();
        caches.open(CACHE).then(function (c) { c.put(req, copia); });
      }
      return res;
    }).catch(function () {
      return caches.match(req, { ignoreSearch: true }).then(function (r) {
        return r || (req.mode === 'navigate' ? caches.match('index.html') : undefined);
      });
    })
  );
});
