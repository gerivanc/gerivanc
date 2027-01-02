/* ==========================================================================
   gerivan.me · cipher lab (German page: Enigma I · French page: Vigenère)
   Everything is computed in the visitor's browser; nothing is sent or stored.
   ========================================================================== */
(function () {
  'use strict';
  var box = document.querySelector('[data-cipher]'); if (!box) return;
  var AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', kind = box.getAttribute('data-cipher'), T = JSON.parse(box.getAttribute('data-t'));
  function $(s) { return box.querySelector(s); }
  function $$(s) { return Array.prototype.slice.call(box.querySelectorAll(s)); }
  function f(n) { return $('[data-ci="' + n + '"]'); }
  function ix(c) { return AZ.indexOf(c); }
  function num(n, d) { return n.toLocaleString(document.documentElement.lang, { minimumFractionDigits: d, maximumFractionDigits: d }); }
  function say(s) { $('.ci-msg').textContent = s || ''; }
  /* ß → SS, ä → AE (German habit); every other accent is simply dropped (é → E) */
  function letters(s, german) {
    s = s.toUpperCase().replace(/ß/g, 'SS').replace(/Œ/g, 'OE').replace(/Æ/g, 'AE');
    if (german) s = s.replace(/Ä/g, 'AE').replace(/Ö/g, 'OE').replace(/Ü/g, 'UE');
    return s.normalize('NFD').replace(/[^A-Z]/g, '');
  }
  function groups(s, n) { return s.replace(new RegExp('(.{' + n + '})(?=.)', 'g'), '$1 '); }
  function rand(n) {
    var lim = Math.floor(4294967296 / n) * n, b = new Uint32Array(1);
    do { crypto.getRandomValues(b); } while (b[0] >= lim);
    return b[0] % n;
  }
  function bar(i, bits, txt) {
    var b = $('[data-bar="' + i + '"]'), v = $('[data-val="' + i + '"]');
    b.style.width = Math.max(1.5, Math.min(100, bits / 833 * 100)) + '%';
    b.className = bits >= 75 ? 'ok' : 'low'; if (txt) v.textContent = txt;
  }
  var input = f('in'), out = f('out');

  /* ---------------------------------------------------------------- Enigma I (reflector B, rings at A) */
  var ROT = {
    I: ['EKMFLGDQVZNTOWYHXUSPAIBRCJ', 'Q'], II: ['AJDKSIRUXBLHWTMCQGZNPYFVOE', 'E'], III: ['BDFHJLCPRTXVZNYEIWGAKMUSQO', 'V'],
    IV: ['ESOVPZJAYQUIRHXLNFTGKDCMWB', 'J'], V: ['VZBRGITYUPSDNHLXAWMJQOFECK', 'Z']
  }, REF = 'YRUHQSLDPXNGOKMIEBFZCWVJAT';
  function plugs(s) {
    var m = {}, bad = false;
    s.toUpperCase().split(/[^A-Z]+/).forEach(function (p) {
      if (!p) return;
      if (p.length !== 2 || p[0] === p[1] || m[p[0]] || m[p[1]]) { bad = true; return; }
      m[p[0]] = p[1]; m[p[1]] = p[0];
    });
    return { map: m, bad: bad };
  }
  function enigma(text, rotors, start, map) {
    var p = start.map(ix), o = '';
    function fwd(r, c) { return (ix(ROT[rotors[r]][0][(c + p[r]) % 26]) - p[r] + 26) % 26; }
    function back(r, c) { return (ROT[rotors[r]][0].indexOf(AZ[(c + p[r]) % 26]) - p[r] + 26) % 26; }
    for (var i = 0; i < text.length; i++) {
      var mid = AZ[p[1]] === ROT[rotors[1]][1], right = AZ[p[2]] === ROT[rotors[2]][1];
      if (mid) p[0] = (p[0] + 1) % 26;
      if (mid || right) p[1] = (p[1] + 1) % 26;         /* the middle rotor's double step */
      p[2] = (p[2] + 1) % 26;
      var c = ix(map[text[i]] || text[i]);
      c = fwd(0, fwd(1, fwd(2, c))); c = ix(REF[c]); c = back(2, back(1, back(0, c)));
      c = AZ[c]; o += map[c] || c;
    }
    return { out: o, pos: p.map(function (x) { return AZ[x]; }) };
  }

  /* ---------------------------------------------------------------- Vigenère */
  function vigenere(text, key, dec) {
    if (!key) return text;
    return text.split('').map(function (c, i) { var k = ix(key[i % key.length]); return AZ[(ix(c) + (dec ? 26 - k : k)) % 26]; }).join('');
  }

  var lampT, dec = false, cur = '';
  function runEnigma(lit) {
    var rot = [0, 1, 2].map(function (i) { return f('r' + i).value; }), st = [0, 1, 2].map(function (i) { return f('p' + i).value; });
    var pl = plugs(f('plug').value), dup = rot[0] === rot[1] || rot[1] === rot[2] || rot[0] === rot[2];
    say(dup ? T.dup : pl.bad ? T.plug : '');
    f('plug').setAttribute('aria-invalid', String(pl.bad));
    if (dup) { cur = ''; out.textContent = '—'; return; }
    var r = enigma(letters(input.value, true), rot, st, pl.map); cur = r.out;
    out.textContent = groups(r.out, 5) || '—';
    r.pos.forEach(function (c, i) { $('[data-w="' + i + '"]').textContent = c; });
    clearTimeout(lampT); $$('.ci-lamps .on').forEach(function (l) { l.classList.remove('on'); });
    if (lit && r.out) { var l = $('[data-l="' + r.out.slice(-1) + '"]'); l.classList.add('on'); lampT = setTimeout(function () { l.classList.remove('on'); }, 900); }
  }
  function runVigenere() {
    var key = letters(f('key').value), text = letters(input.value), uniq = key.length;
    cur = vigenere(text, key, dec); out.textContent = groups(cur, 5) || '—';
    say(!key ? T.nokey : dec ? T.dec : '');
    var n = 18, t = text.slice(0, n), rep = ''; while (key && rep.length < t.length) rep += key;
    [t, rep.slice(0, t.length), cur.slice(0, n)].forEach(function (s, i) { $('[data-row="' + i + '"]').textContent = s.split('').join(' ') || '—'; });
    var bits = uniq * Math.log(26) / Math.LN2;
    bar(0, bits, num(bits, 1) + ' bits');
    $('.ci-key-n') && ($('.ci-key-n').textContent = uniq);
  }
  var run = kind === 'enigma' ? runEnigma : runVigenere;
  if (kind === 'enigma') bar(0, 67.1);
  bar(1, 75); bar(2, 833);

  input.addEventListener('input', function () { run(true); });
  $$('[data-ci]').forEach(function (el) { if (el !== input && el !== out) { el.addEventListener('input', function () { run(); }); el.addEventListener('change', function () { run(); }); } });
  $$('[data-k]').forEach(function (b) { b.addEventListener('click', function () { if (input.value.length < 400) input.value += b.getAttribute('data-k'); run(true); }); });
  $$('[data-act]').forEach(function (b) {
    b.addEventListener('click', function () {
      var a = b.getAttribute('data-act');
      if (a === 'swap') { if (!cur) return; input.value = groups(cur, 5); if (kind !== 'enigma') dec = !dec; run(); if (kind === 'enigma') say(T.swap); }
      else if (a === 'clear') { input.value = ''; dec = false; run(); input.focus(); }
      else if (a === 'random') {
        if (kind === 'enigma') {
          var names = Object.keys(ROT); [0, 1, 2].forEach(function (i) { f('r' + i).value = names.splice(rand(names.length), 1)[0]; f('p' + i).value = AZ[rand(26)]; });
          var az = AZ.split(''), ps = []; for (var i = 0; i < 10; i++) ps.push(az.splice(rand(az.length), 1)[0] + az.splice(rand(az.length), 1)[0]);
          f('plug').value = ps.join(' ');
        } else { var k = ''; while (k.length < 16) k += AZ[rand(26)]; f('key').value = k; }
        run();
      }
    });
  });
  run();
})();
