/* =====================================================================
   gerivan.me · 🎄 Christmas edition 2026 — snow, garland, live countdown,
   25 Days of Secure Christmas (Dec 1 → 25). No inline code (strict CSP friendly).
   ===================================================================== */
(function () {
  'use strict';
  var D = document, R = D.documentElement;
  if (R.getAttribute('data-season') !== 'xmas') return;

  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)');
  function moving() { return R.getAttribute('data-motion') !== 'off' && !(reduce && reduce.matches); }
  function dark() { return R.getAttribute('data-theme') !== 'light'; }

  /* ---------------------------------------------------------------- snow */
  var cv = D.getElementById('snow'), ctx = cv && cv.getContext('2d');
  var flakes = [], W = 0, H = 0, raf = null, wind = 0, targetWind = 0, last = 0;
  function flake(anyY) {
    var z = Math.random();
    return { x: Math.random() * W, y: anyY ? Math.random() * H : -8, z: z, r: .6 + z * 2.6, vy: .3 + z * 1.15,
             ph: Math.random() * 6.283, sw: .2 + Math.random() * .5, gold: Math.random() < .07 };
  }
  function size() {
    if (!cv) return;
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = innerWidth; H = innerHeight;
    cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var n = Math.round(Math.min(160, W * H / 9000) * (moving() ? 1 : .45));
    while (flakes.length < n) flakes.push(flake(true));
    flakes.length = n;
  }
  function draw(dt) {
    ctx.clearRect(0, 0, W, H);
    wind += (targetWind - wind) * .02;
    var dk = dark();
    for (var i = 0; i < flakes.length; i++) {
      var f = flakes[i];
      if (dt) {
        f.ph += .012 * dt;
        f.y += f.vy * dt;
        f.x += (Math.sin(f.ph) * f.sw + wind * (.4 + f.z)) * dt;
        if (f.y > H + 6) { flakes[i] = flake(false); continue; }
        if (f.x > W + 6) f.x = -6; else if (f.x < -6) f.x = W + 6;
      }
      var a = .35 + f.z * .55;
      ctx.beginPath();
      ctx.arc(f.x, f.y, f.r, 0, 6.283);
      ctx.fillStyle = f.gold ? 'rgba(255,207,58,' + a + ')' : (dk ? 'rgba(236,248,252,' + a + ')' : 'rgba(0,84,106,' + (a * .55) + ')');
      if (dk && f.z > .7) { ctx.shadowColor = f.gold ? '#ffcf3a' : '#9df6ff'; ctx.shadowBlur = 6; } else ctx.shadowBlur = 0;
      ctx.fill();
    }
    ctx.shadowBlur = 0;
  }
  function loop(t) {
    var dt = last ? Math.min(3, (t - last) / 16.7) : 1; last = t;
    draw(dt);
    raf = requestAnimationFrame(loop);
  }
  function start() {
    if (!ctx) return;
    stop(); size();
    if (moving() && !D.hidden) { last = 0; raf = requestAnimationFrame(loop); } else draw(0);   // static snowfall
  }
  function stop() { if (raf) cancelAnimationFrame(raf); raf = null; }
  addEventListener('pointermove', function (e) { targetWind = ((e.clientX / (W || 1)) - .5) * 1.6; }, { passive: true });
  D.addEventListener('visibilitychange', function () { if (D.hidden) stop(); else start(); });

  /* ---------------------------------------------------------------- garland */
  var COLORS = ['#ff3b5c', '#ffcf3a', '#2bff9a', '#3ee6ff', '#ff8a3d'];
  function garland() {
    var ul = D.getElementById('garland'); if (!ul) return;
    var n = Math.max(10, Math.floor(innerWidth / 44));
    if (ul.children.length === n) return;
    ul.textContent = '';
    for (var i = 0; i < n; i++) {
      var li = D.createElement('li');
      li.style.setProperty('--bulb', COLORS[i % COLORS.length]);
      li.style.setProperty('--d', (Math.random() * 1.6).toFixed(2) + 's');
      ul.appendChild(li);
    }
  }

  var rt;
  addEventListener('resize', function () { clearTimeout(rt); rt = setTimeout(function () { start(); garland(); }, 200); });
  // theme / animation switches from the "Aa" panel redraw the snow at once
  new MutationObserver(start).observe(R, { attributes: true, attributeFilter: ['data-theme', 'data-motion'] });
  if (reduce && reduce.addEventListener) reduce.addEventListener('change', start);

  /* ---------------------------------------------------------------- countdown + gifts */
  var sec = D.getElementById('xmas'), X = {};
  try { X = JSON.parse(sec.getAttribute('data-xmas')); } catch (e) { X = null; }

  function pad(n) { return (n < 10 ? '0' : '') + n; }
  var state = {};
  function timer(id, target, party, msg) {
    var box = D.getElementById(id); if (!box) return;
    var clock = box.querySelector('.xm-clock');
    box.querySelector('.xm-date').textContent = '· ' + target.toLocaleDateString(X.locale, { day: '2-digit', month: '2-digit', year: 'numeric' });
    var st = state[id] || (state[id] = { mode: '' });
    if (party) {
      if (st.mode !== 'party') { clock.textContent = ''; var p = D.createElement('p'); p.className = 'xm-party'; p.textContent = msg; clock.appendChild(p); st.mode = 'party'; }
      return;
    }
    if (st.mode !== 'count') {
      clock.textContent = ''; st.b = []; st.s = [];
      for (var i = 0; i < 4; i++) {
        var u = D.createElement('div'), b = D.createElement('b'), s = D.createElement('small');
        u.className = 'xm-unit'; u.appendChild(b); u.appendChild(s); clock.appendChild(u); st.b.push(b); st.s.push(s);
      }
      st.mode = 'count';
    }
    var t = Math.max(0, Math.floor((target - new Date()) / 1000));
    var v = [Math.floor(t / 86400), Math.floor(t / 3600) % 24, Math.floor(t / 60) % 60, t % 60];
    for (var k = 0; k < 4; k++) { st.b[k].textContent = k ? pad(v[k]) : String(v[k]); st.s[k].textContent = v[k] === 1 ? X.unit1[k] : X.units[k]; }
    clock.setAttribute('aria-label', v[0] + ' ' + X.units[0] + ', ' + v[1] + ' ' + X.units[1] + ', ' + v[2] + ' ' + X.units[2]);
  }
  function countdown() {
    var now = new Date(), y = now.getFullYear(), m = now.getMonth(), d = now.getDate();
    var xmasDay = m === 11 && d === 25;
    timer('xmTimerXmas', (m === 11 && d >= 26) ? new Date(y + 1, 11, 25) : new Date(y, 11, 25), xmasDay, X.xmas_now);
    var nyDay = m === 0 && d === 1;
    timer('xmTimerNY', nyDay ? new Date(y, 0, 1) : new Date(y + 1, 0, 1), nyDay, X.ny_now.replace('{y}', y));
  }
  function tick() {
    if (!D.hidden) countdown();
    setTimeout(tick, 1000 - (Date.now() % 1000) + 5);
  }

  // One gift per day, advent-calendar style: Dec 1 → 1 … Dec 25 → 25 (visitor's local date).
  // Outside Dec 1–25 there is no gift of the day: the gift card leaves the page (-1).
  function todayIdx() {
    var now = new Date(), m = now.getMonth(), d = now.getDate();
    return (m === 11 && d <= 25) ? Math.min(d, X.tips.length) - 1 : -1;
  }
  function gifts() {
    var box = sec.querySelector('.xm-gifts'), btn = D.getElementById('xmGiftBtn'), tip = D.getElementById('xmTip');
    var dots = Array.prototype.slice.call(sec.querySelectorAll('.xm-days li'));
    var idx = null, today = todayIdx();
    if (today < 0) {   // after Christmas the gift leaves the stage; the countdown takes the full width
      box.hidden = true;
      sec.querySelector('.xm-grid').classList.add('xm-solo');
      return;
    }
    function paint(cur) { dots.forEach(function (li, i) { li.className = i === cur ? 'now' : (i < today ? 'lit' : ''); }); }
    paint(today);
    btn.addEventListener('click', function () {
      idx = idx === null ? today : (idx + 1) % X.tips.length;
      tip.textContent = '';
      var s = D.createElement('strong'); s.textContent = '🎄 ' + X.day + ' ' + (idx + 1) + '/' + X.tips.length + ': ';
      tip.appendChild(s); tip.appendChild(D.createTextNode(X.tips[idx]));
      tip.hidden = false;
      // replay the reveal animation
      tip.style.animation = 'none'; void tip.offsetWidth; tip.style.animation = '';
      box.classList.add('open');
      btn.textContent = X.next; btn.setAttribute('aria-expanded', 'true');
      paint(idx);
    });
  }

  /* ---------------------------------------------------------------- Matrix iframe: pause the rain while it is off-screen
     The frame is sandboxed (opaque origin), so the message goes out with targetOrigin '*'; it only carries a
     visibility flag, and matrix.js accepts it only from its parent window. */
  function matrixVisibility() {
    var fr = D.querySelector('.xm-frame iframe');
    if (!fr || !('IntersectionObserver' in window)) return;
    new IntersectionObserver(function (es) {
      var vis = es[0].isIntersecting;
      try { fr.contentWindow.postMessage({ type: 'matrix-visibility', visible: vis }, '*'); } catch (e) {}
    }, { rootMargin: '120px' }).observe(fr);
  }

  /* ---------------------------------------------------------------- placement by date (visitor's local date)
     Dec 1–25: first block after the hero. Dec 26 – Jan 1: moves below the projects, so the tools come first.
     From Jan 2 (only if this edition is still online): the module leaves the page. */
  function place() {
    if (!sec) return;
    var now = new Date(), m = now.getMonth(), d = now.getDate();
    if (m === 11 && d <= 25) return;
    var cue = D.querySelector('a.cue[href="#xmas"]');
    if (cue) cue.setAttribute('href', '#welcome');
    var railLi = D.querySelector('.rail a[data-sec="xmas"]');
    railLi = railLi && railLi.parentNode;
    if ((m === 11 && d >= 26) || (m === 0 && d === 1)) {
      var proj = D.getElementById('projects');
      if (proj && proj.parentNode) proj.parentNode.insertBefore(sec, proj.nextSibling);
      var railProj = D.querySelector('.rail a[data-sec="projects"]');
      if (railLi && railProj) railProj.parentNode.parentNode.insertBefore(railLi, railProj.parentNode.nextSibling);
      return;
    }
    sec.hidden = true;
    if (railLi) railLi.hidden = true;
    Array.prototype.forEach.call(D.querySelectorAll('a[href="#xmas"]'), function (a) { if (a.parentNode && a.parentNode.tagName === 'LI') a.parentNode.hidden = true; });
  }

  function init() {
    place();
    start(); garland();
    if (X && sec) { tick(); gifts(); }
    matrixVisibility();
  }
  if (D.readyState === 'loading') D.addEventListener('DOMContentLoaded', init); else init();
})();
