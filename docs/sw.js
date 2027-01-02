/* gerivan.me · service worker — offline copy of the site's OWN files.
   - Pages (navigations): network first, so a new deploy shows up immediately; the cached copy is
     used only when the network fails (offline, captive portal…).
   - CSS / JS / fonts / images from gerivan.me: served from cache and refreshed in the background
     (stale-while-revalidate). Their URLs carry ?v=<content hash>, so a changed file is a new URL.
   - Anything from another origin (GitHub API, statistics images) is never touched or stored.
   Kill switch: bump VERSION below — the old caches are deleted on activation. */
'use strict';
var VERSION = 'gm-2027-2';
var PAGES = VERSION + '-pages', ASSETS = VERSION + '-assets';
var SHELL = ['/', '/index-de.html', '/index-fr.html', '/index-pt.html', '/privacy.html', '/terms.html', '/code-of-conduct.html', '/404.html'];
var MAX_ASSETS = 120;

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(PAGES).then(function (c) {
    // one failed page must not abort the install
    return Promise.all(SHELL.map(function (u) { return c.add(new Request(u, { cache: 'reload' })).catch(function () {}); }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k.indexOf(VERSION) !== 0; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

function trim(cache) {
  cache.keys().then(function (keys) {
    if (keys.length > MAX_ASSETS) keys.slice(0, keys.length - MAX_ASSETS).forEach(function (k) { cache.delete(k); });
  });
}

self.addEventListener('fetch', function (e) {
  var req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== self.location.origin) return;   // third parties: browser default
  if (url.pathname === '/sw.js') return;

  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(function (res) {
      if (res.ok && res.type === 'basic') {
        var copy = res.clone();
        caches.open(PAGES).then(function (c) { c.put(url.pathname === '/index.html' ? '/' : url.pathname, copy); });
      }
      return res;
    }).catch(function () {
      return caches.open(PAGES).then(function (c) {
        return c.match(url.pathname, { ignoreSearch: true }).then(function (hit) {
          return hit || c.match((/-(de|fr|pt)\b/.test(url.pathname) ? '/index-' + RegExp.$1 + '.html' : '/'));
        });
      }).then(function (hit) { return hit || Response.error(); });
    }));
    return;
  }

  if (/^\/(assets|fonts)\//.test(url.pathname) || /\.(png|svg|ico|jpg|webmanifest)$/.test(url.pathname)) {
    e.respondWith(caches.open(ASSETS).then(function (c) {
      return c.match(req).then(function (hit) {
        var net = fetch(req).then(function (res) {
          if (res.ok && res.type === 'basic') { c.put(req, res.clone()); trim(c); }
          return res;
        });
        if (hit) { e.waitUntil(net.catch(function () {})); return hit; }
        return net;
      });
    }));
  }
});
