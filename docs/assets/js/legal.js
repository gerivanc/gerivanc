/* gerivan.me · legal pages — EN / PT reading-language switch + light/dark theme.
   Loaded in <head> so the chosen language is applied before the first paint.
   The choice is kept only in this browser (localStorage key "gm-lang"); nothing is sent anywhere. */
(function () {
  'use strict';
  var D = document, R = D.documentElement;
  function get(k) { try { return localStorage.getItem('gm-' + k); } catch (e) { return null; } }
  function put(k, v) { try { localStorage.setItem('gm-' + k, v); } catch (e) { /* storage blocked */ } }

  function initial() {
    var q = null;
    try { q = new URLSearchParams(location.search).get('lang'); } catch (e) { /* old browser */ }
    if (q === 'pt' || q === 'en') return q;
    var s = get('lang');
    if (s === 'pt' || s === 'en') return s;
    return /^pt\b/i.test(navigator.language || '') ? 'pt' : 'en';
  }

  var lang = initial();
  function apply(l, user) {
    lang = l;
    R.setAttribute('data-lang', l);
    R.lang = l === 'pt' ? 'pt-BR' : 'en';
    var t = R.getAttribute('data-title-' + l); if (t) D.title = t;
    if (user) {
      put('lang', l);
      try { var u = new URL(location.href); u.searchParams.set('lang', l); history.replaceState(null, '', u.pathname + u.search + u.hash); } catch (e) { /* ignore */ }
    }
    if (D.readyState !== 'loading') sync();
  }
  function sync() {
    Array.prototype.forEach.call(D.querySelectorAll('[data-set-lang]'), function (b) {
      b.setAttribute('aria-pressed', b.getAttribute('data-set-lang') === lang ? 'true' : 'false');
    });
    ['lgHome', 'lgHome2'].forEach(function (id) { var a = D.getElementById(id); if (a) a.setAttribute('href', a.getAttribute('data-href-' + lang)); });
    Array.prototype.forEach.call(D.querySelectorAll('a.lg-doclink'), function (a) { a.setAttribute('href', a.getAttribute('href').split('?')[0] + '?lang=' + lang); });
    var th = D.getElementById('themeBtn');
    if (th) th.title = lang === 'pt' ? 'Alternar tema claro / escuro' : 'Switch light / dark theme';
    var top = D.querySelector('.totop'); if (top) top.setAttribute('aria-label', lang === 'pt' ? 'Voltar ao topo' : 'Back to top');
  }
  apply(lang, false);

  // An anchor from the other language (e.g. #data-security while reading PT) jumps to its twin (#pt-data-security)
  function twin() {
    var h = decodeURIComponent(location.hash.slice(1)); if (!h) return;
    var want = lang === 'pt' ? (h.indexOf('pt-') === 0 ? h : 'pt-' + h) : h.replace(/^pt-/, '');
    if (want !== h && D.getElementById(want)) { location.replace('#' + want); }
  }

  D.addEventListener('DOMContentLoaded', function () {
    sync(); twin();
    Array.prototype.forEach.call(D.querySelectorAll('[data-set-lang]'), function (b) {
      b.addEventListener('click', function () {
        var l = b.getAttribute('data-set-lang'); if (l === lang) return;
        // keep the reader on the same section in the other language
        var doc = D.querySelector('.doc-' + lang), cur = null;
        if (doc) Array.prototype.forEach.call(doc.querySelectorAll('.lg-sec'), function (s) { if (s.getBoundingClientRect().top < innerHeight * .35) cur = s.id; });
        apply(l, true);
        if (cur) { var id = l === 'pt' ? 'pt-' + cur : cur.replace(/^pt-/, ''); var el = D.getElementById(id); if (el) el.scrollIntoView({ behavior: 'instant', block: 'start' }); }
        else scrollTo({ top: 0, behavior: 'instant' });
      });
    });
    var th = D.getElementById('themeBtn');
    if (th) th.addEventListener('click', function () {
      var v = R.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
      R.setAttribute('data-theme', v); put('theme', v);
    });
    // keyboard: L switches language, T switches theme (ignored while typing)
    D.addEventListener('keydown', function (e) {
      if (e.ctrlKey || e.metaKey || e.altKey || /input|textarea|select/i.test((e.target || {}).tagName || '')) return;
      if (e.key === 'l' || e.key === 'L') { apply(lang === 'pt' ? 'en' : 'pt', true); }
      else if ((e.key === 't' || e.key === 'T') && th) { th.click(); }
    });
    // reading progress + current section in the contents list
    var prog = D.getElementById('prog'), totop = D.querySelector('.totop'), ticking = false;
    function onScroll() {
      if (ticking) return; ticking = true;
      requestAnimationFrame(function () {
        var H = R.scrollHeight - innerHeight;
        if (prog) prog.style.width = (H > 0 ? Math.min(100, scrollY / H * 100) : 0) + '%';
        if (totop) totop.classList.toggle('show', scrollY > innerHeight * .9);
        var doc = D.querySelector('.doc-' + lang) || D, cur = null;
        Array.prototype.forEach.call(doc.querySelectorAll('.lg-sec'), function (s) { if (s.getBoundingClientRect().top < innerHeight * .35) cur = s.id; });
        Array.prototype.forEach.call(doc.querySelectorAll('.lg-toc a'), function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + cur); });
        ticking = false;
      });
    }
    addEventListener('scroll', onScroll, { passive: true }); onScroll();
  });
})();
