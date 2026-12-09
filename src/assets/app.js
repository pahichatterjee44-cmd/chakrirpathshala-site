// চাকরির পাঠশালা — interactions
(function () {
  var hdr = document.querySelector('.hdr');
  var bar = document.querySelector('.progress');
  var top = document.querySelector('.totop');
  function onScroll() {
    var y = window.scrollY;
    if (hdr) hdr.classList.toggle('scrolled', y > 10);
    if (top) top.classList.toggle('show', y > 600);
    if (bar) {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.width = (h > 0 ? (y / h) * 100 : 0) + '%';
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (top) top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });

  // mobile menu
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  if (burger && nav) burger.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // reveal on scroll
  var els = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0, rootMargin: '0px 0px -8% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('in'); }); }

  // counters (Bengali digits)
  var bn = '০১২৩৪৫৬৭৮৯';
  function toBn(n) { return String(n).replace(/\d/g, function (d) { return bn[d]; }); }
  var cs = document.querySelectorAll('[data-count]');
  function run(el) {
    var end = +el.getAttribute('data-count'), suf = el.getAttribute('data-suf') || '', t0 = null;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min((t - t0) / 1600, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
      el.textContent = toBn(v) + suf;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  if ('IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { run(e.target); co.unobserve(e.target); } });
    });
    cs.forEach(function (c) { co.observe(c); });
  }

  // store filters
  var fb = document.querySelectorAll('.filters button');
  fb.forEach(function (b) {
    b.addEventListener('click', function () {
      fb.forEach(function (x) { x.classList.remove('on'); x.setAttribute('aria-pressed', 'false'); });
      b.classList.add('on'); b.setAttribute('aria-pressed', 'true');
      var f = b.getAttribute('data-f');
      document.querySelectorAll('.prod').forEach(function (p) {
        p.classList.toggle('hide', f !== 'all' && p.getAttribute('data-cat') !== f);
      });
    });
  });

  // subtle tilt on product cards (desktop only)
  if (window.matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches) {
    document.querySelectorAll('.prod,.feat').forEach(function (c) {
      c.addEventListener('mousemove', function (e) {
        var r = c.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        c.style.transform = 'translateY(-8px) rotateX(' + (-y * 5) + 'deg) rotateY(' + (x * 5) + 'deg)';
      });
      c.addEventListener('mouseleave', function () { c.style.transform = ''; });
    });
  }
})();

// practice quiz
(function () {
  var bn = '০১২৩৪৫৬৭৮৯';
  function toBn(n) { return String(n).replace(/\d/g, function (d) { return bn[d]; }); }
  document.querySelectorAll('[data-quiz]').forEach(function (qz) {
    var qs = qz.querySelectorAll('.qq'), right = 0, done = 0, score = qz.querySelector('.qscore');
    qs.forEach(function (q) {
      q.querySelectorAll('.qo').forEach(function (b) {
        b.addEventListener('click', function () {
          if (q.classList.contains('done')) return;
          var ok = b.getAttribute('data-ok') === '1';
          q.classList.add('done', ok ? 'right' : 'wrong');
          q.querySelectorAll('.qo').forEach(function (x) {
            x.disabled = true;
            if (x.getAttribute('data-ok') === '1') x.classList.add('ok');
          });
          if (!ok) b.classList.add('no');
          var e = q.querySelector('.qe'); if (e) e.hidden = false;
          done++; if (ok) right++;
          if (score) score.textContent = done < qs.length
            ? toBn(done) + 'টি করেছেন, সঠিক ' + toBn(right) + 'টি'
            : '🎉 শেষ! ' + toBn(qs.length) + 'টির মধ্যে সঠিক ' + toBn(right) + 'টি' + (right === qs.length ? ' — দারুণ!' : ' — ভুলগুলো আরেকবার দেখে নিন।');
        });
      });
    });
  });
})();

(function(){var b=document.getElementById('offerbar');if(!b)return;var k='cp_offer_x';var off=false;try{off=sessionStorage.getItem(k)==='1'}catch(e){}
if(off||location.pathname.indexOf('/store/')===0)return;var shown=false;window.addEventListener('scroll',function(){if(!shown&&window.scrollY>500){b.hidden=false;shown=true}},{passive:true});
document.getElementById('offerx').addEventListener('click',function(){b.hidden=true;try{sessionStorage.setItem(k,'1')}catch(e){}})
  // ===== v7 motion =====
  (function(){
    var rm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    // scroll progress bar
    var bar = document.createElement('div'); bar.id = 'sprog'; document.body.appendChild(bar);
    var heroes = document.querySelectorAll('.phero.has-pic,.hero.has-pic');
    function onScroll(){
      var h = document.documentElement, max = h.scrollHeight - h.clientHeight;
      bar.style.transform = 'scaleX(' + (max > 0 ? h.scrollTop / max : 0) + ')';
      if (!rm) heroes.forEach(function(el){ el.style.backgroundPosition = 'center right, center ' + (50 + window.scrollY * 0.06) + '%'; });
    }
    window.addEventListener('scroll', onScroll, {passive:true}); onScroll();
    if (rm || !('IntersectionObserver' in window)) return;
    // auto reveal: বিভিন্ন জিনিসে বিভিন্ন মোশন, গ্রিডে ধাপে ধাপে
    var kinds = ['up','left','right','zoom','flip'];
    var sel = '.ncard,.prod,.feat,.step,.faq details,.tday,.qq,.prose>h2,.prose>p,.prose>ul,.prose>ol,.prose table,.nfig,.ctabox,.sec-head,.brbanner,.stat,.share,.tgrid>*';
    var items = document.querySelectorAll(sel), mo = new IntersectionObserver(function(es){
      es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); mo.unobserve(e.target); } });
    }, {threshold:0.08, rootMargin:'0px 0px -6% 0px'});
    items.forEach(function(el){
      if (el.classList.contains('rv') && el.classList.contains('in')) return;
      var r = el.getBoundingClientRect(); if (r.top < window.innerHeight * 0.9) return; // প্রথম স্ক্রিনে যা আছে তা সঙ্গে সঙ্গে দেখাও
      var par = el.parentElement, idx = par ? Array.prototype.indexOf.call(par.children, el) : 0;
      var k = el.matches('.prose>p,.prose>ul,.prose>ol') ? 'up' : el.matches('.nfig,.prose table') ? 'zoom' : el.matches('.prose>h2,.sec-head') ? (idx % 2 ? 'right' : 'left') : el.matches('.ctabox,.brbanner') ? 'flip' : kinds[idx % kinds.length];
      el.classList.add('mo', k);
      el.style.transitionDelay = (el.matches('.prose>*') ? 0 : Math.min(idx % 4, 3) * 0.12) + 's';
      mo.observe(el);
    });
    // সব কার্ডে হালকা 3D টিল্ট (ডেস্কটপ)
    if (window.matchMedia('(hover:hover)').matches) {
      document.querySelectorAll('.ncard,.feat,.tday').forEach(function(c){
        c.classList.add('tilt');
        c.addEventListener('mousemove', function(ev){ var b = c.getBoundingClientRect(), x = (ev.clientX - b.left) / b.width - .5, y = (ev.clientY - b.top) / b.height - .5;
          c.style.transform = 'perspective(800px) rotateY(' + (x * 7) + 'deg) rotateX(' + (-y * 7) + 'deg) translateY(-6px)'; });
        c.addEventListener('mouseleave', function(){ c.style.transform = ''; });
      });
    }
  })();
})();
