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

/* القسم الافتتاحي: تبديل الأسئلة ومزامنة الصور */
(function () {
  var qs = document.querySelector('.qs');
  if (!qs) return;
  var items = [].slice.call(qs.querySelectorAll('.q')), n = items.length;
  if (!n) return;
  var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var interval = +qs.dataset.interval || 8000;
  var i = 0, timer = null, held = false, paused = calm;
  var pauseBtn = qs.querySelector('.qs-pause'), countEl = qs.querySelector('.qs-count b');
  var prints = document.querySelector('.prints');
  function photo(key) {
    if (!key || !prints) return;
    var all = [].slice.call(prints.querySelectorAll('.print'));
    var t = -1;
    all.forEach(function (p, j) { if (p.dataset.key === key) t = j; });
    if (t < 0 || all[t].dataset.pos === '0') return;
    var m = all.length;
    all.forEach(function (p, j) { p.dataset.pos = (j - t + m) % m; });
  }
  function show(k) {
    var old = items[i];
    old.classList.remove('is-on'); old.setAttribute('aria-hidden', 'true');
    var a = old.querySelector('.q-link'); if (a) a.setAttribute('tabindex', '-1');
    i = (k + n) % n;
    var cur = items[i];
    cur.classList.add('is-on'); cur.removeAttribute('aria-hidden');
    a = cur.querySelector('.q-link'); if (a) a.removeAttribute('tabindex');
    if (countEl) countEl.textContent = i + 1;
    photo(cur.dataset.photo);
    schedule();
  }
  function schedule() {
    clearTimeout(timer);
    if (!paused && !held && !document.hidden) timer = setTimeout(function () { show(i + 1); }, interval);
  }
  qs.querySelector('.qs-next').addEventListener('click', function () { show(i + 1); });
  qs.querySelector('.qs-prev').addEventListener('click', function () { show(i - 1); });
  function setPaused(v) {
    paused = v; pauseBtn.setAttribute('aria-pressed', v ? 'true' : 'false');
    var ar = document.documentElement.lang === 'ar';
    pauseBtn.setAttribute('aria-label', v ? (ar ? 'تشغيل التنقل التلقائي' : 'Resume automatic rotation') : (ar ? 'إيقاف التنقل التلقائي' : 'Pause automatic rotation'));
    schedule();
  }
  pauseBtn.addEventListener('click', function () { setPaused(!paused); });
  qs.addEventListener('mouseenter', function () { held = true; schedule(); });
  qs.addEventListener('mouseleave', function () { held = false; schedule(); });
  qs.addEventListener('focusin', function () { held = true; schedule(); });
  qs.addEventListener('focusout', function () { held = false; schedule(); });
  document.addEventListener('visibilitychange', schedule);
  if (calm) setPaused(true);
  photo(items[0].dataset.photo);
  schedule();
})();

/* نسخ صيغة الاستشهاد */
document.addEventListener("click", function (ev) {
  var b = ev.target.closest && ev.target.closest(".cite-copy");
  if (!b) return;
  var src = b.previousElementSibling, t = src ? src.innerText.trim() : "";
  var done = function () { var o = b.textContent; b.textContent = b.dataset.done || "✓"; setTimeout(function () { b.textContent = o; }, 1600); };
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(t).then(done, function () {});
  else { var r = document.createRange(); r.selectNodeContents(src); var s = getSelection(); s.removeAllRanges(); s.addRange(r); try { document.execCommand("copy"); done(); } catch (e) {} }
});

