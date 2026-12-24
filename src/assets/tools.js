/* /tools/ পাতার সব ক্যালকুলেটর ও টুল। ডেটা (window.TOOLS) আসে tools.py থেকে। কিছুই সার্ভারে যায় না; সব এই ব্রাউজারে (localStorage)। */
(function () {
  var root = document.querySelector('[data-tool]'); if (!root) return;
  var T = window.TOOLS || {}, BN = '০১২৩৪৫৬৭৮৯', MON = ['জানুয়ারি', 'ফেব্রুয়ারি', 'মার্চ', 'এপ্রিল', 'মে', 'জুন', 'জুলাই', 'আগস্ট', 'সেপ্টেম্বর', 'অক্টোবর', 'নভেম্বর', 'ডিসেম্বর'];
  function bn(x) { return String(x).replace(/\d/g, function (d) { return BN[d]; }); }
  function en(x) { return String(x).replace(/[০-৯]/g, function (d) { return BN.indexOf(d); }); }
  function num(v) { var n = parseFloat(en(v)); return isNaN(n) ? 0 : n; }
  function money(n) { return '₹' + bn(Math.round(n).toLocaleString('en-IN')); }
  function r2(n) { return Math.round(n * 100) / 100; }
  function ls(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k)); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function q(s, p) { return (p || root).querySelector(s); }
  function qa(s, p) { return Array.prototype.slice.call((p || root).querySelectorAll(s)); }
  function pd(s) { var a = String(s || '').split('-'); return a.length === 3 ? new Date(+a[0], +a[1] - 1, +a[2]) : null; }
  function iso(d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
  function fd(d) { return bn(d.getDate()) + ' ' + MON[d.getMonth()] + ' ' + bn(d.getFullYear()); }
  function addY(d, y) { var x = new Date(d.getFullYear() + y, d.getMonth(), d.getDate()); if (x.getMonth() !== d.getMonth()) x.setDate(0); return x; }
  function addD(d, n) { return new Date(d.getFullYear(), d.getMonth(), d.getDate() + n); }
  function opts(list, f) { return list.map(function (x, i) { return '<option value="' + i + '">' + esc(f(x)) + '</option>'; }).join(''); }
  function res(cls, html) { return '<div class="tres ' + cls + '">' + html + '</div>'; }
  var apps = {};

  /* ---------- বয়স ---------- */
  apps.age = function () {
    var P = T.age;
    root.innerHTML = '<div class="tform"><label>কোন পরীক্ষা<select id="ex">' + opts(P, function (p) { return p.n; }) + '<option value="-1">অন্য পরীক্ষা (নিজে বসান)</option></select></label>' +
      '<label>জন্মতারিখ<input type="date" id="dob"></label>' +
      '<label>শ্রেণি<select id="cat"><option value="0">সাধারণ (UR / EWS)</option><option value="1">SC / ST</option><option value="2">OBC</option></select></label>' +
      '<div class="trow"><label>যে তারিখে বয়স ধরা হবে<input type="date" id="ref"></label><label>ন্যূনতম বয়স<input type="number" id="mn" inputmode="numeric"></label><label>সর্বোচ্চ বয়স (সাধারণ)<input type="number" id="mx" inputmode="numeric"></label></div>' +
      '<button class="btn pri" id="go">হিসাব করুন</button></div><div id="out"></div>';
    function fill() { var p = P[+q('#ex').value]; if (!p) return; q('#ref').value = p.ref; q('#mn').value = p.min; q('#mx').value = p.max; }
    q('#ex').onchange = fill; fill();
    q('#go').onclick = function () {
      var dob = pd(q('#dob').value), ref = pd(q('#ref').value), mn = num(q('#mn').value), mx = num(q('#mx').value), p = P[+q('#ex').value], c = +q('#cat').value;
      if (!dob || !ref || !mx) { q('#out').innerHTML = res('bad', 'জন্মতারিখ, তারিখ আর সর্বোচ্চ বয়স বসান।'); return; }
      if (dob > ref) { q('#out').innerHTML = res('bad', 'জন্মতারিখ ওই তারিখের পরে হতে পারে না।'); return; }
      var rel = c === 1 ? (p ? p.sc : 5) : c === 2 ? (p ? p.obc : 3) : 0;
      var y = ref.getFullYear() - dob.getFullYear(), m = ref.getMonth() - dob.getMonth(), d = ref.getDate() - dob.getDate();
      if (d < 0) { m--; d += new Date(ref.getFullYear(), ref.getMonth(), 0).getDate(); } if (m < 0) { y--; m += 12; }
      var lo = addD(addY(ref, -(mx + rel)), 1), hi = addY(ref, -mn), ok = dob >= lo && dob <= hi;
      var why = ok ? '' : dob > hi ? 'ওই তারিখে আপনার বয়স ' + bn(mn) + ' বছর পূর্ণ হয়নি।' : 'ওই তারিখে আপনার বয়স সর্বোচ্চ সীমা (' + bn(mx + rel) + ' বছর) পেরিয়ে গেছে।';
      q('#out').innerHTML = res(ok ? 'ok' : 'bad', '<b>' + fd(ref) + ' তারিখে আপনার বয়স:</b> ' + bn(y) + ' বছর ' + bn(m) + ' মাস ' + bn(d) + ' দিন<br>' +
        (ok ? '✅ বয়সের দিক থেকে আপনি আবেদন করতে পারেন।' : '❌ বয়সের শর্ত মিলছে না। ' + why) +
        '<br><small>এই শ্রেণিতে জন্মতারিখ হতে হবে <b>' + fd(lo) + '</b> থেকে <b>' + fd(hi) + '</b>-এর মধ্যে' + (rel ? ' (ছাড় ' + bn(rel) + ' বছর ধরা)' : '') + '।' +
        (p ? ' তথ্য: ' + esc(p.src) + '।' : '') + ' আবেদনের আগে বিজ্ঞপ্তির জন্মতারিখের সীমা মিলিয়ে নিন।</small>');
    };
  };

  /* ---------- নম্বর ---------- */
  apps.marks = function () {
    var P = T.marks;
    root.innerHTML = '<div class="tform"><label>কোন পরীক্ষা<select id="ex">' + opts(P, function (p) { return p.n; }) + '<option value="-1">অন্য (নিজে বসান)</option></select></label>' +
      '<div class="trow"><label>মোট প্রশ্ন<input type="number" id="n" inputmode="numeric"></label><label>প্রতি প্রশ্নে নম্বর<input type="number" id="m" step="any" inputmode="decimal"></label><label>ভুলে কাটা (প্রতি প্রশ্নে)<input type="number" id="neg" step="any" inputmode="decimal"></label></div>' +
      '<div class="trow"><label>ঠিক হয়েছে<input type="number" id="r" inputmode="numeric"></label><label>ভুল হয়েছে<input type="number" id="w" inputmode="numeric"></label></div>' +
      '<button class="btn pri" id="go">নম্বর দেখুন</button></div><div id="out"></div>';
    function fill() { var p = P[+q('#ex').value]; if (!p) return; q('#n').value = p.q; q('#m').value = p.m; q('#neg').value = r2(p.neg); q('#neg').dataset.x = p.neg; }
    q('#ex').onchange = fill; fill(); q('#neg').oninput = function () { this.dataset.x = ''; };
    q('#go').onclick = function () {
      var n = num(q('#n').value), m = num(q('#m').value), neg = q('#neg').dataset.x ? +q('#neg').dataset.x : num(q('#neg').value), r = num(q('#r').value), w = num(q('#w').value), p = P[+q('#ex').value];
      if (!n || r + w > n) { q('#out').innerHTML = res('bad', 'ঠিক আর ভুল মিলিয়ে মোট প্রশ্নের বেশি হতে পারে না।'); return; }
      var s = r * m - w * neg, mxm = n * m, acc = r + w ? Math.round(r * 100 / (r + w)) : 0;
      q('#out').innerHTML = res('ok', '<b>আপনার নম্বর: ' + bn(r2(s)) + ' / ' + bn(r2(mxm)) + '</b> (' + bn(r2(s * 100 / mxm)) + '%)<br>ঠিক ' + bn(r) + ' · ভুল ' + bn(w) + ' · ছেড়েছেন ' + bn(n - r - w) + '<br>ভুলের জন্য কাটা গেল ' + bn(r2(w * neg)) + ' নম্বর · যেগুলো ধরেছেন তার ' + bn(acc) + '% ঠিক' +
        (neg ? '<br><small>একটা ভুল মানে ' + bn(r2(m + neg)) + ' নম্বরের ফারাক (ঠিক হলে +' + bn(r2(m)) + ', ভুল হলে −' + bn(r2(neg)) + ')।</small>' : '<br><small>এই পরীক্ষায় ভুলে নম্বর কাটে না, তাই কোনো প্রশ্ন ছাড়বেন না।</small>') +
        (p ? '<br><small>তথ্য: ' + esc(p.src) + '।</small>' : ''));
    };
  };

  /* ---------- বেতন ---------- */
  apps.salary = function () {
    var S = T.salary;
    root.innerHTML = '<div class="tform"><label>কোন সরকারের চাকরি<select id="gv"><option value="wb">পশ্চিমবঙ্গ সরকার</option><option value="c">কেন্দ্র (রেল, SSC)</option></select></label>' +
      '<label>পদ<select id="post"></select></label><div class="trow"><label>বেসিক পে (₹)<input type="number" id="b" inputmode="numeric"></label><label>DA (%)<input type="number" id="da" step="any" inputmode="decimal"></label></div>' +
      '<label id="cityl">পোস্টিং-এর শহর<select id="city"><option value="0">X শ্রেণি (কলকাতা ও বড় মহানগর)</option><option value="1">Y শ্রেণি (মাঝারি শহর)</option><option value="2">Z শ্রেণি (বাকি সব জায়গা)</option></select></label>' +
      '<button class="btn pri" id="go">বেতনের আন্দাজ দেখুন</button></div><div id="out"></div>';
    function g() { return q('#gv').value; }
    function posts() { var L = S[g()].posts; q('#post').innerHTML = opts(L, function (p) { return p.n; }) + '<option value="-1">অন্য (বেসিক নিজে বসান)</option>'; q('#da').value = S[g()].da; q('#cityl').style.display = g() === 'c' ? '' : 'none'; pick(); }
    function pick() { var p = S[g()].posts[+q('#post').value]; if (p) q('#b').value = p.b; }
    q('#gv').onchange = posts; q('#post').onchange = pick; posts();
    q('#go').onclick = function () {
      var b = num(q('#b').value), da = num(q('#da').value), rows = [], tot, p = S[g()].posts[+q('#post').value];
      if (!b) { q('#out').innerHTML = res('bad', 'বেসিক পে বসান।'); return; }
      var dav = b * da / 100; rows.push(['বেসিক পে', b], ['DA (' + bn(da) + '%)', dav]);
      if (g() === 'wb') { rows.push(['বাড়িভাড়া ভাতা (১২%, সর্বোচ্চ ₹১২,০০০)', Math.min(b * .12, 12000)], ['চিকিৎসা ভাতা', 500]); }
      else {
        var c = +q('#city').value, hra = Math.max(b * [.3, .2, .1][c], [5400, 3600, 1800][c]), lv = p ? p.lv : 3, ta = (lv <= 2 ? [1350, 900] : [3600, 1800])[c === 0 ? 0 : 1];
        rows.push(['বাড়িভাড়া ভাতা (' + bn([30, 20, 10][c]) + '%)', hra], ['যাতায়াত ভাতা (DA সহ)', ta * (1 + da / 100)]);
      }
      tot = rows.reduce(function (a, x) { return a + x[1]; }, 0);
      var h = '<table class="ttab">' + rows.map(function (x) { return '<tr><td>' + x[0] + '</td><td>' + money(x[1]) + '</td></tr>'; }).join('') + '<tr class="tt"><td>মাসে মোট (কাটার আগে)</td><td>' + money(tot) + '</td></tr></table>';
      if (g() === 'c') h += '<small>NPS-এ কর্মীর ভাগ বেসিক ও DA-র ১০%, অর্থাৎ প্রায় ' + money((b + dav) * .1) + ' কাটা যায়। তার পরে হাতে আসে মোটামুটি ' + money(tot - (b + dav) * .1) + '। </small>';
      h += '<small>এটা আন্দাজ। সরকারি কোয়ার্টার পেলে বাড়িভাড়া ভাতা মেলে না; পেশাকর, প্রভিডেন্ট ফান্ড ইত্যাদি আলাদা কাটে। DA বছরে বদলায়, তাই ঘরটা নিজে বদলে নিতে পারেন।' + (p ? ' বেসিকের তথ্য: ' + esc(p.src) + '।' : '') + '</small>';
      q('#out').innerHTML = res('ok', h);
    };
  };

  /* ---------- পুলিশের মাপ ---------- */
  apps.physical = function () {
    var P = T.physical;
    root.innerHTML = '<div class="tform"><label>পদ<select id="ex">' + opts(P, function (p) { return p.n; }) + '</select></label>' +
      '<div class="trow"><label>আপনি<select id="g"><option value="m">পুরুষ</option><option value="f">মহিলা</option></select></label><label>শ্রেণি<select id="c"><option value="0">সাধারণ</option><option value="1">গোর্খা / রাজবংশী / গাড়োয়ালি / ST</option></select></label></div>' +
      '<div class="trow"><label>উচ্চতা (সেমি)<input type="number" id="h" step="any" inputmode="decimal"></label><label>ওজন (কেজি)<input type="number" id="w" step="any" inputmode="decimal"></label></div>' +
      '<div class="trow" id="chr"><label>বুক, স্বাভাবিক (সেমি)<input type="number" id="c1" step="any" inputmode="decimal"></label><label>বুক, ফুলিয়ে (সেমি)<input type="number" id="c2" step="any" inputmode="decimal"></label></div>' +
      '<button class="btn pri" id="go">মিলিয়ে দেখুন</button></div><div id="out"></div>';
    q('#g').onchange = function () { q('#chr').style.display = this.value === 'm' ? '' : 'none'; };
    q('#go').onclick = function () {
      var p = P[+q('#ex').value], s = p[q('#g').value][+q('#c').value], h = num(q('#h').value), w = num(q('#w').value), L = [], all = true;
      function ck(name, have, need, u) { if (!have) { L.push('➖ ' + name + ': বসাননি (লাগে অন্তত ' + bn(need) + ' ' + u + ')'); all = false; return; } var ok = have >= need; if (!ok) all = false; L.push((ok ? '✅ ' : '❌ ') + name + ': আপনার ' + bn(have) + ' ' + u + ', লাগে অন্তত ' + bn(need) + ' ' + u); }
      ck('উচ্চতা', h, s.h, 'সেমি'); ck('ওজন', w, s.w, 'কেজি');
      if (s.c) { ck('বুক (স্বাভাবিক)', num(q('#c1').value), s.c, 'সেমি'); ck('বুক (ফুলিয়ে)', num(q('#c2').value), s.c + 5, 'সেমি'); }
      q('#out').innerHTML = res(all ? 'ok' : 'bad', '<b>' + (all ? 'মাপের দিক থেকে আপনি ঠিক আছেন।' : 'সব মাপ মিলছে না বা বসানো হয়নি।') + '</b><br>' + L.join('<br>') + '<br>🏃 দৌড়: ' + esc(p.run[q('#g').value]) + '<br><small>তথ্য: ' + esc(p.src) + '। নতুন বিজ্ঞপ্তিতে মাপ বদলাতে পারে।</small>');
    };
  };

  /* ---------- নিজের টেস্ট ---------- */
  apps.custom = function () {
    var SUB = ['অঙ্ক', 'রিজনিং', 'সাধারণ জ্ঞান', 'ইংরেজি'], pool, Q, ans, i, left, tick, neg;
    function start() {
      root.innerHTML = '<div class="tform"><b>বিষয় বাছুন</b><div class="tchk">' + SUB.map(function (s, k) { return '<label><input type="checkbox" value="' + s + '"' + (k < 3 ? ' checked' : '') + '> ' + s + '</label>'; }).join('') + '</div>' +
        '<div class="trow"><label>ক\'টা প্রশ্ন<select id="n"><option value="10">১০টা</option><option value="20" selected>২০টা</option><option value="30">৩০টা</option><option value="50">৫০টা</option><option value="100">১০০টা</option></select></label>' +
        '<label>সময়<select id="t"><option value="0.75">প্রশ্ন পিছু ৪৫ সেকেন্ড</option><option value="0.9" selected>প্রশ্ন পিছু ৫৪ সেকেন্ড (রেলের মতো)</option><option value="1.5">প্রশ্ন পিছু দেড় মিনিট</option><option value="0">সময় ছাড়া</option></select></label>' +
        '<label>ভুলে নম্বর কাটা<select id="ng"><option value="0">কাটবে না</option><option value="0.25" selected>¼</option><option value="0.3333">⅓</option></select></label></div>' +
        '<button class="btn pri" id="go">▶ টেস্ট শুরু</button></div><div id="out"></div>';
      q('#go').onclick = function () {
        var subs = qa('.tchk input:checked').map(function (x) { return x.value; }), n = +q('#n').value, t = +q('#t').value; neg = +q('#ng').value;
        if (!subs.length) { q('#out').innerHTML = res('bad', 'অন্তত একটা বিষয় বাছুন।'); return; }
        q('#out').innerHTML = res('ok', 'প্রশ্ন আনা হচ্ছে…');
        (pool ? Promise.resolve(pool) : fetch('/data/qpool.json').then(function (r) { return r.json(); })).then(function (p) {
          pool = p; Q = []; var per = Math.floor(n / subs.length), ex = n - per * subs.length;
          subs.forEach(function (s, k) { var a = (p[s] || []).slice(), c = per + (k < ex ? 1 : 0); for (var j = a.length - 1; j > 0; j--) { var r = Math.floor(Math.random() * (j + 1)), x = a[j]; a[j] = a[r]; a[r] = x; } a.slice(0, c).forEach(function (x) { Q.push({ s: s, q: x.q, o: x.o, a: x.a, ex: x.ex }); }); });
          ans = Q.map(function () { return -1; }); i = 0; left = Math.round(Q.length * t * 60); clearInterval(tick);
          if (left) tick = setInterval(function () { left--; var c = q('#clk'); if (c) c.textContent = clock(); if (left <= 0) finish(); }, 1000);
          show();
        }).catch(function () { q('#out').innerHTML = res('bad', 'প্রশ্ন আনা গেল না। নেট দেখে আবার চেষ্টা করুন।'); });
      };
    }
    function clock() { return bn(Math.floor(left / 60)) + ':' + bn(('0' + left % 60).slice(-2)); }
    function show() {
      var x = Q[i], done = ans.filter(function (a) { return a >= 0; }).length;
      root.innerHTML = '<div class="tq"><div class="tqh"><span>প্রশ্ন ' + bn(i + 1) + ' / ' + bn(Q.length) + ' · ' + x.s + '</span><span>' + (left ? '⏱ <b id="clk">' + clock() + '</b>' : 'উত্তর দেওয়া ' + bn(done)) + '</span></div><p class="tqq">' + x.q + '</p>' +
        x.o.map(function (o, k) { return '<button class="topt' + (ans[i] === k ? ' on' : '') + '" data-k="' + k + '">' + o + '</button>'; }).join('') +
        '<div class="tnav"><button class="btn dark" id="pv"' + (i ? '' : ' disabled') + '>← আগের</button><button class="btn dark" id="nx">' + (i < Q.length - 1 ? 'পরের →' : 'শেষ প্রশ্ন') + '</button><button class="btn pri" id="fin">জমা দিন</button></div></div>';
      qa('.topt').forEach(function (b) { b.onclick = function () { var k = +b.dataset.k; ans[i] = ans[i] === k ? -1 : k; show(); }; });
      q('#pv').onclick = function () { if (i) { i--; show(); } }; q('#nx').onclick = function () { if (i < Q.length - 1) { i++; show(); } };
      q('#fin').onclick = function () { var bl = ans.filter(function (a) { return a < 0; }).length; if (!bl || q('#fin').dataset.sure) finish(); else { q('#fin').dataset.sure = 1; q('#fin').textContent = bn(bl) + 'টা বাকি। তবু জমা দিন'; } };
    }
    function finish() {
      clearInterval(tick); var r = 0, w = 0, by = {};
      Q.forEach(function (x, k) { var b = by[x.s] = by[x.s] || { r: 0, t: 0 }; b.t++; if (ans[k] === x.a) { r++; b.r++; } else if (ans[k] >= 0) w++; });
      var s = r2(r - w * neg), H = ls('cpcustom') || []; H.push({ at: Date.now(), n: Q.length, r: r, w: w, s: s }); ls('cpcustom', H.slice(-30));
      root.innerHTML = res('ok', '<b>নম্বর: ' + bn(s) + ' / ' + bn(Q.length) + '</b><br>ঠিক ' + bn(r) + ' · ভুল ' + bn(w) + ' · ছাড়া ' + bn(Q.length - r - w) + '<br>' +
        Object.keys(by).map(function (k) { return k + ': ' + bn(by[k].r) + '/' + bn(by[k].t); }).join(' · ')) +
        '<div class="btns" style="margin:14px 0"><button class="btn pri" id="again">আর একটা টেস্ট</button><a class="btn dark" href="/tools/progress/">আমার অগ্রগতি</a></div><h2 class="th2">উত্তর ও ব্যাখ্যা</h2>' +
        Q.map(function (x, k) { var st = ans[k] === x.a ? 'ok' : ans[k] < 0 ? 'sk' : 'bad'; return '<div class="trev ' + st + '"><p><b>' + bn(k + 1) + '.</b> ' + x.q + '</p><p>' + (st === 'ok' ? '✅ ঠিক' : st === 'sk' ? '➖ ছেড়েছেন' : '❌ আপনি দিয়েছেন: ' + x.o[ans[k]]) + ' · ঠিক উত্তর: <b>' + x.o[x.a] + '</b></p>' + (x.ex ? '<p class="tex">' + x.ex + '</p>' : '') + '</div>'; }).join('');
      q('#again').onclick = start; window.scrollTo(0, root.offsetTop - 80);
    }
    start();
  };

  /* ---------- OMR ---------- */
  apps.omr = function () {
    var S = ls('cpomr') || null, L = ['A', 'B', 'C', 'D'];
    function save() { ls('cpomr', S); }
    function setup() {
      root.innerHTML = '<div class="tform"><div class="trow"><label>ক\'টা প্রশ্ন<input type="number" id="n" value="100" inputmode="numeric"></label><label>প্রতি প্রশ্নে নম্বর<input type="number" id="m" value="1" step="any"></label><label>ভুলে কাটা<input type="number" id="neg" value="0.25" step="any"></label></div>' +
        '<div class="btns"><button class="btn pri" id="go">OMR শিট খুলুন</button><button class="btn dark" id="pr">🖨 খালি শিট ছাপুন</button></div></div><div id="out"></div>';
      function mk() { var n = Math.min(300, Math.max(1, Math.round(num(q('#n').value)))); return { n: n, m: num(q('#m').value) || 1, neg: num(q('#neg').value), a: [], k: [], ph: 0 }; }
      q('#go').onclick = function () { S = mk(); save(); sheet(); };
      q('#pr').onclick = function () { S = mk(); sheet(true); window.print(); };
    }
    function sheet(blank) {
      var key = S.ph === 1, arr = key ? S.k : S.a, h = '<div class="tomrh noprint"><b>' + (key ? 'ধাপ ২: উত্তরমালা দেখে ঠিক উত্তরগুলো দাগান' : 'ধাপ ১: নিজের উত্তর দাগান') + '</b><span id="cnt"></span></div><div class="tomr">';
      for (var j = 0; j < S.n; j++) h += '<div class="tor"><i>' + bn(j + 1) + '</i>' + L.map(function (l, k) { return '<button data-j="' + j + '" data-k="' + k + '" class="' + (arr[j] === k ? 'on' : '') + '">' + l + '</button>'; }).join('') + '</div>';
      h += '</div><div class="btns noprint" style="margin-top:14px">' + (key ? '<button class="btn pri" id="nx">ফল দেখুন</button><button class="btn dark" id="bk">← নিজের উত্তরে ফিরুন</button>' : '<button class="btn pri" id="nx">হয়ে গেছে, এবার উত্তর মেলাব</button>') + '<button class="btn dark" id="rs">নতুন শিট</button></div>';
      root.innerHTML = h; if (blank) return;
      function cnt() { q('#cnt').textContent = 'দাগানো ' + bn(arr.filter(function (x) { return x >= 0; }).length) + ' / ' + bn(S.n); } cnt();
      q('.tomr').onclick = function (e) { var b = e.target; if (b.tagName !== 'BUTTON') return; var j = +b.dataset.j, k = +b.dataset.k; arr[j] = arr[j] === k ? -1 : k; qa('button', b.parentNode).forEach(function (x, z) { x.className = arr[j] === z ? 'on' : ''; }); save(); cnt(); };
      q('#nx').onclick = function () { if (key) result(); else { S.ph = 1; save(); sheet(); window.scrollTo(0, root.offsetTop - 80); } };
      if (key) q('#bk').onclick = function () { S.ph = 0; save(); sheet(); };
      q('#rs').onclick = function () { S = null; ls('cpomr', null); setup(); };
    }
    function result() {
      var r = 0, w = 0, nk = 0, bad = [];
      for (var j = 0; j < S.n; j++) { if (!(S.k[j] >= 0)) { nk++; continue; } if (!(S.a[j] >= 0)) continue; if (S.a[j] === S.k[j]) r++; else { w++; bad.push(bn(j + 1) + ' (দিয়েছেন ' + L[S.a[j]] + ', ঠিক ' + L[S.k[j]] + ')'); } }
      root.innerHTML = res('ok', '<b>নম্বর: ' + bn(r2(r * S.m - w * S.neg)) + ' / ' + bn(r2((S.n - nk) * S.m)) + '</b><br>ঠিক ' + bn(r) + ' · ভুল ' + bn(w) + ' · ছাড়া ' + bn(S.n - nk - r - w) + (nk ? '<br><small>' + bn(nk) + 'টা প্রশ্নের ঠিক উত্তর দাগাননি, ওগুলো হিসাবে ধরা হয়নি।</small>' : '') + (bad.length ? '<br><b>ভুল হয়েছে:</b> ' + bad.join(', ') : '')) +
        '<div class="btns" style="margin-top:14px"><button class="btn dark" id="bk">← উত্তরমালা বদলান</button><button class="btn pri" id="rs">নতুন শিট</button></div>';
      q('#bk').onclick = function () { sheet(); }; q('#rs').onclick = function () { S = null; ls('cpomr', null); setup(); };
    }
    if (S && S.n) sheet(); else setup();
  };

  /* ---------- পড়ার ছক ---------- */
  apps.plan = function () {
    var CH = T.chapters, SEC = ['অঙ্ক', 'রিজনিং', 'সাধারণ জ্ঞান', 'ইংরেজি'], P = ls('cpplan');
    function form() {
      root.innerHTML = '<div class="tform"><label>পরীক্ষার তারিখ (আন্দাজ হলেও চলবে)<input type="date" id="d" value="' + (P ? P.d : '') + '"></label><b>কোন কোন বিষয়</b><div class="tchk">' + SEC.map(function (s) { return '<label><input type="checkbox" value="' + s + '"' + (!P || P.s.indexOf(s) >= 0 ? ' checked' : '') + '> ' + s + '</label>'; }).join('') + '</div><button class="btn pri" id="go">ছক বানান</button></div><div id="out"></div>';
      q('#go').onclick = function () {
        var d = pd(q('#d').value), s = qa('.tchk input:checked').map(function (x) { return x.value; }), t = new Date(); t = new Date(t.getFullYear(), t.getMonth(), t.getDate());
        if (!d || d <= t) { q('#out').innerHTML = res('bad', 'আজকের পরের একটা তারিখ দিন।'); return; }
        if (!s.length) { q('#out').innerHTML = res('bad', 'অন্তত একটা বিষয় বাছুন।'); return; }
        P = { d: iso(d), s: s, from: iso(t), done: (P && P.done) || {} }; ls('cpplan', P); draw();
      };
      if (P) draw();
    }
    function draw() {
      var d = pd(P.d), t = pd(P.from), total = Math.round((d - t) / 864e5), rev = Math.min(3, Math.max(1, Math.floor(total / 5))), days = Math.max(1, total - rev), shown = Math.min(days, 90);
      var by = SEC.filter(function (s) { return P.s.indexOf(s) >= 0; }).map(function (s) { return CH.filter(function (c) { return c.sec === s; }); }), list = [], k = 0, more = true;
      while (more) { more = false; by.forEach(function (a) { if (a[k]) { list.push(a[k]); more = true; } }); k++; }
      var per = Math.max(1, Math.ceil(list.length / days)), h = '<p class="tnote">পরীক্ষা পর্যন্ত ' + bn(total) + ' দিন। ' + bn(list.length) + 'টা অধ্যায়, রোজ ' + bn(per) + 'টা করে' + (days > list.length ? '; একবার শেষ হলে আবার প্রথম থেকে ঝালাই' : '') + '। শেষ ' + bn(rev) + ' দিন নতুন কিছু নয়।' + (days > shown ? ' নিচে প্রথম ৯০ দিন দেখানো হল।' : '') + '</p><table class="ttab tplan"><tr><th></th><th>দিন</th><th>কী করবেন</th></tr>', idx = 0, today = iso(new Date());
      for (var i = 0; i < shown; i++) {
        var day = addD(t, i), id = iso(day), items = [];
        if ((i + 1) % 7 === 0) items.push('<a href="/mock/">একটা পুরো মক টেস্ট</a>, তারপর <a href="/mistakes/">ভুল খাতা</a>');
        else { for (var j = 0; j < per; j++) { var c = list[idx % list.length]; idx++; items.push('<a href="/practice/' + c.slug + '/">' + c.name + '</a>'); } items.push('<a href="/daily/">আজকের ১০</a>'); }
        h += '<tr class="' + (id === today ? 'now' : '') + (P.done[id] ? ' dn' : '') + '"><td><input type="checkbox" data-id="' + id + '"' + (P.done[id] ? ' checked' : '') + ' aria-label="হয়ে গেছে"></td><td>' + bn(day.getDate()) + ' ' + MON[day.getMonth()] + '</td><td>' + items.join(' · ') + '</td></tr>';
      }
      if (days === shown) h += '<tr><td></td><td>শেষ ' + bn(rev) + ' দিন</td><td><a href="/mistakes/">ভুল খাতা</a>, <a href="/chart/">তালিকা</a> আর একটা <a href="/mock/">মক টেস্ট</a>। নতুন অধ্যায় নয়।</td></tr>';
      q('#out').innerHTML = h + '</table><div class="btns noprint"><button class="btn dark" id="pr">🖨 ছাপুন</button><button class="btn dark" id="cl">ছক মুছুন</button></div>';
      q('.tplan').onchange = function (e) { var id = e.target.dataset.id; if (!id) return; if (e.target.checked) P.done[id] = 1; else delete P.done[id]; ls('cpplan', P); e.target.closest('tr').classList.toggle('dn', e.target.checked); };
      q('#pr').onclick = function () { window.print(); }; q('#cl').onclick = function () { P = null; ls('cpplan', null); form(); };
    }
    form();
  };

  /* ---------- অগ্রগতি ---------- */
  apps.progress = function () {
    var st = ls('cpstreak') || {}, sub = ls('cpsub') || {}, hist = ls('cphist') || {}, mis = ls('cpmistakes') || {}, cu = ls('cpcustom') || [], day = ls('cpday'), hk = Object.keys(hist), sk = Object.keys(sub);
    function card(v, t) { return '<div class="tstat"><b>' + v + '</b><span>' + t + '</span></div>'; }
    var h = '<div class="tstats">' + card(bn(st.n || 0), 'টানা দিন') + card(bn(st.best || 0), 'সেরা টানা দিন') + card(bn(hk.length), 'মক টেস্ট দেওয়া') + card(bn(cu.length), 'নিজের বানানো টেস্ট') + card(bn(Object.keys(mis).length), 'ভুল খাতায় প্রশ্ন') + '</div>';
    if (!st.n && !hk.length && !cu.length && !sk.length) h += res('bad', 'এই ফোনে এখনও কোনো হিসাব জমেনি। <a href="/daily/">আজকের ১০</a> দিয়ে শুরু করুন, তারপর এখানে ফিরে আসুন।');
    if (sk.length) h += '<h2 class="th2">কোন বিষয়ে কেমন (আজকের ১০ থেকে)</h2>' + sk.map(function (k) { var p = Math.round(sub[k].r * 100 / sub[k].t); return '<div class="tbar"><span>' + esc(k) + ' · ' + bn(sub[k].r) + '/' + bn(sub[k].t) + '</span><div><i style="width:' + p + '%"></i></div><b>' + bn(p) + '%</b></div>'; }).join('');
    if (hk.length) h += '<h2 class="th2">মক টেস্টের নম্বর</h2><table class="ttab">' + hk.sort(function (a, b) { return (hist[b].at || 0) - (hist[a].at || 0); }).slice(0, 15).map(function (k) { var x = hist[k]; return '<tr><td>' + esc(k) + '</td><td>' + bn(r2(x.score)) + ' / ' + bn(x.max) + '</td><td>' + (x.at ? fd(new Date(x.at)) : '') + '</td></tr>'; }).join('') + '</table>';
    if (cu.length) h += '<h2 class="th2">নিজের বানানো টেস্ট</h2><table class="ttab">' + cu.slice(-10).reverse().map(function (x) { return '<tr><td>' + fd(new Date(x.at)) + '</td><td>' + bn(x.s) + ' / ' + bn(x.n) + '</td><td>ঠিক ' + bn(x.r) + ' · ভুল ' + bn(x.w) + '</td></tr>'; }).join('') + '</table>';
    h += '<p class="tnote">' + (day && day.d ? 'শেষ আজকের ১০: ' + bn(day.r) + '/' + bn(day.m) + '। ' : '') + 'এই হিসাব শুধু এই ফোনের ব্রাউজারে থাকে। ব্রাউজারের ডেটা মুছলে হিসাবও মুছে যায়।</p>';
    root.innerHTML = h;
  };

  /* ---------- দিন গোনা (পরীক্ষার ক্যালেন্ডার) ---------- */
  apps.cal = function () {
    var t = new Date(); t = new Date(t.getFullYear(), t.getMonth(), t.getDate());
    qa('.tcd').forEach(function (x) {
      var d = pd(x.dataset.d), e = pd(x.dataset.e) || d, h, c = 'na';
      if (!d) h = '<b>?</b><span>তারিখ নেই</span>';
      else if (t > e) { h = '<b>✓</b><span>হয়ে গেছে</span>'; c = 'dn'; }
      else if (t >= d) { h = '<b>আজ</b><span>পরীক্ষা চলছে</span>'; c = 'on'; }
      else { var n = Math.round((d - t) / 864e5); h = '<b>' + bn(n) + '</b><span>দিন বাকি</span>'; c = n <= 14 ? 'on' : 'up'; }
      x.innerHTML = h; x.className = 'tcd ' + c;
    });
    var tm = addD(t, 1), on = { 0: [], 1: [] };
    qa('.tcd').forEach(function (x) { var ds = (x.dataset.days || '').split(','); if (ds.indexOf(iso(t)) >= 0) on[0].push(x.dataset.n); if (ds.indexOf(iso(tm)) >= 0) on[1].push(x.dataset.n); });
    var box = q('#tday'); if (box) box.innerHTML = '<b>আজ (' + fd(t) + '):</b> ' + (on[0].length ? esc(on[0].join(', ')) : 'আমাদের তালিকার কোনো পরীক্ষা নেই') + '<br><b>কাল (' + fd(tm) + '):</b> ' + (on[1].length ? esc(on[1].join(', ')) : 'আমাদের তালিকার কোনো পরীক্ষা নেই') + '<small>তালিকায় শুধু WBPSC, WB Police, রেল ও SSC-র বড় পরীক্ষা ধরা আছে।</small>';
  };

  /* ---------- লেখার অনুশীলন (Clerkship পার্ট ২) ---------- */
  apps.write = function () {
    var W = T.write, G = { A: 'গ্রুপ A · ইংরেজি', B: 'গ্রুপ B · বাংলা' }, cur = 'A';
    function draw() {
      root.innerHTML = '<div class="tchk">' + Object.keys(G).map(function (g) { return '<label class="' + (g === cur ? 'tsel' : '') + '"><input type="radio" name="g" value="' + g + '"' + (g === cur ? ' checked' : '') + '> ' + G[g] + '</label>'; }).join('') + '</div>' +
        W.map(function (x, i) { if (x.g !== cur) return ''; var v = ls('cpw:' + i) || '';
          return '<div class="tw" data-i="' + i + '"><span class="ntag">' + esc(x.k) + '</span><p class="twq">' + x.q + '</p><textarea rows="7" placeholder="এখানে লিখুন…">' + esc(v) + '</textarea><div class="twm"><span class="twc"></span><span class="twt"></span></div><button class="btn dark tws">নমুনা উত্তর দেখুন</button><div class="twa" hidden>' + x.a + '</div></div>'; }).join('');
      qa('input[name=g]').forEach(function (r) { r.onchange = function () { cur = r.value; draw(); }; });
      qa('.tw').forEach(function (b) {
        var ta = q('textarea', b), i = b.dataset.i, t0 = 0, iv;
        function cnt() { var n = (ta.value.trim().match(/\S+/g) || []).length; q('.twc', b).textContent = 'শব্দ: ' + bn(n); } cnt();
        ta.oninput = function () { cnt(); ls('cpw:' + i, ta.value); if (!t0) { t0 = Date.now(); iv = setInterval(function () { if (!document.body.contains(b)) return clearInterval(iv); var s = Math.floor((Date.now() - t0) / 1000); q('.twt', b).textContent = '⏱ ' + bn(Math.floor(s / 60)) + ':' + bn(('0' + s % 60).slice(-2)) + (s > 600 ? ' · দশ মিনিট পেরিয়েছে' : ''); }, 1000); } };
        q('.tws', b).onclick = function () { var a = q('.twa', b); a.hidden = !a.hidden; this.textContent = a.hidden ? 'নমুনা উত্তর দেখুন' : 'নমুনা উত্তর ঢাকুন'; clearInterval(iv); };
      });
    }
    draw();
  };

  var f = apps[root.getAttribute('data-tool')]; if (f) f();
})();
