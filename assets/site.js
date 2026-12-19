/* حركة الموقع: كشيدة تمتد، ظهور عند التمرير، تصفية المشاركات، تكبير الصور، تشغيل اللقاءات */
(function () {
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var TATWEEL = '\u0640';

  /* 1. الكشيدة تمتد حين يدخل العنوان الشاشة */
  function prepare(el) {
    var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    var nodes = [], n;
    while ((n = walker.nextNode())) if (n.nodeValue.indexOf(TATWEEL) > -1) nodes.push(n);
    nodes.forEach(function (node) {
      var parts = node.nodeValue.split(/(\u0640+)/);
      var frag = document.createDocumentFragment();
      parts.forEach(function (p) {
        if (p && p[0] === TATWEEL) {
          var s = document.createElement('span');
          s.className = 'kashida';
          s.dataset.full = p.length;
          s.textContent = TATWEEL;
          frag.appendChild(s);
        } else if (p) frag.appendChild(document.createTextNode(p));
      });
      node.parentNode.replaceChild(frag, node);
    });
  }
  function stretch(el, extra) {
    el.querySelectorAll('.kashida').forEach(function (s, i) {
      var target = (+s.dataset.full) + (extra || 0), len = s.textContent.length;
      clearInterval(s._t);
      s._t = setInterval(function () {
        if (len === target) return clearInterval(s._t);
        len += len < target ? 1 : -1;
        s.textContent = new Array(len + 1).join(TATWEEL);
      }, 90 + i * 25);
    });
  }
  var heads = document.querySelectorAll('h1, h2');
  if (!calm && 'IntersectionObserver' in window) {
    heads.forEach(prepare);
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { stretch(e.target, 0); io.unobserve(e.target); }
      });
    }, { threshold: 0.6 });
    heads.forEach(function (h) { io.observe(h); });
    /* ما هو ظاهر عند فتح الصفحة يمتد مباشرة */
    var kick = function () {
      heads.forEach(function (h) {
        var r = h.getBoundingClientRect();
        if (r.top < window.innerHeight && r.bottom > 0) { stretch(h, 0); io.unobserve(h); }
      });
    };
    setTimeout(kick, 350);
    /* الاسم في الصفحة الرئيسة يزداد مدًّا عند المرور عليه */
    var name = document.querySelector('.title-page h1');
    if (name) {
      name.addEventListener('mouseenter', function () { stretch(name, 3); });
      name.addEventListener('mouseleave', function () { stretch(name, 0); });
    }
  }

  /* رزمة الصور: ضغطة تنقل الصورة العليا إلى آخر الرزمة */
  var prints = document.querySelector('.prints');
  if (prints) {
    var busy = false;
    prints.addEventListener('click', function () {
      if (busy) return;
      var all = [].slice.call(prints.querySelectorAll('.print')), n = all.length;
      var top = all.filter(function (p) { return p.dataset.pos === '0'; })[0];
      var turn = function () {
        all.forEach(function (p) { p.dataset.pos = ((+p.dataset.pos) - 1 + n) % n; });
        top.classList.remove('fly'); busy = false;
      };
      if (calm) return turn();
      busy = true; top.classList.add('fly'); setTimeout(turn, 420);
    });
  }

  /* 2. ظهور الأقسام عند التمرير */
  if (!calm && 'IntersectionObserver' in window) {
    var items = document.querySelectorAll('.rows .row, .fihris li, .thabat li, .sijill > div, .books li, .shot, .videos li, .hashiya section, .tags li');
    var rev = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); rev.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el, i) {
      var r0 = el.getBoundingClientRect();
      if (r0.top < window.innerHeight && r0.bottom > 0) return; /* الظاهر عند الفتح يبقى ظاهرًا */
      el.classList.add('reveal');
      el.style.transitionDelay = (i % 6) * 60 + 'ms';
      rev.observe(el);
    });
    setTimeout(function () {
      items.forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.top < window.innerHeight && r.bottom > 0) el.classList.add('in');
      });
    }, 200);
  }

  /* 3. تصفية سجل المشاركات */
  var filter = document.querySelector('.filter');
  if (filter) {
    var rows = document.querySelectorAll('.sijill.talks > div');
    var count = filter.querySelector('.count');
    var apply = function (kind) {
      var shown = 0;
      rows.forEach(function (r) {
        var ok = kind === 'all' || r.dataset.kind === kind;
        r.hidden = !ok;
        if (ok) { shown++; r.classList.add('in'); }
      });
      filter.querySelectorAll('button').forEach(function (b) {
        b.setAttribute('aria-pressed', b.dataset.filter === kind ? 'true' : 'false');
      });
      count.textContent = document.documentElement.lang === 'en' ? (shown === 1 ? '1 entry' : shown + ' entries') : shown === 1 ? 'مشاركة واحدة' : shown === 2 ? 'مشاركتان' : shown <= 10 ? shown + ' مشاركات' : shown + ' مشاركة';
    };
    filter.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-filter]');
      if (b) apply(b.dataset.filter);
    });
    apply('all');
  }

  /* 4. تكبير الصور */
  var box = document.querySelector('.lightbox');
  if (box && box.showModal) {
    document.addEventListener('click', function (e) {
      var z = e.target.closest('.zoom');
      if (z) {
        box.querySelector('img').src = z.dataset.full;
        box.querySelector('img').alt = z.dataset.caption;
        box.querySelector('figcaption').textContent = z.dataset.caption;
        box.showModal();
      } else if (e.target === box || e.target.closest('.lightbox button')) box.close();
    });
  }

  /* 5. اللقاءات المصورة تُحمَّل عند الضغط فقط */
  document.addEventListener('click', function (e) {
    var v = e.target.closest('.video');
    if (!v) return;
    var f = document.createElement('iframe');
    f.src = 'https://www.youtube-nocookie.com/embed/' + v.dataset.id + '?autoplay=1';
    f.allow = 'autoplay; encrypted-media; picture-in-picture';
    f.allowFullscreen = true;
    f.title = v.getAttribute('aria-label');
    v.replaceWith(f);
  });

  /* 6. أغلفة الكتب تميل مع المؤشر */
  if (!calm) {
    document.querySelectorAll('.cover').forEach(function (c) {
      c.addEventListener('mousemove', function (e) {
        var r = c.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
        c.style.transform = 'perspective(700px) rotateY(' + (x * 14) + 'deg) rotateX(' + (-y * 10) + 'deg)';
      });
      c.addEventListener('mouseleave', function () { c.style.transform = ''; });
    });
  }
})();