/* البحث في الموقع */
(function () {
  var q = document.querySelector(".site-search input");
  if (!q) return;
  var list = document.querySelector(".search-results"), count = document.querySelector(".search-count"), data = null;
  var norm = function (s) {
    return (s || "").toLowerCase().replace(/[\u064B-\u0652\u0670\u0640]/g, "").replace(/[أإآٱ]/g, "ا").replace(/ى/g, "ي")
      .replace(/ة/g, "ه").replace(/ؤ/g, "و").replace(/ئ/g, "ي").replace(/[‑–—]/g, "-").normalize("NFKD").replace(/[\u0300-\u036f]/g, "");
  };
  var esc = function (s) { return (s || "").replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var base = location.pathname.indexOf("/en/") === 0 ? "/" : "/";
  function snippet(x, words) {
    if (!x) return "";
    var n = norm(x), i = n.indexOf(words[0]);
    if (i < 0) return "";
    var a = Math.max(0, i - 60), b = Math.min(x.length, i + 120);
    return (a ? "…" : "") + x.slice(a, b) + (b < x.length ? "…" : "");
  }
  function run() {
    var words = norm(q.value).split(/\s+/).filter(function (w) { return w.length > 1; });
    history.replaceState(null, "", q.value ? "?q=" + encodeURIComponent(q.value) : location.pathname);
    if (!words.length) { list.innerHTML = ""; count.textContent = ""; return; }
    var hits = [];
    data.forEach(function (e) {
      var t = norm(e.t), all = t + " " + norm(e.s) + " " + norm(e.p) + " " + norm(e.x);
      if (!words.every(function (w) { return all.indexOf(w) >= 0; })) return;
      var score = words.reduce(function (s, w) { return s + (t.indexOf(w) >= 0 ? 3 : 0); }, 0);
      hits.push([score, e]);
    });
    hits.sort(function (a, b) { return b[0] - a[0]; });
    count.textContent = hits.length ? hits.length + " " + q.dataset.count : q.dataset.none;
    list.innerHTML = hits.slice(0, 60).map(function (h) {
      var e = h[1], u = /^(https?:|mailto:)/.test(e.u) ? e.u : base + e.u, sn = e.x ? snippet(e.x, words) : e.s;
      return '<li><span class="where">' + esc(e.p) + '</span><a href="' + esc(u) + '">' + esc(e.t) + "</a>" + (sn ? '<span class="sub">' + esc(sn) + "</span>" : "") + "</li>";
    }).join("");
  }
  fetch(q.dataset.index).then(function (r) { return r.json(); }).then(function (d) {
    data = d;
    var p = new URLSearchParams(location.search).get("q");
    if (p) q.value = p;
    run();
  });
  var timer;
  q.addEventListener("input", function () { clearTimeout(timer); if (data) timer = setTimeout(run, 120); });
  q.focus();
})();

/* رسالة عربية حين يكون البريد فارغًا أو غير صحيح */
document.querySelectorAll('input[type="email"][name="email"]').forEach(function (i) {
  if (document.documentElement.lang !== "ar") return;
  i.addEventListener("invalid", function () { i.setCustomValidity(i.value ? "اكتب بريدًا صحيحًا، مثل name@example.com" : "اكتب بريدك أولًا"); });
  i.addEventListener("input", function () { i.setCustomValidity(""); });
});

/* آخر المشاركات: شريط يتحرك وحده ويتوقف عند المرور أو اللمس */
(function () {
  document.querySelectorAll(".news-strip").forEach(function (strip) {
    var ul = strip.querySelector("ul"), prev = strip.querySelector(".prev"), next = strip.querySelector(".next");
    var rtl = getComputedStyle(ul).direction === "rtl", sign = rtl ? -1 : 1;
    var step = function () { var li = ul.querySelector("li"); return li ? li.getBoundingClientRect().width + parseFloat(getComputedStyle(ul).columnGap || 0) : ul.clientWidth; };
    var pos = function () { return Math.abs(ul.scrollLeft); };
    var max = function () { return ul.scrollWidth - ul.clientWidth - 2; };
    var update = function () { if (prev) prev.disabled = pos() <= 2; if (next) next.disabled = pos() >= max(); };
    var go = function (d) { ul.scrollBy({ left: sign * d * step(), behavior: "smooth" }); };
    if (prev) prev.addEventListener("click", function () { go(-1); stop(); });
    if (next) next.addEventListener("click", function () { go(1); stop(); });
    ul.addEventListener("scroll", function () { window.requestAnimationFrame(update); }, { passive: true });
    update();
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var secs = parseFloat(strip.dataset.auto || 0), timer = null, paused = false;
    function tick() { if (paused || document.hidden) return; if (pos() >= max()) ul.scrollTo({ left: 0, behavior: "smooth" }); else go(1); }
    function start() { if (!reduce && secs && !timer) timer = setInterval(tick, secs * 1000); }
    function stop() { clearInterval(timer); timer = null; paused = true; setTimeout(function () { paused = false; start(); }, 12000); }
    strip.addEventListener("mouseenter", function () { paused = true; });
    strip.addEventListener("mouseleave", function () { paused = false; });
    strip.addEventListener("focusin", function () { paused = true; });
    strip.addEventListener("focusout", function () { paused = false; });
    ul.addEventListener("touchstart", stop, { passive: true });
    start();
  });
})();
