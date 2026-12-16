/* gerivan.me · display preferences — runs in <head> before first paint so nothing flashes.
   Stored only in this browser (localStorage): theme, text size, motion, contrast.
   Also registers the service worker (/sw.js) that keeps the site's own files available offline. */
(function () {
  var d = document.documentElement, g = function (k) { try { return localStorage.getItem('gm-' + k); } catch (e) { return null; } };
  var mq = function (q) { return !!(window.matchMedia && window.matchMedia(q).matches); };
  /* first visit follows the system setting (light for people who asked their OS for it); neon dark stays the default otherwise */
  var theme = g('theme'); if (theme !== 'light' && theme !== 'dark') theme = mq('(prefers-color-scheme: light)') ? 'light' : 'dark';
  var fs = g('fs'); if (fs !== '1' && fs !== '2' && fs !== '3') fs = '1';
  var motion = g('motion'); if (motion !== 'on' && motion !== 'off') motion = mq('(prefers-reduced-motion: reduce)') ? 'off' : 'on';
  var contrast = g('contrast'); if (contrast !== 'normal' && contrast !== 'high') contrast = mq('(prefers-contrast: more)') ? 'high' : 'normal';
  d.setAttribute('data-theme', theme); d.setAttribute('data-fs', fs); d.setAttribute('data-motion', motion); d.setAttribute('data-contrast', contrast);
  d.className = d.className.replace(/\bno-js\b/, 'js');

  /* boot intro (home page, once per session, animations on): decided HERE, before the first paint, so the page
     never shows for a split second before the intro covers it. site.js plays it and removes data-boot when done;
     if site.js never runs (blocked, error) the attribute is dropped at DOMContentLoaded so the page is not hidden. */
  var boot = motion === 'on'; if (boot) { try { boot = sessionStorage.getItem('gm-boot') !== '1'; } catch (e) {} }
  if (boot) {
    d.setAttribute('data-boot', '');
    document.addEventListener('DOMContentLoaded', function () {
      var b = document.getElementById('boot'); if (!b || !b.classList.contains('on')) d.removeAttribute('data-boot');
    });
  }
  if (theme === 'light') { var tc = document.querySelector('meta[name="theme-color"]'); if (tc) tc.setAttribute('content', '#eef5f8'); }

  /* offline cache for the site's own files (installed app keeps opening without internet) — see /sw.js */
  if ('serviceWorker' in navigator && (location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1')) {
    window.addEventListener('load', function () { navigator.serviceWorker.register('/sw.js', { scope: '/' }).catch(function () {}); });
  }
})();
