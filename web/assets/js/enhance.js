/* Extra interactions: 3D hero scene, card tilt, scroll path, filters, tabs, thumbnails, read-more. Safe to remove. */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia && window.matchMedia('(hover:hover) and (pointer:fine)').matches;
  function $(s, c) { return (c || d).querySelector(s); }
  function $$(s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); }

  if (/[?&]slots/.test(location.search)) root.classList.add('show-slots'); /* add ?slots to any URL to see photo file names */

  /* 3D hero scene: the glass stack follows the pointer (or a finger), then eases back */
  var scene = $('[data-scene]');
  if (scene && !reduce) {
    var stage = $('.stage3d', scene), host = scene.closest('.hero') || scene, raf = 0, tx = 0, ty = 0;
    function apply() { raf = 0; stage.style.setProperty('--sry', (tx * 20).toFixed(2) + 'deg'); stage.style.setProperty('--srx', (-ty * 15).toFixed(2) + 'deg'); }
    function move(e) {
      var r = scene.getBoundingClientRect();
      tx = Math.max(-1, Math.min(1, (e.clientX - (r.left + r.width / 2)) / (r.width * 0.9)));
      ty = Math.max(-1, Math.min(1, (e.clientY - (r.top + r.height / 2)) / (r.height * 0.9)));
      if (!raf) raf = requestAnimationFrame(apply);
    }
    function rest() { tx = 0; ty = 0; if (!raf) raf = requestAnimationFrame(apply); }
    host.addEventListener('pointermove', move);
    host.addEventListener('pointerleave', rest);
    host.addEventListener('pointerup', function (e) { if (e.pointerType !== 'mouse') rest(); });
    host.addEventListener('pointercancel', rest);
  }

  /* 3D tilt + soft glare on cards (mouse only) */
  if (!reduce && fine) {
    $$('.card:not(.no-tilt), .stat, .tile, .medal, .browser').forEach(function (el) {
      el.setAttribute('data-tilt', '');
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        el.style.setProperty('--ry', (x * 8).toFixed(2) + 'deg'); el.style.setProperty('--rx', (-y * 8).toFixed(2) + 'deg');
        el.style.setProperty('--mx', (e.clientX - r.left) + 'px'); el.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
      el.addEventListener('pointerleave', function () { el.style.setProperty('--ry', '0deg'); el.style.setProperty('--rx', '0deg'); });
    });
    $$('.btn-primary').forEach(function (b) {
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.transform = 'translate(' + ((e.clientX - r.left) / r.width - .5) * 8 + 'px,' + ((e.clientY - r.top) / r.height - .5) * 6 + 'px)';
      });
      b.addEventListener('pointerleave', function () { b.style.transform = ''; });
    });
  }

  /* journey path fills while scrolling */
  var paths = $$('[data-path]'), tk = false;
  function pathUpdate() {
    paths.forEach(function (p) {
      var r = p.getBoundingClientRect(), v = (window.innerHeight * 0.6 - r.top) / r.height;
      p.style.setProperty('--p', Math.max(0, Math.min(1, v)).toFixed(3));
    });
    tk = false;
  }
  if (paths.length) {
    window.addEventListener('scroll', function () { if (!tk) { tk = true; requestAnimationFrame(pathUpdate); } }, { passive: true });
    window.addEventListener('resize', pathUpdate); pathUpdate();
  }

  /* course filters */
  $$('[data-filters]').forEach(function (box) {
    var tiles = $$('[data-cat]'), btns = $$('.fbtn', box), out = $('#fcount');
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        var c = b.getAttribute('data-f'), n = 0;
        btns.forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        tiles.forEach(function (t) {
          var show = c === 'all' || t.getAttribute('data-cat') === c;
          t.classList.toggle('hide', !show);
          if (show) { n++; t.classList.add('in'); t.classList.remove('pop'); void t.offsetWidth; t.classList.add('pop'); }
        });
        if (out) out.textContent = n + (n === 1 ? ' course' : ' courses');
      });
    });
  });

  /* travel tabs */
  $$('[data-tabs]').forEach(function (box) {
    var tabs = $$('[role="tab"]', box), panels = $$('[role="tabpanel"]', box);
    function sel(t, focus) {
      tabs.forEach(function (x) { x.setAttribute('aria-selected', x === t ? 'true' : 'false'); x.tabIndex = x === t ? 0 : -1; });
      panels.forEach(function (p) { p.hidden = p.id !== t.getAttribute('aria-controls'); });
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { sel(t); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, n = null;
        if (k === 'ArrowRight' || k === 'ArrowDown') n = tabs[(i + 1) % tabs.length];
        if (k === 'ArrowLeft' || k === 'ArrowUp') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (n) { e.preventDefault(); sel(n, true); }
      });
    });
    sel(tabs.filter(function (t) { return t.getAttribute('aria-selected') === 'true'; })[0] || tabs[0]);
  });

  /* photo thumbnails */
  $$('.thumbs').forEach(function (box) {
    var fig = box.parentNode.querySelector('.ph'), img = fig && fig.querySelector('img:not(.bg)');
    if (!img) return;
    $$('.thumb', box).forEach(function (b) {
      b.addEventListener('click', function () {
        var src = b.getAttribute('data-src');
        img.src = src; img.alt = b.getAttribute('data-alt') || '';
        var bg = fig.querySelector('.bg'); if (bg) bg.src = src;
        img.classList.remove('swap'); void img.offsetWidth; img.classList.add('swap');
        $$('.thumb', box).forEach(function (x) { x.classList.toggle('on', x === b); });
      });
    });
  });

  /* read more */
  var cl = $('.clamp'), tb = $('[data-toggle]');
  if (cl && tb) {
    cl.classList.add('collapsed');
    tb.setAttribute('aria-expanded', 'false');
    tb.addEventListener('click', function () {
      var open = cl.classList.toggle('collapsed') === false;
      tb.setAttribute('aria-expanded', open ? 'true' : 'false');
      tb.firstChild.textContent = open ? 'See less ' : 'See more ';
    });
  }

  /* photo galleries with no photos yet: hide them instead of showing empty boxes */
  function galleries() {
    $$('[data-gallery]').forEach(function (g) {
      var f = $$('.ph.slot', g);
      if (!f.length || !f.every(function (x) { return x.classList.contains('empty'); })) return;
      if (g.getAttribute('data-gallery') === 'hide') { var s = g.closest('section'); (s || g).hidden = true; }
      else f.slice(1).forEach(function (x) { x.hidden = true; });
    });
  }
  window.addEventListener('load', function () { galleries(); setTimeout(galleries, 1200); });
})();
