/* gerivan.me · display preferences — runs in <head> before first paint so nothing flashes.
   Stored only in this browser (localStorage): theme, text size, motion, contrast. */
(function () {
  var d = document.documentElement, g = function (k) { try { return localStorage.getItem('gm-' + k); } catch (e) { return null; } };
  var mq = function (q) { return !!(window.matchMedia && window.matchMedia(q).matches); };
  var theme = g('theme'); if (theme !== 'light' && theme !== 'dark') theme = 'dark'; /* neon dark is the signature look; light is one click away */
  var fs = g('fs'); if (fs !== '1' && fs !== '2' && fs !== '3') fs = '1';
  var motion = g('motion'); if (motion !== 'on' && motion !== 'off') motion = mq('(prefers-reduced-motion: reduce)') ? 'off' : 'on';
  var contrast = g('contrast'); if (contrast !== 'normal' && contrast !== 'high') contrast = mq('(prefers-contrast: more)') ? 'high' : 'normal';
  d.setAttribute('data-theme', theme); d.setAttribute('data-fs', fs); d.setAttribute('data-motion', motion); d.setAttribute('data-contrast', contrast);
  d.className = d.className.replace(/\bno-js\b/, 'js');
})();
