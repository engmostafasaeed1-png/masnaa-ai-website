// Masnaa AI website: theme switch, mobile menu, header shadow, reveal on scroll. No tracking, no network calls.
// Works with one page per language (the website) and with both languages in one page (the test build).
(function () {
  var root = document.documentElement;
  root.classList.add('js');

  // Theme: remembered in this browser only (localStorage), default follows the system.
  document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var next = root.dataset.theme === 'dark' ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem('masnaa-theme', next); } catch (_) {}
    });
  });

  // Mobile menu (one per header)
  document.querySelectorAll('.menu-btn').forEach(function (menuBtn) {
    var nav = document.getElementById(menuBtn.getAttribute('aria-controls'));
    if (!nav) return;
    function closeMenu() { nav.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); }
    menuBtn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (ev) { if (ev.target.closest('a')) closeMenu(); });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape') closeMenu(); });
  });

  // Header border once the page scrolls
  var headers = document.querySelectorAll('.site-header');
  function onScroll() { headers.forEach(function (h) { h.classList.toggle('scrolled', window.scrollY > 8); }); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  function visible(el) { return el.offsetParent !== null || el.getClientRects().length > 0; }

  // Product tour: tabs with real screenshots, auto-advancing while in view
  document.querySelectorAll('[data-tour]').forEach(function (box) {
    var tabs = [].slice.call(box.querySelectorAll('[role="tab"]'));
    var toggle = box.querySelector('.tour-toggle');
    var ms = 6500, timer = null, auto = !reduce, inView = false;
    box.style.setProperty('--tour-ms', ms + 'ms');
    function select(i, focus) {
      tabs.forEach(function (t, j) {
        var on = i === j;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
        if (on && focus) t.focus();
        if (on) { var prog = t.querySelector('.tour-prog'); if (prog) { prog.style.animation = 'none'; void prog.offsetWidth; prog.style.animation = ''; } }
      });
      schedule();
    }
    function current() { for (var i = 0; i < tabs.length; i++) if (tabs[i].getAttribute('aria-selected') === 'true') return i; return 0; }
    function schedule() {
      clearTimeout(timer);
      box.classList.toggle('auto', auto && inView);
      if (auto && inView) timer = setTimeout(function () { select((current() + 1) % tabs.length); }, ms);
    }
    function setAuto(on) {
      auto = on;
      if (toggle) { toggle.textContent = on ? box.dataset.pause : box.dataset.play; toggle.setAttribute('aria-pressed', on ? 'false' : 'true'); }
      schedule();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { setAuto(false); select(i); });
      t.addEventListener('keydown', function (ev) {
        var rtl = getComputedStyle(box).direction === 'rtl';
        var next = { ArrowRight: rtl ? -1 : 1, ArrowLeft: rtl ? 1 : -1, Home: -99, End: 99 }[ev.key];
        if (next === undefined) return;
        ev.preventDefault(); setAuto(false);
        var j = next === -99 ? 0 : next === 99 ? tabs.length - 1 : (i + next + tabs.length) % tabs.length;
        select(j, true);
      });
    });
    if (toggle) { toggle.addEventListener('click', function () { setAuto(!auto); }); if (reduce) setAuto(false); }
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) { inView = en[0].isIntersecting; schedule(); }, { threshold: 0.35 }).observe(box);
    }
  });

  // Hero chat: shows the full example at rest, then replays it (question typed, check, answer, approval)
  document.querySelectorAll('[data-mock]').forEach(function (mock) {
    if (reduce) return;
    var q = mock.querySelector('[data-step="q"]'), typing = mock.querySelector('[data-step="typing"]');
    var a = mock.querySelector('[data-step="a"]'), prop = mock.querySelector('[data-step="prop"]');
    var rows = [].slice.call(mock.querySelectorAll('.risk li')), note = mock.querySelector('[data-note]');
    var text = q.getAttribute('data-text'), t = [];
    function later(fn, d) { t.push(setTimeout(fn, d)); }
    function run() {
      if (!visible(mock)) { later(run, 1500); return; }
      a.classList.add('off'); prop.classList.add('off'); prop.classList.remove('done');
      rows.forEach(function (r) { r.classList.add('off'); });
      note.textContent = note.getAttribute('data-note');
      q.textContent = ''; q.classList.add('caret');
      var k = 0;
      (function type() {
        if (k <= text.length) { q.textContent = text.slice(0, k++); later(type, 28); return; }
        q.classList.remove('caret'); typing.hidden = false;
        later(function () {
          typing.hidden = true; a.classList.remove('off');
          rows.forEach(function (r, i) { later(function () { r.classList.remove('off'); }, 350 + i * 320); });
          later(function () { prop.classList.remove('off'); }, 350 + rows.length * 320 + 400);
          later(function () { prop.classList.add('done'); note.textContent = note.getAttribute('data-done'); }, 350 + rows.length * 320 + 2000);
          later(run, 350 + rows.length * 320 + 7000);
        }, 1300);
      })();
    }
    later(run, 2800);
  });

  // Parallax on the hero picture and large photos, plus the reading-progress bar
  var bar = document.createElement('div'); bar.className = 'scroll-progress'; bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  var par = [].slice.call(document.querySelectorAll('.hero-img, .parallax img'));
  var ticking = false;
  function frame() {
    ticking = false;
    var h = document.documentElement.scrollHeight - innerHeight;
    bar.style.setProperty('--p', h > 0 ? Math.min(1, scrollY / h) : 0);
    if (reduce) return;
    document.querySelectorAll('.reveal:not(.in)').forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < innerHeight * 0.96 && r.bottom > 0) el.classList.add('in');
    });
    par.forEach(function (img) {
      if (!visible(img)) return;
      var r = img.parentElement.getBoundingClientRect();
      if (r.bottom < 0 || r.top > innerHeight) return;
      if (img.classList.contains('hero-img')) { img.style.transform = 'translateY(' + (scrollY * 0.22).toFixed(1) + 'px)'; return; }
      var off = ((r.top + r.height / 2) - innerHeight / 2) / innerHeight;
      img.style.transform = 'translateY(' + (off * -36).toFixed(1) + 'px) scale(1.1)';
    });
  }
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
  window.addEventListener('resize', frame);
  window.addEventListener('hashchange', function () { setTimeout(frame, 50); });
  frame();

  // Reveal sections as they enter the view (content stays readable at rest)
  if (reduce || !('IntersectionObserver' in window)) return;
  var targets = document.querySelectorAll('.sec-head, .card, .steps li, .questions li, .roles li, .sec-list li, .psteps li, .faq details, .table-wrap, .deploy, .photo, .flow-visual, .tour-box, .pred-chart');
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
  targets.forEach(function (el) { el.classList.add('reveal'); io.observe(el); });
  frame();
})();
