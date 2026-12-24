/* আজকের ১০ + ভুল খাতা। সব তথ্য শুধু এই ফোনে (localStorage) থাকে। */
(function () {
  'use strict';
  var root = document.getElementById('dailyapp');
  if (!root) return;
  var MODE = root.getAttribute('data-mode');
  var BN = '০১২৩৪৫৬৭৮৯', DAY = 86400000;
  function bn(x) { return String(x).replace(/\d/g, function (d) { return BN[d]; }); }
  function ls(k, v) { try { if (v === undefined) return JSON.parse(localStorage.getItem(k)); localStorage.setItem(k, JSON.stringify(v)); } catch (e) { return null; } }
  // ভারতীয় সময়ে আজ কত নম্বর দিন
  function today() { return Math.floor((Date.now() + 19800000) / DAY); }
  function rng(seed) { return function () { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; }; }
  function streak() { var s = ls('cpstreak') || { last: 0, n: 0, best: 0, freeze: 0 }; return s; }
  // একদিন বাদ গেলে, সপ্তাহে একবার ধারা ভাঙে না
  function mark() {
    var s = streak(), t = today();
    if (s.last === t) return s;
    if (s.last === t - 1) s.n++;
    else if (s.last === t - 2 && t - (s.freeze || 0) > 7) { s.n++; s.freeze = t; }
    else s.n = 1;
    s.last = t; s.best = Math.max(s.best || 0, s.n); ls('cpstreak', s); return s;
  }
  function alive() { var s = streak(), g = today() - s.last; return g <= 1 || (g === 2 && today() - (s.freeze || 0) > 7) ? s.n : 0; }
  function book() { return ls('cpmistakes') || {}; }
  function dueList() { var b = book(), n = Date.now(); return Object.keys(b).filter(function (k) { return b[k].due <= n; }).map(function (k) { return b[k]; }); }
  var GAP = [1, 3, 7];
  function record(q, ok) {
    var b = book(), e = b[q.q];
    if (!ok) b[q.q] = { q: q.q, o: q.o, a: q.a, ex: q.ex || '', box: 0, due: Date.now() + DAY };
    else if (e) { e.box++; if (e.box >= 3) delete b[q.q]; else e.due = Date.now() + GAP[e.box] * DAY; }
    ls('cpmistakes', b);
  }
  function left() {
    var d = Math.floor(Date.UTC(2027, 0, 2) / DAY) - today();
    return d > 0 ? '<a href="/rrb-ntpc-ug/">🚆 NTPC UG শুরু হতে <b>' + bn(d) + '</b> দিন</a>' : '';
  }
  function head() {
    var s = streak();
    return '<div class="dq-bar">' + left() + '<span>🔥 টানা <b>' + bn(alive()) + '</b> দিন</span><span>🏆 সেরা <b>' + bn(+s.best || 0) + '</b></span><a href="/mistakes/">📕 ভুল খাতা <b>' + bn(Object.keys(book()).length) + '</b></a></div>';
  }
  function play(list, done) {
    var i = 0, right = 0, marks = '';
    function show() {
      var raw = list[i], q = { q: clean(raw.q), o: raw.o.map(clean), a: +raw.a, ex: clean(raw.ex || ''), sec: raw.sec ? clean(raw.sec) : '' };
      root.innerHTML = head() + '<div class="dq-card"><div class="dq-n">প্রশ্ন ' + bn(i + 1) + ' / ' + bn(list.length) + (q.sec ? ' · ' + q.sec : '') + '</div><div class="dq-q">' + q.q + '</div>' +
        q.o.map(function (o, k) { return '<button class="dq-o" data-k="' + k + '">' + o + '</button>'; }).join('') + '<div class="dq-ex" hidden></div><button class="btn pri dq-nx" hidden>পরের প্রশ্ন →</button></div>';
      var opts = root.querySelectorAll('.dq-o');
      Array.prototype.forEach.call(opts, function (b) {
        b.onclick = function () {
          var k = +b.getAttribute('data-k'), ok = k === q.a;
          Array.prototype.forEach.call(opts, function (x) { x.disabled = true; });
          opts[q.a].classList.add('ok'); if (!ok) b.classList.add('no');
          if (ok) right++; marks += ok ? '🟩' : '🟥';
          record(raw, ok);
          var sub = ls('cpsub') || {}; if (raw.sec) { var x = sub[raw.sec] || { r: 0, t: 0 }; x.t++; if (ok) x.r++; sub[raw.sec] = x; ls('cpsub', sub); }
          var ex = root.querySelector('.dq-ex'); ex.hidden = false; ex.innerHTML = (ok ? '✅ ঠিক। ' : '❌ হল না। ') + (q.ex || '');
          var nx = root.querySelector('.dq-nx'); nx.hidden = false; if (i === list.length - 1) nx.textContent = 'ফল দেখুন →';
          nx.onclick = function () { i++; if (i < list.length) show(); else done(right, marks); };
        };
      });
    }
    show();
  }
  function weak() {
    var sub = ls('cpsub') || {}, rows = Object.keys(sub).map(function (k) { return { k: k, p: Math.round(sub[k].r * 100 / sub[k].t), t: sub[k].t }; }).sort(function (a, b) { return a.p - b.p; });
    if (!rows.length) return '';
    return '<div class="dq-sub"><h3>এ পর্যন্ত কোন বিষয়ে কেমন</h3>' + rows.map(function (r) { return '<div><span>' + clean(r.k) + ' (' + bn(r.t) + 'টা)</span><i><b style="width:' + r.p + '%"></b></i><em>' + bn(r.p) + '%</em></div>'; }).join('') + '<p><a href="/practice/">দুর্বল বিষয়ের অধ্যায় টেস্ট দিন →</a></p></div>';
  }
  function finishDaily(res) {
    var text = 'চাকরির পাঠশালার আজকের ১০-এ আমি পেলাম ' + bn(res.r) + '/১০\n' + res.m + '\nটানা ' + bn(alive()) + ' দিন। তুমি কত পাবে? https://chakrirpathshala.in/daily/';
    var msg = res.r >= 8 ? 'দারুণ হয়েছে।' : res.r >= 5 ? 'ভালো। ভুলগুলো খাতায় উঠে গেছে।' : 'আজ কঠিন গেল। খাতার প্রশ্নগুলো কাল আবার দেখুন।';
    root.innerHTML = head() + '<div class="dq-card dq-end"><div class="dq-score">' + bn(res.r) + '/১০</div><div class="dq-m">' + clean(res.m) + '</div><p>' + msg + ' নতুন দশটা প্রশ্ন আসবে রাত ১২টার পরে।</p><div class="btns" style="justify-content:center"><a class="btn pri" target="_blank" rel="noopener" href="https://wa.me/?text=' + encodeURIComponent(text) + '">WhatsApp-এ বন্ধুকে চ্যালেঞ্জ</a><a class="btn" href="/mistakes/">ভুল খাতা</a></div></div>' + weak();
  }
  // নেট ছাড়া চালানো আর ফোনে বসানো
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('/sw.js').catch(function () {});
  window.addEventListener('beforeinstallprompt', function (e) {
    e.preventDefault();
    if (document.getElementById('dq-inst')) return;
    var b = document.createElement('button'); b.id = 'dq-inst'; b.className = 'btn pri'; b.style.marginTop = '14px'; b.textContent = '📲 ফোনে অ্যাপের মতো বসান';
    b.onclick = function () { e.prompt(); b.remove(); };
    root.parentNode.insertBefore(b, root.nextSibling);
  });
  var KEYS = ['cpstreak', 'cpmistakes', 'cpsub', 'cpday'];
  var sv = document.getElementById('dq-save'), ld = document.getElementById('dq-load'), msg = document.getElementById('dq-msg');
  if (sv) sv.onclick = function () {
    var o = {}; KEYS.forEach(function (k) { var v = ls(k); if (v) o[k] = v; });
    var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(o)], { type: 'application/json' })); a.download = 'pathshala-backup.json'; document.body.appendChild(a); a.click(); a.remove();
  };
  if (ld) ld.onchange = function () {
    var f = ld.files[0]; if (!f) return;
    f.text().then(function (t) {
      var o = JSON.parse(t), n = 0;
      KEYS.forEach(function (k) { if (o[k] && typeof o[k] === 'object') { ls(k, o[k]); n++; } });
      if (!n) throw 0; location.reload();
    }).catch(function () { msg.textContent = 'এই ফাইলটা পড়া গেল না।'; });
  };
  // ব্যাকআপ থেকে ফেরানো লেখায় যেন কোড না চলে
  function clean(t) { return String(t).replace(/<(?!\/?(b|sup|sub)>)/g, '&lt;'); }
  if (MODE === 'daily') {
    var done = ls('cpday');
    if (done && done.d === today()) return finishDaily(done);
    root.innerHTML = '<div class="mk-load">প্রশ্ন আসছে…</div>';
    fetch('/data/qpool.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (pool) {
      var R = rng(today() * 7919 + 17), list = [];
      [['অঙ্ক', 3], ['রিজনিং', 2], ['ইংরেজি', 2], ['সাধারণ জ্ঞান', 3]].forEach(function (p) {
        var a = pool[p[0]].slice();
        for (var n = 0; n < p[1]; n++) { R(); var q = a.splice(Math.floor(R() * a.length), 1)[0]; q.sec = p[0]; list.push(q); }
      });
      play(list, function (r, m) { mark(); ls('cpday', { d: today(), r: r, m: m }); finishDaily({ r: r, m: m }); });
    }).catch(function () { root.innerHTML = '<div class="mk-load">প্রশ্ন লোড হয়নি। নেট দেখে পাতাটা আবার খুলুন।</div>'; });
  } else {
    var due = dueList(), all = Object.keys(book()).length;
    var intro = function () {
      root.innerHTML = head() + '<div class="dq-card dq-end">' + (due.length ? '<p>আজ আবার দেখার মতো <b>' + bn(due.length) + 'টা</b> প্রশ্ন আছে।</p><button class="btn pri dq-go">শুরু করুন →</button>' : all ? '<p>খাতায় ' + bn(all) + 'টা প্রশ্ন আছে, তবে আজ কোনোটার পালা নেই। কাল আবার আসুন।</p><a class="btn pri" href="/daily/">আজকের ১০ দিন</a>' : '<p>খাতা এখনও ফাঁকা। কুইজ বা টেস্টে কোনো প্রশ্ন ভুল হলে এখানে নিজে থেকেই জমা হবে।</p><a class="btn pri" href="/daily/">আজকের ১০ দিন</a>') + '</div>' + weak();
      var g = root.querySelector('.dq-go');
      if (g) g.onclick = function () { play(due.slice(0, 15), function (r) { mark(); root.innerHTML = head() + '<div class="dq-card dq-end"><div class="dq-score">' + bn(r) + '/' + bn(Math.min(15, due.length)) + '</div><p>ঠিক হওয়া প্রশ্ন কয়েক দিন পরে আবার আসবে। তিনবার ঠিক হলে খাতা থেকে উঠে যাবে।</p><a class="btn pri" href="/mistakes/">খাতায় ফিরুন</a></div>'; due = dueList(); }); };
    };
    intro();
  }
})();
