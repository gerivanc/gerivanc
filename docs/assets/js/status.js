/* gerivan.me · status.html → url-status.gerivan.me (keeps a valid #TYPE/domain fragment) */
(function () {
  var BASE = 'https://url-status.gerivan.me/';
  var h = location.hash, ok = /^#(A|AAAA|CNAME|MX|NS|SOA|TXT|CAA|DS|DNSKEY)\/[a-z0-9.-]{1,253}$/i.test(h);
  var dest = BASE + (ok ? h : '#NS/gerivan.me');
  var t = document.getElementById('target'), g = document.getElementById('go');
  t.href = g.href = dest; t.textContent = dest;
  var fast = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  setTimeout(function () { location.replace(dest); }, fast ? 0 : 1600);
})();
