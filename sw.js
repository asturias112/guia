/* SEPA Guía — service worker.
   Estrategia: red primero y, si no hay conexión, lo último guardado.
   Así el contenido se actualiza solo cuando hay red y la guía sigue
   funcionando en zonas sin cobertura. Subir CACHE al cambiar la estructura. */
var CACHE = 'sepa-guia-v9';
var BASE = [
  './',
  'index.html',
  'css/app.css?v=0.5.2',
  'js/app.js?v=0.5.2',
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
  'mapas/parques.svg',
  'img/cascos/casco-amarillo.png',
  'img/cascos/casco-azul.png',
  'img/cascos/casco-blanco.png',
  'img/cascos/casco-plateado.png',
  'img/cascos/casco-rojo.png'
];

// Guarda también todas las fichas del índice, para que la guía funcione sin
// cobertura desde la primera apertura. Las fichas nuevas entran solas.
function guardarFichas(c) {
  return c.match('data/indice.json').then(function (r) { return r.json(); }).then(function (ind) {
    var rutas = [];
    ind.categorias.forEach(function (cat) {
      (cat.items || []).forEach(function (it) { if (it.archivo) rutas.push(it.archivo); });
    });
    return c.addAll(rutas);
  });
}

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(BASE).then(function () { return guardarFichas(c); }); }).then(function () { return self.skipWaiting(); }));
});

// Solo borra las copias viejas de esta app: las demás PWA del SEPA comparten dirección y almacén.
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.filter(function (k) { return k.indexOf('sepa-guia-') === 0 && k !== CACHE; }).map(function (k) { return caches.delete(k); }));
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
