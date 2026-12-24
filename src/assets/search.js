/* /search/ পাতা: /data/search.json নামিয়ে ব্রাউজারেই খোঁজে। কিছুই সার্ভারে যায় না। */
(function () {
  var inp = document.getElementById('sq'), box = document.getElementById('sres'); if (!inp || !box) return;
  var BN = '০১২৩৪৫৬৭৮৯', IDX = null;
  function norm(s) { return String(s || '').normalize('NFC').replace(/[\u200c\u200d]/g, '').replace(/[০-৯]/g, function (d) { return BN.indexOf(d); }).toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu, ' ').trim(); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function bn(x) { return String(x).replace(/\d/g, function (d) { return BN[d]; }); }
  function load() { return IDX ? Promise.resolve(IDX) : fetch('/data/search.json').then(function (r) { return r.json(); }).then(function (j) { IDX = j.map(function (x) { return { x: x, t: norm(x.t), d: norm(x.d), b: norm(x.b), old: /-20\d\d-\d\d-\d\d/.test(x.u) }; }); return IDX; }); }
  function snippet(x, toks) {
    var src = x.d + ' ' + x.b, low = src.toLowerCase(), at = -1;
    toks.forEach(function (t) { if (at < 0) at = low.indexOf(t); });
    var s = at < 0 ? x.d : (at > 50 ? '… ' : '') + src.slice(Math.max(0, at - 50), at + 130) + ' …', h = esc(s);
    toks.forEach(function (t) { if (t.length < 2) return; try { h = h.replace(new RegExp(t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), function (m) { return '<mark>' + m + '</mark>'; }); } catch (e) {} });
    return h;
  }
  function run(q) {
    var toks = norm(q).split(' ').filter(Boolean);
    if (!toks.length) { box.innerHTML = ''; return; }
    box.innerHTML = '<p class="snote">খোঁজা হচ্ছে…</p>';
    load().then(function (L) {
      function score(mode) {
        return L.map(function (r) {
          var s = 0, hit = 0;
          toks.forEach(function (t) { var a = r.t.indexOf(t), g = 0; if (a >= 0) g += a === 0 ? 18 : 12; if (r.d.indexOf(t) >= 0) g += 4; if (r.b.indexOf(t) >= 0) g += 1; if (g) hit++; s += g; });
          if (mode === 'and' ? hit < toks.length : !hit) return null;
          if (r.old) s -= 10; return { r: r, s: s };
        }).filter(Boolean).sort(function (a, b) { return b.s - a.s || a.r.t.length - b.r.t.length; });
      }
      var R = score('and'), loose = false; if (!R.length && toks.length > 1) { R = score('or'); loose = true; }
      if (!R.length) { box.innerHTML = '<p class="snote">‘' + esc(q) + '’ দিয়ে কিছু পাওয়া গেল না। বানান বদলে বা ছোট শব্দ দিয়ে আবার দেখুন (যেমন ‘উদ্যান’, ‘সুদ’, ‘Tense’)।</p>'; return; }
      box.innerHTML = '<p class="snote">' + bn(R.length) + 'টা পাতা পাওয়া গেছে' + (loose ? ' (সব শব্দ একসঙ্গে মেলেনি, তাই কাছাকাছি ফল)' : '') + (R.length > 40 ? '; প্রথম ৪০টা দেখানো হল' : '') + '।</p>' +
        R.slice(0, 40).map(function (o) { var x = o.r.x; return '<a class="sres" href="' + x.u + '"><span class="ntag">' + esc(x.k) + '</span><h3>' + esc(x.t) + '</h3><p>' + snippet(x, toks) + '</p></a>'; }).join('');
    }).catch(function () { box.innerHTML = '<p class="snote">সূচি নামানো গেল না। নেট দেখে আবার চেষ্টা করুন।</p>'; });
  }
  var q0 = new URLSearchParams(location.search).get('q') || ''; inp.value = q0; if (q0) run(q0); else inp.focus();
  var tm; inp.addEventListener('input', function () { clearTimeout(tm); tm = setTimeout(function () { run(inp.value); try { history.replaceState(null, '', inp.value ? '?q=' + encodeURIComponent(inp.value) : location.pathname); } catch (e) {} }, 250); });
  inp.form.addEventListener('submit', function (e) { e.preventDefault(); run(inp.value); inp.blur(); });
})();
