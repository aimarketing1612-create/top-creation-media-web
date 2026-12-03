/* TCM service worker: makes the site installable and keeps it usable on a weak connection.
 *
 * Pages, CSS and JS: network first, so visitors always get the newest version after a deploy;
 * the cached copy is used only when the network fails.
 * Images, video and fonts: cached copy first, refreshed in the background.
 * Other sites (WhatsApp, Stripe, tracking): never touched.
 *
 * Bump VERSION to clear every visitor's cache.
 */
var VERSION = 'tcm-v2';
var PRECACHE = ['/', '/zh/', '/offline', '/site.css', '/site.js', '/site-media.js',
                '/assets/app/icon-192.png', '/assets/tcm-logo.jpg'];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(VERSION).then(function (c) { return c.addAll(PRECACHE); }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== VERSION; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function put(req, res) {
  if (res && res.ok && res.type === 'basic') {
    var copy = res.clone();
    caches.open(VERSION).then(function (c) { c.put(req, copy); });
  }
  return res;
}

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url = new URL(req.url);
  var fonts = url.hostname === 'fonts.gstatic.com' || url.hostname === 'fonts.googleapis.com';
  if (url.origin !== self.location.origin && !fonts) return;
  if (url.pathname.indexOf('/api/') === 0) return;   // live answers (visitor country), never cached
  if (req.headers.has('range') || /\.(mp4|webm|mov)$/i.test(url.pathname)) return;   // videos stream straight from the network

  var media = fonts || url.pathname.indexOf('/assets/') === 0;
  if (media) {                                          // cache first, refresh in the background
    e.respondWith(caches.match(req).then(function (hit) {
      var net = fetch(req).then(function (res) {
        if (res && (res.ok || res.type === 'opaque')) { var copy = res.clone(); caches.open(VERSION).then(function (c) { c.put(req, copy); }); }
        return res;
      }).catch(function () { return hit; });
      return hit || net;
    }));
    return;
  }

  e.respondWith(fetch(req).then(function (res) { return put(req, res); }).catch(function () {
    return caches.match(req, { ignoreSearch: req.mode === 'navigate' }).then(function (hit) {
      return hit || (req.mode === 'navigate' ? caches.match('/offline') : Response.error());
    });
  }));
});
