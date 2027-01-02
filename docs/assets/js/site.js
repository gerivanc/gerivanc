/* ==========================================================================
   gerivan.me · 2027 edition — interactions
   Vanilla JS, no dependencies, no trackers. Everything degrades gracefully:
   without JS the page is complete; with "Animations: off" every visual
   renders a single static frame.
   ========================================================================== */
(function () {
  'use strict';
  var D = document, R = D.documentElement;
  function $(s, r) { return (r || D).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || D).querySelectorAll(s)); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem('gm-' + k); localStorage.setItem('gm-' + k, v); } catch (e) { return null; } }
  function sstore(k, v) { try { if (v === undefined) return sessionStorage.getItem('gm-' + k); sessionStorage.setItem('gm-' + k, v); } catch (e) { return null; } }
  function moving() { return R.getAttribute('data-motion') !== 'off'; }
  function dark() { return R.getAttribute('data-theme') !== 'light'; }
  function json(el, attr) { try { return JSON.parse(el.getAttribute(attr)); } catch (e) { return []; } }
  var COPIED = { en: 'Copied!', pt: 'Copiado!', de: 'Kopiert!', fr: 'Copié\u00a0!' }[R.lang.slice(0, 2)] || 'Copied!';
  var rnd = function (a, b) { return a + Math.random() * (b - a); };

  /* secure random integer in [0, n) without modulo bias */
  function secureInt(n) {
    var c = window.crypto || window.msCrypto, lim = Math.floor(4294967296 / n) * n, b = new Uint32Array(1);
    do { c.getRandomValues(b); } while (b[0] >= lim);
    return b[0] % n;
  }

  var yr = $('#year'); if (yr) yr.textContent = String(new Date().getFullYear());

  /* ---------------------------------------------------------------- top bar fit
     Desktop widths, browser zoom, text size A+/A++ and the longer PT labels can make the bar wider than the
     screen. Step by step until it fits: compact nav -> no nav (links stay in the side rail/footer) -> no counter. */
  var tbIn = $('.tb-in');
  function fitTopbar() {
    if (!tbIn) return;
    tbIn.classList.remove('tb-compact', 'tb-nonav', 'tb-noviews');
    ['tb-compact', 'tb-nonav', 'tb-noviews'].some(function (c) {
      if (tbIn.scrollWidth <= tbIn.clientWidth + 1) return true;
      tbIn.classList.add(c); return false;
    });
  }
  fitTopbar();
  addEventListener('resize', fitTopbar);
  addEventListener('load', fitTopbar);
  if (D.fonts && D.fonts.ready) D.fonts.ready.then(fitTopbar);
  var tbImg = $('.tb-views img'); if (tbImg && !tbImg.complete) tbImg.addEventListener('load', fitTopbar);

  /* ---------------------------------------------------------------- language menu (DE · EN · FR · PT)
     A <details> list, so it works without JS; here it also closes on Esc / outside click and remembers a
     manual choice. Visitors whose browser prefers another available language get one discreet offer. */
  var lm = $('#langMenu');
  function nextLang() { var ls = $$('a', lm), i = ls.findIndex(function (a) { return a.hasAttribute('aria-current'); }); return ls[(i + 1) % ls.length]; }
  if (lm) {
    D.addEventListener('click', function (e) { if (lm.open && !lm.contains(e.target)) lm.open = false; });
    lm.addEventListener('keydown', function (e) { if (e.key === 'Escape' && lm.open) { e.stopPropagation(); lm.open = false; $('summary', lm).focus(); } });
    $$('.lang a, .foot-lang a').forEach(function (a) { a.addEventListener('click', function () { store('lang-pick', '1'); }); });
    (function offer() {
      if (store('lang-pick') === '1') return;
      var want = null;
      (navigator.languages || [navigator.language || '']).some(function (l) { return (want = $('a[hreflang^="' + String(l).slice(0, 2).toLowerCase() + '"]', lm)); });
      if (!want || want.hasAttribute('aria-current')) return;
      var box = D.createElement('aside'), p = D.createElement('p'), go = D.createElement('a'), x = D.createElement('button');
      box.className = 'lang-sug'; box.lang = want.lang; p.textContent = want.getAttribute('data-sug');
      go.className = 'btn btn-sm'; go.href = want.getAttribute('href'); go.hreflang = want.hreflang; go.textContent = want.getAttribute('data-go');
      x.type = 'button'; x.className = 'lang-sug-x'; x.textContent = '✕'; x.setAttribute('aria-label', want.getAttribute('data-no'));
      function seen() { store('lang-pick', '1'); box.remove(); }
      go.addEventListener('click', seen); x.addEventListener('click', seen);
      box.appendChild(p); box.appendChild(go); box.appendChild(x);
      setTimeout(function () { D.body.appendChild(box); }, 2500);
    })();
  }

  /* ---------------------------------------------------------------- toast */
  var toastT;
  function toast(msg) {
    var t = $('#toast'); if (!t) return;
    t.textContent = msg; t.classList.add('show');
    clearTimeout(toastT); toastT = setTimeout(function () { t.classList.remove('show'); }, 1800);
  }
  function copy(text, ok) {
    function done() { toast(ok || COPIED); }
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(text).then(done, function () {});
    else { var ta = D.createElement('textarea'); ta.value = text; D.body.appendChild(ta); ta.select(); try { D.execCommand('copy'); done(); } catch (e) {} ta.remove(); }
  }

  /* ---------------------------------------------------------------- animation loop (one rAF for all canvases) */
  var loops = [];
  function addLoop(el, fn) {
    var L = { el: el, fn: fn, vis: false };
    loops.push(L);
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { L.vis = es[0].isIntersecting; }, { rootMargin: '120px' }).observe(el);
    else L.vis = true;
    fn(0, true); /* first static frame */
    return L;
  }
  var last = 0;
  function frame(t) {
    var dt = Math.min(50, t - last); last = t;
    if (moving() && !D.hidden) for (var i = 0; i < loops.length; i++) if (loops[i].vis) loops[i].fn(dt, false);
    requestAnimationFrame(frame);
  }
  function fitCanvas(cv, w, h) {
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    w = w || cv.clientWidth; h = h || cv.clientHeight;
    if (cv.width !== Math.round(w * dpr) || cv.height !== Math.round(h * dpr)) { cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr); }
    var ctx = cv.getContext('2d'); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx: ctx, w: w, h: h };
  }
  function C(a) { return dark() ? 'rgba(62,230,255,' + a + ')' : 'rgba(0,111,138,' + (a * .6).toFixed(3) + ')'; }
  function M(a) { var x = R.getAttribute('data-season') === 'xmas'; return dark() ? (x ? 'rgba(255,59,92,' : 'rgba(255,43,214,') + a + ')' : (x ? 'rgba(200,16,46,' : 'rgba(176,0,143,') + (a * .5).toFixed(3) + ')'; }

  /* ---------------------------------------------------------------- boot sequence (once per session) */
  (function boot() {
    var el = $('#boot');
    if (!el || !moving() || sstore('boot') === '1') { R.removeAttribute('data-boot'); return; }
    sstore('boot', '1');
    var lines = json(el, 'data-lines'), log = $('#bootLog'), timers = [], done = false;
    /* Christmas pages only: Santa's sleigh crosses first (#boot.fly, see xmas.css), then the intro plays as usual.
       It retires by itself at 00:00 on Dec 26 (visitor's local date, like the gift in xmas.js). */
    var now = new Date(), sleighSeason = now.getMonth() === 11 && now.getDate() <= 25;
    if (!sleighSeason) el.classList.remove('fly');
    var SLEIGH = el.classList.contains('fly') ? 2600 : 0;
    function finish() {
      if (done) return; done = true;
      timers.forEach(clearTimeout);
      el.classList.add('open');
      setTimeout(function () { el.classList.remove('on'); R.removeAttribute('data-boot'); D.body.classList.add('booted'); }, 900);
      D.removeEventListener('keydown', finish, true);
    }
    el.classList.add('on');
    if (SLEIGH) timers.push(setTimeout(function () { el.classList.remove('fly'); }, SLEIGH));
    el.addEventListener('click', finish);
    D.addEventListener('keydown', finish, true);
    lines.forEach(function (l, i) {
      timers.push(setTimeout(function () {
        log.appendChild(D.createTextNode(l[0]));
        var s = D.createElement('span'); s.className = i === lines.length - 1 ? 'grant' : 'ok'; s.textContent = l[1] + '\n'; log.appendChild(s);
      }, SLEIGH + 700 + i * 230));
    });
    timers.push(setTimeout(function () { el.classList.add('lit'); }, SLEIGH + 700 + lines.length * 230));
    timers.push(setTimeout(finish, SLEIGH + 1250 + lines.length * 230));
  })();

  /* ---------------------------------------------------------------- display preferences */
  var panel = $('#a11y'), a11yBtn = $('#a11yBtn');
  function syncSeg() {
    $$('.seg').forEach(function (s) {
      var k = s.getAttribute('data-pref'), cur = R.getAttribute('data-' + (k === 'fs' ? 'fs' : k));
      $$('button', s).forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-v') === cur)); });
    });
    var tc = $('meta[name="theme-color"]'); if (tc) tc.setAttribute('content', dark() ? '#000000' : '#eef5f8');
  }
  function setPref(k, v) { R.setAttribute('data-' + k, v); store(k, v); syncSeg(); if (k === 'motion' || k === 'theme') redrawStatic(); if (k === 'fs') fitTopbar(); }
  $$('.seg button').forEach(function (b) {
    b.addEventListener('click', function () { setPref(b.parentNode.getAttribute('data-pref'), b.getAttribute('data-v')); });
  });
  function togglePanel(open) {
    if (!panel) return;
    open = open === undefined ? panel.hidden : open;
    panel.hidden = !open; a11yBtn.setAttribute('aria-expanded', String(open));
    if (open) { var f = $('button[aria-pressed="true"]', panel) || $('button', panel); f && f.focus(); }
  }
  a11yBtn && a11yBtn.addEventListener('click', function () { togglePanel(); });
  $('#a11yX') && $('#a11yX').addEventListener('click', function () { togglePanel(false); a11yBtn.focus(); });
  D.addEventListener('click', function (e) { if (panel && !panel.hidden && !panel.contains(e.target) && !a11yBtn.contains(e.target)) togglePanel(false); });
  $('#themeBtn').addEventListener('click', function () { setPref('theme', dark() ? 'light' : 'dark'); });
  syncSeg();
  D.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && panel && !panel.hidden) { togglePanel(false); a11yBtn.focus(); return; }
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target; if (/INPUT|TEXTAREA|SELECT/.test(t.tagName) || t.isContentEditable) return;
    var k = (e.key || '').toLowerCase();
    if (k === 't') setPref('theme', dark() ? 'light' : 'dark');
    else if (k === 'a') togglePanel();
    else if (k === 'l' && lm) { store('lang-pick', '1'); location.href = nextLang().href; }
  });

  /* ---------------------------------------------------------------- ambient constellation */
  var fx = $('#fx'), pts = [];
  function seedPts(w, h) { pts = []; var n = Math.min(80, Math.floor(w * h / 24000)); for (var i = 0; i < n; i++) pts.push({ x: Math.random() * w, y: Math.random() * h, vx: rnd(-.18, .18), vy: rnd(-.18, .18) }); }
  if (fx) {
    var fxs = fitCanvas(fx, innerWidth, innerHeight); seedPts(fxs.w, fxs.h);
    addLoop(D.body, function (dt, still) {
      if (!dark()) return;
      var c = fxs.ctx, w = fxs.w, h = fxs.h; c.clearRect(0, 0, w, h);
      for (var i = 0; i < pts.length; i++) {
        var p = pts[i];
        if (!still) { p.x += p.vx; p.y += p.vy; if (p.x < 0 || p.x > w) p.vx *= -1; if (p.y < 0 || p.y > h) p.vy *= -1; }
        c.fillStyle = 'rgba(62,230,255,.75)'; c.fillRect(p.x, p.y, 1.6, 1.6);
        for (var j = i + 1; j < pts.length; j++) {
          var q = pts[j], dx = p.x - q.x, dy = p.y - q.y, d = dx * dx + dy * dy;
          if (d < 15000) { c.strokeStyle = 'rgba(62,230,255,' + (0.13 * (1 - d / 15000)) + ')'; c.beginPath(); c.moveTo(p.x, p.y); c.lineTo(q.x, q.y); c.stroke(); }
        }
      }
    });
    addEventListener('resize', function () { fxs = fitCanvas(fx, innerWidth, innerHeight); seedPts(fxs.w, fxs.h); });
  }

  /* ---------------------------------------------------------------- hero: neon perspective tunnel */
  var tn = $('#tunnel');
  if (tn) {
    var tz = 0, ts;
    var stripes = []; for (var s = 0; s < 14; s++) stripes.push({ side: s % 4, pos: Math.random(), z: Math.random(), len: rnd(.06, .14) });
    var drawTunnel = function (dt, still) {
      ts = fitCanvas(tn);
      var c = ts.ctx, w = ts.w, h = ts.h, cx = w / 2, cy = h * .46;
      c.clearRect(0, 0, w, h);
      if (!still) tz = (tz + dt * 0.00018) % 1;
      /* project a point on the tunnel box (u in [-1,1] across, depth z in (0,1]) */
      var W = w * .62, H = h * .62;
      function P(x, y, z) { var k = 1 / (0.12 + z * 2.2); return [cx + x * W * k * .5, cy + y * H * k * .5]; }
      c.lineWidth = 1;
      /* longitudinal lines */
      var N = 10, i, a, b;
      for (i = 0; i <= N; i++) {
        var u = -1 + 2 * i / N;
        [[u, 1], [u, -1], [-1, u], [1, u]].forEach(function (q) {
          a = P(q[0], q[1], 0); b = P(q[0], q[1], 1);
          var g = c.createLinearGradient(a[0], a[1], b[0], b[1]); g.addColorStop(0, C(.38)); g.addColorStop(1, C(0));
          c.strokeStyle = g; c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke();
        });
      }
      /* moving rings */
      for (i = 0; i < 16; i++) {
        var z = ((i / 16) - tz + 1) % 1; if (z < .02) continue;
        var p1 = P(-1, -1, z), p2 = P(1, 1, z), al = Math.max(0, .42 - z * .45);
        c.strokeStyle = C(al); c.strokeRect(p1[0], p1[1], p2[0] - p1[0], p2[1] - p1[1]);
      }
      /* glowing chevron stripes (ASUS-like light bars) */
      stripes.forEach(function (st) {
        var z0 = ((st.z - tz * 1.6) % 1 + 1) % 1, z1 = Math.min(1, z0 + st.len), u = -1 + st.pos * 2, q0, q1, q2, q3, o = .09;
        if (st.side === 0) { q0 = P(u, 1, z0); q1 = P(u + o, 1, z0); q2 = P(u + o, 1, z1); q3 = P(u, 1, z1); }
        else if (st.side === 1) { q0 = P(u, -1, z0); q1 = P(u + o, -1, z0); q2 = P(u + o, -1, z1); q3 = P(u, -1, z1); }
        else if (st.side === 2) { q0 = P(-1, u, z0); q1 = P(-1, u + o, z0); q2 = P(-1, u + o, z1); q3 = P(-1, u, z1); }
        else { q0 = P(1, u, z0); q1 = P(1, u + o, z0); q2 = P(1, u + o, z1); q3 = P(1, u, z1); }
        c.fillStyle = st.side % 2 ? M(.35 * (1 - z0)) : C(.55 * (1 - z0));
        c.beginPath(); c.moveTo(q0[0], q0[1]); c.lineTo(q1[0], q1[1]); c.lineTo(q2[0], q2[1]); c.lineTo(q3[0], q3[1]); c.closePath(); c.fill();
      });
      /* vanishing glow */
      var rg = c.createRadialGradient(cx, cy, 0, cx, cy, Math.min(w, h) * .22);
      rg.addColorStop(0, C(.25)); rg.addColorStop(1, C(0)); c.fillStyle = rg; c.fillRect(0, 0, w, h);
    };
    addLoop(tn, drawTunnel);
    addEventListener('resize', function () { drawTunnel(0, true); });
  }

  /* ---------------------------------------------------------------- typers */
  function typeLoop(el, phrases, opts) {
    if (!el || !phrases.length) return;
    opts = opts || {}; var i = 0, j = 0, del = false;
    if (!moving()) { el.textContent = phrases[0]; return; }
    function tick() {
      if (!moving()) { el.textContent = phrases[i]; setTimeout(tick, 1500); return; }
      var p = phrases[i];
      if (!del) { j++; el.textContent = p.slice(0, j); if (j >= p.length) { del = true; return setTimeout(tick, opts.hold || 2200); } }
      else { j--; el.textContent = p.slice(0, j); if (j <= 0) { del = false; i = (i + 1) % phrases.length; } }
      setTimeout(tick, del ? (opts.del || 22) : (opts.type || 48) + Math.random() * 40);
    }
    el.textContent = ''; setTimeout(tick, opts.start || 900);
  }
  var ty = $('.typer'); if (ty) typeLoop($('#typer'), json(ty, 'data-phrases'), { start: 2600 });
  var aw = $('.aware-term'); if (aw) typeLoop($('#awType'), json(aw, 'data-phrases'), { hold: 2600, type: 42 });

  /* ---------------------------------------------------------------- scroll: progress, nav, rail, tabs, parallax */
  var prog = $('#prog'), totop = $('.totop'), ticking = false;
  var secIds = ['top', 'xmas', 'welcome', 'spec', 'awareness', 'projects', 'compare', 'skills', 'axon', 'timeline', 'terminal', 'stats', 'contact', 'refs'];
  var secs = secIds.map(function (id) { return D.getElementById(id); }).filter(Boolean);
  var orbits = $$('.orbit'), echoes = $$('.echo');
  function onScroll() {
    if (ticking) return; ticking = true;
    requestAnimationFrame(function () {
      var y = scrollY, vh = innerHeight, H = R.scrollHeight - vh;
      if (prog) prog.style.width = (H > 0 ? Math.min(100, y / H * 100) : 0) + '%';
      if (totop) totop.classList.toggle('show', y > vh * .9);
      var cur = 'top';
      secs.forEach(function (s) { if (s.getBoundingClientRect().top < vh * .4) cur = s.id; });
      $$('.rail a').forEach(function (a) { a.classList.toggle('on', a.getAttribute('data-sec') === cur); });
      $$('.tb-nav a').forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + cur); });
      var oc = '';
      orbits.forEach(function (o) { if (o.getBoundingClientRect().top < vh * .45) oc = o.id.replace('orbit-', ''); });
      $$('.orbit-tabs a').forEach(function (a) { a.classList.toggle('on', a.getAttribute('data-orbit') === oc); });
      if (moving()) echoes.forEach(function (e) { var r = e.getBoundingClientRect(); e.style.setProperty('--px', ((r.top - vh / 2) * -0.12).toFixed(1) + 'px'); });
      ticking = false;
    });
  }
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  /* ---------------------------------------------------------------- reveal + one-shot triggers */
  function onSeen(el, fn, th) {
    if (!('IntersectionObserver' in window)) return fn();
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { fn(); io.disconnect(); } }, { threshold: th || .15 });
    io.observe(el);
  }
  $$('.reveal').forEach(function (el) { onSeen(el, function () { el.classList.add('in'); }, .08); });

  /* count-up */
  $$('.count').forEach(function (el) {
    var to = parseInt(el.getAttribute('data-to'), 10); if (!to || !moving()) return;
    el.textContent = '0';
    onSeen(el, function () {
      var t0 = performance.now(), dur = 1400;
      var loc = el.getAttribute('data-loc'); function f(n) { return loc ? n.toLocaleString(loc) : String(n); }
      (function step(t) { var k = Math.min(1, (t - t0) / dur); el.textContent = f(Math.round(to * (1 - Math.pow(1 - k, 3)))); if (k < 1) requestAnimationFrame(step); })(t0);
    });
  });

  /* skills cells + stack dots */
  $$('.cells').forEach(function (el) {
    var v = parseInt(el.getAttribute('data-v'), 10); /* one cell per percentage point of the stack (25 cells) */
    var cells = $$('i', el), on = Math.min(25, v);
    onSeen(el, function () { cells.forEach(function (c, i) { if (i < on) setTimeout(function () { c.classList.add('on'); }, moving() ? i * 35 : 0); }); });
  });
  $$('.stack li').forEach(function (li) { li.style.setProperty('--dot', li.getAttribute('data-c')); });

  /* ---------------------------------------------------------------- HUD: wall calendar (Salve aí) */
  $$('[data-hud="cal"]').forEach(function (el) {
    var mo = el.getAttribute('data-months').split(','), wd = el.getAttribute('data-days').split(','), d = new Date();
    $('.cal-month', el).textContent = mo[d.getMonth()] + ' · ' + d.getFullYear();
    $('.cal-day', el).textContent = String(d.getDate());
    $('.cal-wd', el).textContent = wd[d.getDay()];
    var y = new Date(d.getTime() - 864e5); $('.cal-tear .cal-day', el).textContent = String(y.getDate());
  });

  /* ---------------------------------------------------------------- HUD: XPhrase triple typer */
  $$('[data-hud="xphrase"]').forEach(function (el) {
    var spans = $$('[data-xp]', el);
    spans.forEach(function (s) { s.textContent = s.getAttribute('data-xp'); });
    if (!moving()) return;
    onSeen(el, function () {
      (function run() {
        var k = 0;
        spans.forEach(function (s) { s.textContent = ''; });
        (function next() {
          if (k >= spans.length) return setTimeout(run, 3800);
          var s = spans[k], full = s.getAttribute('data-xp'), j = 0; s.classList.add('typing');
          (function t() { s.textContent = full.slice(0, ++j); if (j < full.length) setTimeout(t, moving() ? 34 : 0); else { s.classList.remove('typing'); k++; setTimeout(next, 350); } })();
        })();
      })();
    });
  });

  /* ---------------------------------------------------------------- HUD: DNA helix → password */
  $$('[data-hud="dna"]').forEach(function (el) {
    var cv = $('.dna-cv', el), out = $('.dna-pw', el), ph = 0, acc = 0;
    var SET = 'ACGTacgt!@#$%&*+=?23456789KMNPQRSTUVWXYZkmnpqrstuvwxyz';
    function pw() { var s = ''; for (var i = 0; i < 24; i++) s += SET[secureInt(SET.length)]; return s; }
    out.textContent = pw();
    addLoop(cv, function (dt, still) {
      var f = fitCanvas(cv), c = f.ctx, w = f.w, h = f.h; c.clearRect(0, 0, w, h);
      if (!still) { ph += dt * .0016; acc += dt; if (acc > 2600) { acc = 0; out.textContent = pw(); } }
      var n = 26, amp = h * .32, cy = h / 2, base = ['A', 'C', 'G', 'T'];
      for (var i = 0; i < n; i++) {
        var x = 20 + (w - 40) * i / (n - 1), a = i * .45 + ph, y1 = cy + Math.sin(a) * amp, y2 = cy - Math.sin(a) * amp, z = Math.cos(a);
        c.strokeStyle = C(.25 + .2 * Math.abs(z)); c.lineWidth = 1.5; c.beginPath(); c.moveTo(x, y1); c.lineTo(x, y2); c.stroke();
        c.fillStyle = z > 0 ? C(.95) : M(.85); c.beginPath(); c.arc(x, y1, 3 + 2 * Math.max(0, z), 0, 7); c.fill();
        c.fillStyle = z > 0 ? M(.85) : C(.95); c.beginPath(); c.arc(x, y2, 3 + 2 * Math.max(0, -z), 0, 7); c.fill();
        if (i % 3 === 0) { c.fillStyle = C(.6); c.font = '10px "JetBrains Mono", monospace'; c.fillText(base[i % 4], x - 3, cy + 4); }
      }
    });
  });

  /* ---------------------------------------------------------------- HUD: live entropy generator (real, local) */
  $$('[data-hud="gen"]').forEach(function (el) {
    /* 94 printable ASCII minus the ambiguous I, l, O → 91 symbols: 128 chars = 833.00 bits */
    var POOL = ''; for (var k = 33; k < 127; k++) { var ch = String.fromCharCode(k); if ('IlO'.indexOf(ch) < 0) POOL += ch; }
    var len = $('.gen-len', el), lv = $('.gen-lv', el), pwEl = $('.gen-pw', el), bits = $('.gen-bits', el), bar = $('.gen-bar', el);
    $('.gen-n', el).textContent = String(POOL.length);
    function gen() {
      var L = parseInt(len.value, 10), s = ''; for (var i = 0; i < L; i++) s += POOL[secureInt(POOL.length)];
      pwEl.textContent = s; lv.textContent = String(L);
      var b = L * Math.log2(POOL.length); bits.textContent = b.toFixed(2);
      bar.style.width = Math.min(100, b / 833 * 100) + '%';
    }
    len.addEventListener('input', gen); $('.gen-go', el).addEventListener('click', gen);
    $('.gen-cp', el).addEventListener('click', function () { copy(pwEl.textContent); });
    gen();
  });

  /* ---------------------------------------------------------------- HUD: CLI session */
  $$('[data-hud="cli"]').forEach(function (el) {
    var pre = $('.cli-out', el);
    var script = [
      ['c', '$ pip install entropy-password-generator'], ['o', 'Successfully installed entropy-password-generator'],
      ['c', '$ entropy-password-generator --mode 20'], ['k', 'Generated password: '], ['o', 'Length: 128 · Entropy: 833.00 bits ✓'],
      ['c', '$ entropy-password-generator --length 15 --no-special'], ['k', 'Generated password: '], ['o', '⚠ below 75 bits? → tips shown'],
    ];
    var POOL = 'ABCDEFGHJKMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz23456789!@#$%&*?+=-_';
    function rand(n) { var s = ''; for (var i = 0; i < n; i++) s += POOL[secureInt(POOL.length)]; return s; }
    function line(cls, txt) { var s = D.createElement('span'); s.className = cls; s.textContent = txt + '\n'; pre.appendChild(s); return s; }
    function staticFill() { pre.textContent = ''; script.forEach(function (l) { line(l[0], l[0] === 'k' ? l[1] + rand(l[1].length ? 28 : 0) : l[1]); }); }
    staticFill();
    if (!moving()) return;
    onSeen(el, function () {
      (function run() {
        pre.textContent = ''; var i = 0;
        (function next() {
          if (i >= script.length) return setTimeout(run, 4000);
          var l = script[i++], full = l[0] === 'k' ? l[1] + rand(i > 6 ? 15 : 32) : l[1];
          if (l[0] !== 'c') { line(l[0], full); return setTimeout(next, 450); }
          var s = line('c', ''), j = 0;
          (function t() { s.textContent = full.slice(0, ++j) + '\n'; if (j < full.length) setTimeout(t, 26); else setTimeout(next, 380); })();
        })();
      })();
    });
  });

  /* ---------------------------------------------------------------- HUD: neural network mini visualizer */
  $$('[data-hud="nn"]').forEach(function (el) {
    var art = el.closest('.pj'), cv = $('.nn-cv', el), go = $('.nn-go', el), rs = $('.nn-reset', el);
    go.textContent = '▶ ' + (art.getAttribute('data-go') || 'Start'); rs.textContent = '↺ ' + (art.getAttribute('data-reset') || 'Reset');
    var layers = [4, 6, 8, 6, 4], W = [], training = false, ep = 0, loss = 1, pulses = [], acc = 0;
    function init() { W = []; for (var l = 0; l < layers.length - 1; l++) { var m = []; for (var i = 0; i < layers[l]; i++) { var r = []; for (var j = 0; j < layers[l + 1]; j++) r.push(rnd(-1, 1)); m.push(r); } W.push(m); } ep = 0; loss = 1; pulses = []; upd(); }
    function upd() { $('.nn-ep', el).textContent = String(ep); $('.nn-loss', el).textContent = loss.toFixed(3); $('.nn-acc', el).textContent = Math.round((1 - loss) * 100) + '%'; }
    function pos(l, i, w, h) { return [40 + (w - 80) * l / (layers.length - 1), h / 2 + (i - (layers[l] - 1) / 2) * Math.min(34, (h - 40) / layers[l])]; }
    init();
    go.addEventListener('click', function () { training = !training; go.textContent = (training ? '⏸ ' : '▶ ') + (art.getAttribute('data-go') || 'Start'); });
    rs.addEventListener('click', function () { training = false; go.textContent = '▶ ' + (art.getAttribute('data-go') || 'Start'); init(); draw(0, true); });
    function draw(dt, still) {
      var f = fitCanvas(cv), c = f.ctx, w = f.w, h = f.h, l, i, j, a, b;
      c.clearRect(0, 0, w, h);
      if (training && !still) {
        acc += dt;
        if (acc > 120) { acc = 0; ep++; loss = Math.max(.02, loss * .985 + rnd(-.004, .004)); upd();
          for (l = 0; l < W.length; l++) for (i = 0; i < W[l].length; i++) for (j = 0; j < W[l][i].length; j++) W[l][i][j] += rnd(-.06, .06) * loss;
          pulses.push({ l: 0, i: Math.floor(Math.random() * layers[0]), t: 0 }); }
      }
      for (l = 0; l < W.length; l++) for (i = 0; i < layers[l]; i++) for (j = 0; j < layers[l + 1]; j++) {
        a = pos(l, i, w, h); b = pos(l + 1, j, w, h); var v = W[l][i][j];
        c.strokeStyle = v > 0 ? C(.08 + Math.abs(v) * .32) : M(.06 + Math.abs(v) * .28); c.lineWidth = .6 + Math.abs(v) * 1.2;
        c.beginPath(); c.moveTo(a[0], a[1]); c.lineTo(b[0], b[1]); c.stroke();
      }
      pulses = pulses.filter(function (p) {
        if (!still) p.t += dt * .004;
        if (p.t >= 1) { p.l++; p.t = 0; p.i = Math.floor(Math.random() * layers[p.l] || 0); p.j = Math.floor(Math.random() * (layers[p.l + 1] || 1)); }
        if (p.l >= layers.length - 1) return false;
        if (p.j === undefined) p.j = Math.floor(Math.random() * layers[p.l + 1]);
        a = pos(p.l, p.i, w, h); b = pos(p.l + 1, p.j, w, h);
        c.fillStyle = dark() ? '#9df6ff' : '#006f8a'; c.beginPath(); c.arc(a[0] + (b[0] - a[0]) * p.t, a[1] + (b[1] - a[1]) * p.t, 3, 0, 7); c.fill();
        return true;
      });
      for (l = 0; l < layers.length; l++) for (i = 0; i < layers[l]; i++) {
        a = pos(l, i, w, h); c.fillStyle = dark() ? '#000' : '#fff'; c.strokeStyle = l === 0 || l === layers.length - 1 ? M(.95) : C(.95); c.lineWidth = 2;
        c.beginPath(); c.arc(a[0], a[1], 6.5, 0, 7); c.fill(); c.stroke();
      }
    }
    addLoop(cv, draw);
  });

  /* ---------------------------------------------------------------- Axon Connect */
  var ax = $('.axon');
  if (ax) {
    var holo = json(ax, 'data-holo'), hEl = $('#axHolo'), cvA = $('#axCv'), active = false, phA = 0, amp = .25, words = $$('.ax-w', ax), hT;
    var meters = [0, 0, 0];
    function setM(i, v) { meters[i] = v; $('[data-axm="' + i + '"]', ax).style.width = v + '%'; $('[data-axv="' + i + '"]', ax).textContent = Math.round(v) + '%'; }
    function scramble(w) {
      var orig = w.getAttribute('data-w'), G = '01<>/#$%&*@ABCDEFGHIJKLMNOPQRSTUVWXYZ', n = 0;
      var iv = setInterval(function () {
        var s = ''; for (var i = 0; i < orig.length; i++) s += i < n ? orig[i] : G[secureInt(G.length)];
        w.textContent = s; n += .5; if (n > orig.length) { clearInterval(iv); w.textContent = orig; }
      }, 40);
    }
    $$('[data-ax]', ax).forEach(function (b) {
      b.addEventListener('click', function () {
        var k = b.getAttribute('data-ax');
        clearInterval(hT);
        if (k === '0') {
          active = true; amp = .9; setM(0, rnd(82, 97)); setM(1, rnd(74, 95)); setM(2, rnd(88, 99));
          hEl.textContent = holo[0]; words.forEach(scramble);
          hT = setInterval(function () { hEl.textContent = holo[secureInt(holo.length)]; setM(0, rnd(78, 98)); setM(1, rnd(60, 97)); setM(2, rnd(85, 99)); }, 2200);
        } else if (k === '1') {
          amp = 1.4; words.forEach(scramble); hEl.textContent = ax.getAttribute('data-scr'); setM(1, rnd(96, 100)); setM(2, rnd(35, 60));
        } else {
          active = false; amp = .25; setM(0, 0); setM(1, 0); setM(2, 0); hEl.textContent = ax.getAttribute('data-rst');
          setTimeout(function () { hEl.textContent = ax.getAttribute('data-idle'); }, 1800);
        }
      });
    });
    addLoop(cvA, function (dt, still) {
      var f = fitCanvas(cvA), c = f.ctx, w = f.w, h = f.h; c.clearRect(0, 0, w, h);
      if (!still) phA += dt * .003;
      var waves = [[C(.75), 1, 0], [M(.55), 1.7, 1.3], ['rgba(43,255,154,.45)', .6, 2.4]];
      waves.forEach(function (wv) {
        c.strokeStyle = wv[0]; c.lineWidth = 1.6; c.beginPath();
        for (var x = 0; x <= w; x += 4) {
          var t = x / w, y = h / 2 + Math.sin(t * 12 * wv[1] + phA * (1 + wv[1]) + wv[2]) * h * .18 * amp * Math.sin(t * Math.PI) + (active ? Math.sin(t * 70 + phA * 5) * 6 * amp : 0);
          x === 0 ? c.moveTo(x, y) : c.lineTo(x, y);
        }
        c.stroke();
      });
    });
  }

  /* ---------------------------------------------------------------- timeline controls */
  var tl = $('#tlTrack');
  if (tl) {
    var bar = $('#tlBar');
    var syncTl = function () { var m = tl.scrollWidth - tl.clientWidth; bar.style.width = (m > 0 ? 10 + 90 * tl.scrollLeft / m : 100) + '%'; };
    var stepW = function () { var it = $('.tl-item', tl); return it ? it.getBoundingClientRect().width + 19 : 320; };
    $('#tlPrev').addEventListener('click', function () { tl.scrollBy({ left: -stepW(), behavior: moving() ? 'smooth' : 'auto' }); });
    $('#tlNext').addEventListener('click', function () { tl.scrollBy({ left: stepW(), behavior: moving() ? 'smooth' : 'auto' }); });
    tl.addEventListener('scroll', syncTl, { passive: true });
    tl.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { e.preventDefault(); tl.scrollBy({ left: stepW() }); } if (e.key === 'ArrowLeft') { e.preventDefault(); tl.scrollBy({ left: -stepW() }); } });
    syncTl(); addEventListener('resize', syncTl);
  }

  /* ---------------------------------------------------------------- terminal session typing */
  var to = $('.term-out');
  if (to) typeLoop($('#termType'), json(to, 'data-cmds'), { type: 38, del: 12, hold: 1300, start: 1200 });

  /* ---------------------------------------------------------------- GitHub live stats
     The page already shows a build-time snapshot. Live numbers come from the public API
     (limit: 60 requests/hour per IP, shared by every browser on the same network), so they
     are cached for 6 h in localStorage and requested at most once per visit window. */
  (function gh() {
    var box = $('#ghLive'); if (!box) return;
    var note = $('#ghNote'), TTL = 6 * 3600 * 1000;
    function paint(d) {
      ['public_repos', 'followers', 'stars', 'since'].forEach(function (k) {
        var b = $('[data-gh="' + k + '"]', box); if (b && d[k] !== undefined && d[k] !== null) b.textContent = String(d[k]);
      });
    }
    function say(attr) { if (note && box.getAttribute(attr)) note.textContent = box.getAttribute(attr); }
    var c = null; try { c = JSON.parse(store('gh') || 'null'); } catch (e) { c = null; }
    if (c && c.d) { paint(c.d); say('data-live'); if (Date.now() - c.t < TTL) return; }
    onSeen(box, function () {
      if (!window.fetch) { say('data-snap'); return; }
      var data = {};
      fetch('https://api.github.com/users/gerivanc', { headers: { Accept: 'application/vnd.github+json' } })
        .then(function (r) { if (!r.ok) throw r.status; return r.json(); })
        .then(function (u) {
          data.public_repos = u.public_repos; data.followers = u.followers; data.since = new Date(u.created_at).getFullYear();
          return fetch('https://api.github.com/users/gerivanc/repos?per_page=100&type=owner', { headers: { Accept: 'application/vnd.github+json' } });
        })
        .then(function (r) { if (!r.ok) throw r.status; return r.json(); })
        .then(function (repos) {
          data.stars = repos.reduce(function (s, r) { return s + (r.fork ? 0 : r.stargazers_count); }, 0);
          paint(data); say('data-live'); store('gh', JSON.stringify({ t: Date.now(), d: data }));
        })
        .catch(function () {
          // quota used up / offline / blocked: keep what is on screen (cache or snapshot) and say how old it is
          if (data.public_repos !== undefined) paint(data);
          if (!(c && c.d)) say('data-snap');
        });
    }, .01);
  })();

  /* ---------------------------------------------------------------- third-party cards: hide a frame if its image service is down */
  $$('.graphs img, .badges img').forEach(function (img) {
    function gone() {
      var f = img.closest('figure') || img.closest('a'); if (f) f.hidden = true;
      var bx = img.closest('.badges'); if (bx && !$$('a:not([hidden])', bx).length) bx.hidden = true;
    }
    if (img.complete && img.naturalWidth === 0 && img.src) gone(); else img.addEventListener('error', gone);
  });

  /* ---------------------------------------------------------------- copy e-mail */
  var cm = $('#copyMail'); if (cm) cm.addEventListener('click', function () { copy(cm.getAttribute('data-mail'), cm.getAttribute('data-ok')); });

  /* ---------------------------------------------------------------- PWA install: top card, one button per language
     The installed app opens in the language chosen on the card (site.webmanifest = EN,
     site-<code>.webmanifest = the others). Snoozed for 14 days after "Not now". */
  (function pwa() {
    var card = $('#pwa'), ib = $('#installBtn'); if (!card) return;
    var T = json(card, 'data-pwa'), page = card.getAttribute('data-page-lang'), cur = page, deferred = null;
    var standalone = (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
    var ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (/macintosh/i.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
    var SNOOZE = 14 * 864e5, wanted = /[?&]install=1\b/.test(location.search);
    if (standalone || store('pwa-installed') === '1') return;
    function plBtn() { return $('[data-pl="' + cur + '"]', card); }
    function snoozed() { var t = +store('pwa-snooze') || 0; return Date.now() - t < SNOOZE; }
    function fill() {
      var t = T[cur]; if (!t) return;
      card.setAttribute('lang', plBtn().getAttribute('data-hl'));
      $('#pwaT').textContent = t.title; $('#pwaP').textContent = t.text;
      $$('.pwa-perks li', card).forEach(function (li, i) { li.textContent = t.perks[i] || ''; });
      $('.pwa-q', card).textContent = t.question;
      $('.pwa-ios', card).textContent = t.ios;
      $('.pwa-ios', card).hidden = !ios;
      $('#pwaYes').textContent = ios ? t.ios_ok : (cur === page ? t.yes : t.yes_other);
      $('#pwaNo').textContent = t.no; $('#pwaNo').hidden = ios;
      $('#pwaX').setAttribute('aria-label', t.close);
      $$('[data-pl]', card).forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-pl') === cur ? 'true' : 'false'); });
    }
    function show() { fill(); card.hidden = false; requestAnimationFrame(function () { card.classList.add('in'); }); }
    function hide(snooze) {
      card.classList.remove('in'); setTimeout(function () { card.hidden = true; }, 350);
      if (snooze) store('pwa-snooze', String(Date.now()));
    }
    function autoShow(delay) {
      if (!card.hidden || (!wanted && snoozed())) return;
      var go = function () { setTimeout(show, wanted ? 400 : delay); };
      var boot = $('#boot');
      if (boot && boot.classList.contains('on')) {
        var mo = new MutationObserver(function () { if (!boot.classList.contains('on')) { mo.disconnect(); go(); } });
        mo.observe(boot, { attributes: true, attributeFilter: ['class'] });
      } else go();
    }
    $$('[data-pl]', card).forEach(function (b) { b.addEventListener('click', function () { cur = b.getAttribute('data-pl'); fill(); }); });
    $('#pwaNo').addEventListener('click', function () { hide(true); });
    $('#pwaX').addEventListener('click', function () { hide(true); });
    D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !card.hidden) hide(true); });
    $('#pwaYes').addEventListener('click', function () {
      if (ios) { hide(true); return; }
      if (cur !== page) { location.href = plBtn().getAttribute('data-url') + '?install=1'; return; }
      if (!deferred) { hide(false); return; }
      deferred.prompt();
      deferred.userChoice.then(function (ch) { hide(ch && ch.outcome !== 'accepted'); }).catch(function () { hide(false); });
      deferred = null;
    });
    addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferred = e; if (ib) ib.hidden = false; autoShow(3500); });
    addEventListener('appinstalled', function () {
      store('pwa-installed', '1'); deferred = null; if (ib) ib.hidden = true; hide(false);
      toast((T[cur] || T.en).installed);
    });
    if (ib) ib.addEventListener('click', function () { if (card.hidden) show(); else hide(false); });
    if (ios && !standalone) { if (ib) ib.hidden = false; autoShow(3500); }
  })();

  /* ---------------------------------------------------------------- static redraw (theme / motion change) */

  /* ---------------------------------------------------------------- Before × After comparison (ASUS-style) */
  $$('[data-cmp]').forEach(function (box) {
    var tabs = $$('.cmp-tab', box);
    function select(tab, focus) {
      tabs.forEach(function (t) {
        var on = t === tab; t.setAttribute('aria-selected', on ? 'true' : 'false'); t.tabIndex = on ? 0 : -1;
        var p = D.getElementById(t.getAttribute('aria-controls')); if (p) p.hidden = !on;
      });
      if (focus) tab.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, n = null;
        if (k === 'ArrowRight') n = tabs[(i + 1) % tabs.length]; else if (k === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        else if (k === 'Home') n = tabs[0]; else if (k === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
    $$('.cmp-panel', box).forEach(function (panel) {
      var stage = $('.cmp-stage', panel), range = $('.cmp-range', panel);
      function set(v) { v = Math.max(0, Math.min(100, v)); stage.style.setProperty('--x', v + '%'); if (+range.value !== Math.round(v)) range.value = Math.round(v); }
      range.addEventListener('input', function () { set(+range.value); });
      var drag = false;
      function at(e) { var r = stage.getBoundingClientRect(); set((e.clientX - r.left) / r.width * 100); }
      stage.addEventListener('pointerdown', function (e) { drag = true; stage.classList.remove('hint'); try { stage.setPointerCapture(e.pointerId); } catch (x) {} at(e); });
      stage.addEventListener('pointermove', function (e) { if (drag) at(e); });
      ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (ev) { stage.addEventListener(ev, function () { drag = false; }); });
      /* first-view hint: slide from "before" to the middle */
      onSeen(stage, function () {
        if (!moving()) return;
        set(88);
        setTimeout(function () { stage.classList.add('hint'); set(50); setTimeout(function () { stage.classList.remove('hint'); }, 1000); }, 450);
      }, .4);
    });
  });

  function redrawStatic() { loops.forEach(function (L) { try { L.fn(0, true); } catch (e) {} }); onScroll(); }

  requestAnimationFrame(frame);
})();