/* تناوب ثنائيات العنوان في الواجهة */
(function () {
  var box = document.querySelector('.identity.rotating .pairs');
  if (!box) return;
  var items = box.querySelectorAll('.pair');
  if (items.length < 2) return;
  var i = 0, timer = null;
  function next() {
    items[i].classList.remove('is-on');
    i = (i + 1) % items.length;
    items[i].classList.add('is-on');
  }
  function start() { if (!timer) timer = setInterval(next, 3600); }
  function stop() { clearInterval(timer); timer = null; }
  document.addEventListener('visibilitychange', function () { document.hidden ? stop() : start(); });
  start();
})();

/* أحدث الإضافات: سهمان للتنقل دون حركة تلقائية */
(function () {
  var t = document.querySelector('.latest-track');
  if (!t) return;
  var box = t.closest('.latest'), prev = box.querySelector('.prev'), next = box.querySelector('.next');
  var rtl = getComputedStyle(t).direction === 'rtl';
  function step() { var li = t.querySelector('li'); return li ? li.getBoundingClientRect().width : t.clientWidth; }
  function go(n) { t.scrollBy({ left: (rtl ? -1 : 1) * n * step() }); }
  function update() {
    var max = t.scrollWidth - t.clientWidth, x = Math.abs(t.scrollLeft);
    prev.disabled = x < 4; next.disabled = x > max - 4;
  }
  prev.addEventListener('click', function () { go(-1); });
  next.addEventListener('click', function () { go(1); });
  t.addEventListener('scroll', update, { passive: true });
  window.addEventListener('resize', update);
  update();
})();
