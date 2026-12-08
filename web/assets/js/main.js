/* MD Sayed Islam — portfolio behaviour. Progressive enhancement: the site works without this file. */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }

  /* Open pages straight from disk (file://): folder links need index.html */
  if (location.protocol === 'file:') {
    $$('a[href]').forEach(function (a) {
      var h = a.getAttribute('href');
      if (/^(https?:|mailto:|tel:|#)/.test(h)) return;
      if (/\/$/.test(h) || h === '.' || h === './' || h === '..') a.setAttribute('href', h.replace(/\/?$/, '/') + 'index.html');
    });
  }

  /* Theme */
  var tbtn = $('#themeBtn');
  if (tbtn) tbtn.addEventListener('click', function () {
    var cur = root.getAttribute('data-theme') ||
      (window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light');
    var next = cur === 'dark' ? 'light' : 'dark';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('theme', next); } catch (e) {}
    var m = $('meta[name="theme-color"]'); if (m) m.setAttribute('content', next === 'dark' ? '#060a1b' : '#1740d6');
  });

  /* Mobile menu */
  var mbtn = $('#menuBtn'), nav = $('#nav');
  function closeMenu() { if (!nav) return; nav.classList.remove('open'); if (mbtn) mbtn.setAttribute('aria-expanded', 'false'); d.body.style.overflow = ''; }
  if (mbtn && nav) {
    mbtn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      mbtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      d.body.style.overflow = open ? 'hidden' : '';
    });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });
    $$('a', nav).forEach(function (a) { a.addEventListener('click', closeMenu); });
    window.addEventListener('resize', function () { if (window.innerWidth > 1139) closeMenu(); });
  }

  /* Scroll progress + back to top */
  var prog = $('.progress'), top = $('#toTop'), ticking = false;
  function onScroll() {
    var h = root.scrollHeight - window.innerHeight, y = window.scrollY || root.scrollTop;
    if (prog) prog.style.transform = 'scaleX(' + (h > 0 ? Math.min(1, y / h) : 0) + ')';
    if (top) top.classList.toggle('show', y > 600);
    ticking = false;
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();
  if (top) top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' }); });

  /* Reveal on scroll */
  var rev = $$('.reveal');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    rev.forEach(function (el) { io.observe(el); });
  } else { rev.forEach(function (el) { el.classList.add('in'); }); }

  /* Counters */
  function count(el) {
    var to = parseFloat(el.getAttribute('data-count')) || 0, suffix = el.getAttribute('data-suffix') || '', dec = parseInt(el.getAttribute('data-dec') || '0', 10);
    if (reduce) { el.textContent = to + suffix; return; }
    var t0 = null, dur = 1400;
    function step(t) {
      if (!t0) t0 = t;
      var p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = (to * e).toFixed(dec) + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var counters = $$('[data-count]');
  if ('IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { count(e.target); co.unobserve(e.target); } });
    }, { threshold: 0.4 });
    counters.forEach(function (c) { co.observe(c); });
  } else { counters.forEach(count); }

  /* Typed headline */
  var typed = $('[data-typed]');
  if (typed) {
    var words = typed.getAttribute('data-typed').split('|'), wi = 0, ci = 0, del = false;
    if (reduce) { typed.textContent = words[0]; }
    else (function tick() {
      var w = words[wi];
      typed.textContent = w.slice(0, ci);
      if (!del && ci === w.length) { del = true; return setTimeout(tick, 1600); }
      if (del && ci === 0) { del = false; wi = (wi + 1) % words.length; return setTimeout(tick, 350); }
      ci += del ? -1 : 1;
      setTimeout(tick, del ? 28 : 65);
    })();
  }

  /* Carousel */
  $$('.carousel').forEach(function (c) {
    var tr = $('.track', c), bar = $('.car-bar i', c);
    function upd() {
      if (!bar) return;
      var max = tr.scrollWidth - tr.clientWidth, w = tr.clientWidth / tr.scrollWidth * 100;
      bar.style.width = w + '%';
      bar.style.marginLeft = (max > 0 ? tr.scrollLeft / max * (100 - w) : 0) + '%';
    }
    $$('[data-dir]', c).forEach(function (b) {
      b.addEventListener('click', function () {
        tr.scrollBy({ left: parseInt(b.getAttribute('data-dir'), 10) * tr.clientWidth * 0.85, behavior: reduce ? 'auto' : 'smooth' });
      });
    });
    tr.addEventListener('scroll', function () { requestAnimationFrame(upd); }, { passive: true });
    window.addEventListener('resize', upd); upd();
  });

  /* Card tilt (mouse only) */
  if (!reduce && window.matchMedia('(hover:hover) and (pointer:fine)').matches) {
    $$('.tilt').forEach(function (el) {
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        el.style.setProperty('--ry', (x * 7) + 'deg'); el.style.setProperty('--rx', (-y * 7) + 'deg');
      });
      el.addEventListener('pointerleave', function () { el.style.setProperty('--ry', '0deg'); el.style.setProperty('--rx', '0deg'); });
    });
  }

  /* Contact form (uses the email set in assets/js/config.js) */
  var form = $('#contactForm');
  if (form) {
    var cfg = window.SITE_CONFIG || {}, note = $('#noEmail');
    if (!cfg.email) { if (note) note.hidden = false; form.querySelector('button[type=submit]').disabled = true; }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!cfg.email) return;
      var f = new FormData(form);
      var body = (f.get('message') || '') + '\n\n— ' + (f.get('name') || '') + ' (' + (f.get('email') || '') + ')';
      location.href = 'mailto:' + cfg.email + '?subject=' + encodeURIComponent(f.get('subject') || 'Message from your website') + '&body=' + encodeURIComponent(body);
    });
  }

  var y = $('#year'); if (y) y.textContent = new Date().getFullYear();
})();
