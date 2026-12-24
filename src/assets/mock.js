/* চাকরির পাঠশালা — মক টেস্ট ইঞ্জিন (Testbook-ধাঁচের) */
(function () {
  'use strict';
  var root = document.getElementById('mockapp');
  if (!root) return;
  var SRC = root.getAttribute('data-src'), ENC = root.getAttribute('data-enc') === '1',
      PACK = root.getAttribute('data-pack') || '', SALT = root.getAttribute('data-salt') || 'cp',
      BUY = root.getAttribute('data-buy') || '/store/', TID = root.getAttribute('data-id') || SRC,
      NEXT = root.getAttribute('data-next') || '', LIST = root.getAttribute('data-list') || '/mock/';
  var BN = '০১২৩৪৫৬৭৮৯';
  function bn(x) { return String(x).replace(/\d/g, function (d) { return BN[d]; }); }
  function esc(s) { return String(s == null ? '' : s); }
  function $(s, e) { return (e || document).querySelector(s); }
  function $$(s, e) { return Array.prototype.slice.call((e || document).querySelectorAll(s)); }
  function ls(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k)); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  function b64(s) { var b = atob(s), u = new Uint8Array(b.length); for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u; }

  async function decrypt(blob, code) {
    var enc = new TextEncoder();
    var base = await crypto.subtle.importKey('raw', enc.encode(code.trim().toUpperCase()), 'PBKDF2', false, ['deriveKey']);
    var key = await crypto.subtle.deriveKey({ name: 'PBKDF2', salt: enc.encode(SALT), iterations: 150000, hash: 'SHA-256' }, base, { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
    var pt = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b64(blob.iv) }, key, b64(blob.ct));
    return JSON.parse(new TextDecoder().decode(pt));
  }

  function load() {
    root.innerHTML = '<div class="mk-load">⏳ টেস্ট লোড হচ্ছে…</div>';
    fetch(SRC, { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) {
      if (!ENC) return intro(d);
      var saved = ls('cpcode:' + PACK);
      if (saved) return decrypt(d, saved).then(intro).catch(function () { askCode(d, true); });
      askCode(d, false);
    }).catch(function () { root.innerHTML = '<div class="mk-load">টেস্ট লোড হয়নি। নেট চালু আছে কিনা দেখে পাতাটা আবার খুলুন।</div>'; });
  }

  function askCode(blob, bad) {
    root.innerHTML = '<div class="mk-lock"><div class="mk-lockic">🔒</div><h2>এটা পেইড মক টেস্ট</h2>' +
      '<p>প্রথম ৫টা টেস্ট একদম ফ্রি। বাকিগুলো খুলতে প্যাকটা একবার কিনুন — Topmate-এ কেনার সঙ্গে সঙ্গে একটা <b>অ্যাক্সেস কোড</b> পাবেন। কোডটা নিচে বসালেই প্যাকের সব টেস্ট খুলে যাবে (একবার বসালেই এই ফোনে মনে থাকবে)।</p>' +
      '<form class="mk-codef"><input id="mkcode" placeholder="অ্যাক্সেস কোড লিখুন" autocomplete="off" autocapitalize="characters"><button class="btn pri">খুলুন →</button></form>' +
      (bad ? '<p class="mk-err">কোডটা মেলেনি। বানান আর বড় হাতের অক্ষর দেখে আবার দিন।</p>' : '') +
      '<div class="btns" style="justify-content:center;margin-top:14px"><a class="btn pri" href="' + BUY + '" target="_blank" rel="noopener">🛒 প্যাক কিনুন</a><a class="btn" href="' + LIST + '">ফ্রি টেস্টগুলো দিন</a></div></div>';
    $('.mk-codef').addEventListener('submit', function (e) {
      e.preventDefault(); var c = $('#mkcode').value; if (!c.trim()) return;
      var b = $('.mk-codef button'); b.disabled = true; b.textContent = 'মিলিয়ে দেখছি…';
      decrypt(blob, c).then(function (d) { ls('cpcode:' + PACK, c.trim().toUpperCase()); intro(d); }).catch(function () { askCode(blob, true); });
    });
  }

  var T, A, S, cur = 0, timer = null, left = 0, flat = [];

  function intro(d) {
    T = d; flat = [];
    T.sec.forEach(function (s, si) { s.qs.forEach(function (q, qi) { flat.push({ s: si, q: q, i: flat.length }); }); });
    var last = ls('cpres:' + TID);
    var rows = T.sec.map(function (s) { return '<tr><td>' + s.n + '</td><td>' + bn(s.qs.length) + '</td><td>' + bn(s.qs.length * T.pos) + '</td></tr>'; }).join('');
    root.innerHTML = '<div class="mk-intro"><div class="mk-badge">' + esc(T.exam) + '</div><h2>' + esc(T.title) + '</h2>' +
      '<div class="mk-facts"><div><b>' + bn(flat.length) + '</b><span>প্রশ্ন</span></div><div><b>' + bn(flat.length * T.pos) + '</b><span>নম্বর</span></div><div><b>' + bn(T.dur) + '</b><span>মিনিট</span></div><div><b>−' + bn(T.neg) + '</b><span>ভুলে কাটা</span></div></div>' +
      '<table class="mk-tbl"><tr><th>বিভাগ</th><th>প্রশ্ন</th><th>নম্বর</th></tr>' + rows + '</table>' +
      '<ul class="mk-rules"><li>সময় শেষ হলে টেস্ট নিজে থেকেই জমা হয়ে যাবে।</li><li>প্রশ্নের নম্বরে টিপে যেকোনো প্রশ্নে যান। পরে দেখবেন এমন প্রশ্ন <b>রিভিউ-র জন্য চিহ্নিত</b> করে রাখুন।</li><li>জমা দেওয়ার পর পাবেন নম্বর, বিভাগ ধরে বিশ্লেষণ আর প্রতিটা প্রশ্নের বিস্তারিত ব্যাখ্যা।</li><li>আসল পরীক্ষার মতো এক বসায় শেষ করুন — মাঝে পাতা বন্ধ হলেও উত্তর এই ফোনে জমা থাকবে।</li></ul>' +
      (last ? '<p class="mk-last">আগের বার পেয়েছিলেন <b>' + bn(last.score) + ' / ' + bn(last.max) + '</b> — এবার আরও ভালো হবে!</p>' : '') +
      '<div class="btns" style="justify-content:center"><button class="btn pri mk-start">▶ টেস্ট শুরু করুন</button>' + (last ? '<button class="btn mk-sol">📖 আগের উত্তর ও ব্যাখ্যা</button>' : '') + '</div></div>';
    $('.mk-start').onclick = start;
    if (last) $('.mk-sol').onclick = function () { A = last.ans; S = last.st; result(last.secs); };
  }

  function start() {
    var prog = ls('cpprog:' + TID);
    A = prog && prog.ans || flat.map(function () { return -1; });
    S = prog && prog.st || flat.map(function () { return 0; }); // 0 not visited,1 visited,2 answered,3 marked,4 answered+marked
    left = prog && prog.left || T.dur * 60; cur = prog && prog.cur || 0;
    var tabs = T.sec.map(function (s, i) { return '<button class="mk-tab" data-s="' + i + '">' + s.n + '</button>'; }).join('');
    root.innerHTML = '<div class="mk-run"><div class="mk-top"><div class="mk-ttl">' + esc(T.title) + '</div><div class="mk-time">⏱ <span id="mkt"></span></div><button class="mk-palbtn">☰ প্রশ্ন</button></div>' +
      '<div class="mk-tabs">' + tabs + '</div><div class="mk-body"><div class="mk-qwrap"><div id="mkq"></div>' +
      '<div class="mk-act"><button class="mk-b mk-mark">🔖 রিভিউ + পরের</button><button class="mk-b mk-clr">✖ মুছুন</button><button class="mk-b mk-prev">← আগের</button><button class="mk-b pri mk-next">সেভ + পরের →</button></div></div>' +
      '<aside class="mk-pal"><div class="mk-legend"><span><i class="s2"></i>উত্তর দেওয়া</span><span><i class="s1"></i>উত্তর দেননি</span><span><i class="s0"></i>দেখা হয়নি</span><span><i class="s3"></i>রিভিউ</span><span><i class="s4"></i>উত্তর+রিভিউ</span></div><div id="mkpal"></div><button class="btn pri mk-submit">✅ টেস্ট জমা দিন</button></aside></div></div>';
    $$('.mk-tab').forEach(function (b) { b.onclick = function () { var s = +b.getAttribute('data-s'); for (var i = 0; i < flat.length; i++) if (flat[i].s === s) { go(i); break; } }; });
    $('.mk-next').onclick = function () { if (A[cur] >= 0) S[cur] = 2; else if (S[cur] < 2) S[cur] = 1; next(); };
    $('.mk-mark').onclick = function () { S[cur] = A[cur] >= 0 ? 4 : 3; next(); };
    $('.mk-clr').onclick = function () { A[cur] = -1; S[cur] = 1; show(); };
    $('.mk-prev').onclick = function () { if (cur > 0) go(cur - 1); };
    $('.mk-palbtn').onclick = function () { $('.mk-pal').classList.toggle('open'); };
    $('.mk-submit').onclick = confirmSubmit;
    go(cur); tick(); timer = setInterval(tick, 1000);
    window.onbeforeunload = function () { return 'টেস্ট চলছে'; };
  }
  function save() { ls('cpprog:' + TID, { ans: A, st: S, left: left, cur: cur }); }
  function next() { if (cur < flat.length - 1) go(cur + 1); else { show(); save(); $('.mk-pal').classList.add('open'); } }
  function go(i) { cur = i; if (S[i] === 0) S[i] = 1; show(); save(); $('.mk-pal').classList.remove('open'); window.scrollTo({ top: root.offsetTop - 80, behavior: 'smooth' }); }
  function show() {
    var f = flat[cur], q = f.q;
    $$('.mk-tab').forEach(function (b) { b.classList.toggle('on', +b.getAttribute('data-s') === f.s); });
    $('#mkq').innerHTML = '<div class="mk-qn">প্রশ্ন ' + bn(cur + 1) + ' / ' + bn(flat.length) + ' <span>' + T.sec[f.s].n + ' · +' + bn(T.pos) + ' / −' + bn(T.neg) + '</span></div>' +
      '<div class="mk-qt">' + q.q + '</div>' + q.o.map(function (o, k) { return '<label class="mk-opt' + (A[cur] === k ? ' sel' : '') + '"><input type="radio" name="o" ' + (A[cur] === k ? 'checked' : '') + ' value="' + k + '"><b>' + 'কখগঘ'[k] + '</b><span>' + o + '</span></label>'; }).join('');
    $$('.mk-opt input').forEach(function (r) { r.onchange = function () { A[cur] = +r.value; if (S[cur] !== 3 && S[cur] !== 4) S[cur] = 2; else S[cur] = 4; show(); save(); }; });
    $('#mkpal').innerHTML = T.sec.map(function (s, si) {
      return '<div class="mk-psec">' + s.n + '</div><div class="mk-pgrid">' + flat.filter(function (x) { return x.s === si; }).map(function (x) { return '<button class="s' + S[x.i] + (x.i === cur ? ' cur' : '') + '" data-i="' + x.i + '">' + bn(x.i + 1) + '</button>'; }).join('') + '</div>';
    }).join('');
    $$('#mkpal button').forEach(function (b) { b.onclick = function () { go(+b.getAttribute('data-i')); }; });
  }
  function tick() {
    left--; var m = Math.max(0, Math.floor(left / 60)), s = Math.max(0, left % 60);
    var el = $('#mkt'); if (el) { el.textContent = bn((m < 10 ? '0' : '') + m) + ':' + bn((s < 10 ? '0' : '') + s); el.parentNode.classList.toggle('warn', left < 300); }
    if (left % 10 === 0) save();
    if (left <= 0) { clearInterval(timer); finish(); }
  }
  function confirmSubmit() {
    var c = [0, 0, 0, 0, 0]; S.forEach(function (x) { c[x]++; });
    var ans = A.filter(function (x) { return x >= 0; }).length;
    var m = document.createElement('div'); m.className = 'mk-modal';
    m.innerHTML = '<div class="mk-mbox"><h3>টেস্ট জমা দেবেন?</h3><p>উত্তর দিয়েছেন <b>' + bn(ans) + '</b>টা · বাকি <b>' + bn(flat.length - ans) + '</b>টা · রিভিউ-চিহ্ন <b>' + bn(c[3] + c[4]) + '</b>টা</p><p>সময় বাকি ' + $('#mkt').textContent + '</p><div class="btns" style="justify-content:center"><button class="btn mk-no">ফিরে যাই</button><button class="btn pri mk-yes">হ্যাঁ, জমা দিন</button></div></div>';
    document.body.appendChild(m);
    $('.mk-no', m).onclick = function () { m.remove(); };
    $('.mk-yes', m).onclick = function () { m.remove(); finish(); };
  }
  function finish() {
    clearInterval(timer); window.onbeforeunload = null;
    var secs = T.sec.map(function (s) { return { n: s.n, r: 0, w: 0, sk: 0, tot: s.qs.length }; });
    flat.forEach(function (f, i) { var x = secs[f.s]; if (A[i] < 0) x.sk++; else if (A[i] === f.q.a) x.r++; else x.w++; });
    var used = T.dur * 60 - Math.max(0, left);
    var score = 0, max = flat.length * T.pos; secs.forEach(function (x) { x.sc = x.r * T.pos - x.w * T.neg; score += x.sc; });
    score = Math.round(score * 100) / 100;
    // ভুল প্রশ্ন "ভুল খাতা"-য় (এই ফোনেই থাকে)
    var book = ls('cpmistakes') || {};
    flat.forEach(function (f, i) { if (A[i] >= 0 && A[i] !== f.q.a) book[f.q.q] = { q: f.q.q, o: f.q.o, a: f.q.a, ex: f.q.ex || '', box: 0, due: Date.now() }; });
    var keys = Object.keys(book); if (keys.length > 300) keys.slice(0, keys.length - 300).forEach(function (k) { delete book[k]; });
    ls('cpmistakes', book);
    var res = { score: score, max: max, secs: secs, ans: A, st: S, used: used, at: Date.now() };
    ls('cpres:' + TID, res); try { localStorage.removeItem('cpprog:' + TID); } catch (e) {}
    var hist = ls('cphist') || {}; hist[TID] = { score: score, max: max, at: res.at }; ls('cphist', hist);
    result(secs, used);
  }
  function result(secs, used) {
    var r = 0, w = 0, sk = 0, score = 0, max = flat.length * T.pos;
    secs.forEach(function (x) { r += x.r; w += x.w; sk += x.sk; score += x.r * T.pos - x.w * T.neg; });
    score = Math.round(score * 100) / 100;
    var acc = r + w ? Math.round(r * 100 / (r + w)) : 0, pct = Math.max(0, Math.round(score * 100 / max));
    var msg = pct >= 75 ? '🔥 দারুণ! এই গতিতে চললে কাটঅফ পেরোনো সহজ।' : pct >= 55 ? '👍 ভালো হয়েছে। ভুলগুলোর ব্যাখ্যা পড়ে নিন, পরের টেস্টে আরও বাড়বে।' : '💪 শুরুটা এমনই হয়। নিচে প্রতিটা ভুলের ব্যাখ্যা পড়ুন — এটাই সবচেয়ে বড় শেখা।';
    var srows = secs.map(function (x) { var a = x.r + x.w ? Math.round(x.r * 100 / (x.r + x.w)) : 0; return '<tr><td>' + x.n + '</td><td>' + bn(Math.round((x.r * T.pos - x.w * T.neg) * 100) / 100) + ' / ' + bn(x.tot * T.pos) + '</td><td class="g">' + bn(x.r) + '</td><td class="r">' + bn(x.w) + '</td><td>' + bn(x.sk) + '</td><td><div class="mk-bar"><i style="width:' + a + '%"></i></div>' + bn(a) + '%</td></tr>'; }).join('');
    var weak = secs.slice().sort(function (a, b) { return (a.r / (a.tot || 1)) - (b.r / (b.tot || 1)); })[0];
    root.innerHTML = '<div class="mk-res"><div class="mk-score"><div class="mk-ring" style="--p:' + pct + '"><b>' + bn(score) + '</b><span>/ ' + bn(max) + '</span></div><div><h2>আপনার ফল</h2><p>' + msg + '</p>' +
      '<div class="mk-facts"><div><b class="g">' + bn(r) + '</b><span>সঠিক</span></div><div><b class="r">' + bn(w) + '</b><span>ভুল</span></div><div><b>' + bn(sk) + '</b><span>বাদ</span></div><div><b>' + bn(acc) + '%</b><span>নির্ভুলতা</span></div>' + (used ? '<div><b>' + bn(Math.floor(used / 60)) + 'মি</b><span>সময়</span></div>' : '') + '</div></div></div>' +
      '<h3>বিভাগ ধরে বিশ্লেষণ</h3><div class="mk-scroll"><table class="mk-tbl"><tr><th>বিভাগ</th><th>নম্বর</th><th>সঠিক</th><th>ভুল</th><th>বাদ</th><th>নির্ভুলতা</th></tr>' + srows + '</table></div>' +
      (weak ? '<p class="mk-tip">📌 সবচেয়ে বেশি নজর দিন: <b>' + weak.n + '</b>। ভুলে ' + bn(T.neg) + ' নম্বর কাটে — নিশ্চিত না হলে আন্দাজে দাগানোর আগে দুবার ভাবুন।</p>' : '') +
      '<div class="btns" style="justify-content:center;margin:10px 0 20px"><button class="btn mk-again">🔁 আবার দিন</button>' + (NEXT ? '<a class="btn pri" href="' + NEXT + '">পরের টেস্ট →</a>' : '') + '<a class="btn" href="' + LIST + '">সব টেস্ট</a></div>' +
      '<h3>প্রতিটা প্রশ্নের উত্তর ও ব্যাখ্যা</h3><div class="mk-filt"><button data-f="all" class="on">সব</button><button data-f="w">ভুল</button><button data-f="s">বাদ</button><button data-f="r">সঠিক</button></div><div id="mksol"></div></div>';
    $('.mk-again').onclick = function () { start(); };
    function sol(f) {
      $('#mksol').innerHTML = flat.map(function (x, i) {
        var a = A[i], st = a < 0 ? 's' : a === x.q.a ? 'r' : 'w'; if (f !== 'all' && f !== st) return '';
        return '<div class="mk-sq ' + st + '"><div class="mk-qn">প্রশ্ন ' + bn(i + 1) + ' <span>' + T.sec[x.s].n + (x.q.t ? ' · ' + x.q.t : '') + '</span><em>' + (st === 'r' ? '✅ সঠিক' : st === 'w' ? '❌ ভুল' : '⏭ বাদ') + '</em></div><div class="mk-qt">' + x.q.q + '</div>' +
          x.q.o.map(function (o, k) { return '<div class="mk-o' + (k === x.q.a ? ' ok' : '') + (k === a && a !== x.q.a ? ' bad' : '') + '"><b>' + 'কখগঘ'[k] + '</b>' + o + (k === x.q.a ? ' <i>✓ সঠিক উত্তর</i>' : '') + (k === a && a !== x.q.a ? ' <i>আপনার উত্তর</i>' : '') + '</div>'; }).join('') +
          '<div class="mk-ex"><b>ব্যাখ্যা:</b> ' + (x.q.ex || '') + '</div>' + (x.q.ref ? '<div class="mk-ref">📜 ' + x.q.ref + '</div>' : '') + '</div>';
      }).join('') || '<p>এই ভাগে কোনো প্রশ্ন নেই।</p>';
    }
    $$('.mk-filt button').forEach(function (b) { b.onclick = function () { $$('.mk-filt button').forEach(function (x) { x.classList.remove('on'); }); b.classList.add('on'); sol(b.getAttribute('data-f')); }; });
    sol('all'); window.scrollTo({ top: root.offsetTop - 80, behavior: 'smooth' });
  }
  load();
})();
