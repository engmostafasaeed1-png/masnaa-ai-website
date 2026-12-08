// Masnaa AI "production line" scroll indicator (desktop only).
// Each page section is a station on a vertical line; the robot gripper from the logo travels down as you scroll,
// the finished part of the line runs like a conveyor, and the readout shows the station and how far along you are.
// Click a station to go there. Without JS (or on narrow screens) the normal, brand-coloured scrollbar is used.
(function () {
  if (document.body && document.body.hasAttribute('data-no-rail')) return;  // e.g. the legal pages
  var root = document.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var wide = window.matchMedia('(min-width: 1320px)');
  var rail, track, fill, head, readout, stations = [], built = false;

  // A gear (pinion) that rolls down a toothed rack: 12 teeth, navy body, blue hub with the chip from the logo.
  function gearPath(cx, cy, rOut, rIn, teeth) {
    var d = '', step = Math.PI * 2 / teeth;
    for (var i = 0; i < teeth; i++) {
      var a = i * step, pts = [[a - step * 0.25, rIn], [a - step * 0.14, rOut], [a + step * 0.14, rOut], [a + step * 0.25, rIn]];
      pts.forEach(function (pt, k) {
        var x = (cx + pt[1] * Math.cos(pt[0])).toFixed(2), y = (cy + pt[1] * Math.sin(pt[0])).toFixed(2);
        d += (i === 0 && k === 0 ? 'M' : 'L') + x + ' ' + y + ' ';
      });
    }
    return d + 'Z';
  }
  var GEAR = '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false"><g class="gear-spin">' +
    '<path d="' + gearPath(24, 24, 23, 18.5, 12) + '" fill="#0a1f44" stroke="#4aa3ff" stroke-width="1.3" stroke-linejoin="round"/>' +
    '<circle cx="24" cy="24" r="14.5" fill="none" stroke="#ea7316" stroke-width="2"/>' +
    '<circle cx="24" cy="24" r="11.5" fill="#1a8cff"/>' +
    '<circle cx="24" cy="9.5" r="1.6" fill="#7cc0ff"/><circle cx="24" cy="38.5" r="1.6" fill="#7cc0ff"/>' +
    '<circle cx="9.5" cy="24" r="1.6" fill="#7cc0ff"/><circle cx="38.5" cy="24" r="1.6" fill="#7cc0ff"/>' +
    '<rect x="19.5" y="19.5" width="9" height="9" rx="1.6" fill="#cfe6ff"/>' +
    '<path d="M19.5 21.5h-2.5M19.5 24h-2.5M19.5 26.5h-2.5M28.5 21.5h2.5M28.5 24h2.5M28.5 26.5h2.5M21.5 19.5v-2.5M24 19.5v-2.5M26.5 19.5v-2.5M21.5 28.5v2.5M24 28.5v2.5M26.5 28.5v2.5" stroke="#cfe6ff" stroke-width="1.1" stroke-linecap="round"/>' +
    '</g></svg>';
  var GEAR_R = 20;  // rolling radius in px at the drawn size (46px): turning angle = distance / radius

  function visible(el) { return el.getClientRects().length > 0 && getComputedStyle(el).visibility !== 'hidden'; }

  function sections() {
    return [].slice.call(document.querySelectorAll('main > section')).filter(function (s) {
      return visible(s) && !s.classList.contains('ticker');
    });
  }

  function labelOf(sec) {
    var k = sec.querySelector('.kicker');
    if (k) return k.textContent.trim();
    var h = sec.querySelector('h1');
    return h ? h.textContent.trim().replace(/[.。]$/, '') : '';
  }

  function build() {
    if (!rail) {
      rail = document.createElement('nav');
      rail.className = 'line-rail';
      rail.innerHTML = '<div class="line-track"><div class="line-fill"></div></div>' +
        '<div class="line-head">' + GEAR + '</div><div class="line-readout"><b></b><span></span></div>';
      document.body.appendChild(rail);
      track = rail.querySelector('.line-track');
      fill = rail.querySelector('.line-fill');
      head = rail.querySelector('.line-head');
      readout = rail.querySelector('.line-readout');
      enableDrag();
    }
    var ar = (root.getAttribute('lang') || '').slice(0, 2) === 'ar';
    rail.setAttribute('aria-label', ar ? 'محطات الصفحة' : 'Page stations');
    [].slice.call(rail.querySelectorAll('.line-station')).forEach(function (n) { n.remove(); });
    var secs = sections();
    var total = document.documentElement.scrollHeight;
    stations = secs.map(function (sec, i) {
      var top = sec.getBoundingClientRect().top + scrollY;
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'line-station';
      b.style.top = (top / total * 100).toFixed(2) + '%';
      var name = labelOf(sec);
      b.setAttribute('aria-label', (ar ? 'محطة ' : 'Station ') + (i + 1) + ': ' + name);
      var dot = document.createElement('i'); dot.setAttribute('aria-hidden', 'true');
      var tip = document.createElement('span'); tip.className = 'line-tip'; tip.textContent = name;
      b.appendChild(dot); b.appendChild(tip);
      b.addEventListener('click', function () { sec.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' }); });
      track.appendChild(b);
      return { sec: sec, el: b, name: name, top: top };
    });
    rail.dataset.word = ar ? 'محطة' : 'Station';
    built = true;
    update();
  }

  // The gear is a scrollbar thumb: drag it, click the rail to jump, or use the keyboard when it has focus.
  function maxScroll() { return Math.max(0, document.documentElement.scrollHeight - innerHeight); }
  function scrollToFraction(f, smooth) {
    f = Math.min(1, Math.max(0, f));
    window.scrollTo({ top: f * maxScroll(), behavior: smooth && !reduce ? 'smooth' : 'instant' });
  }
  function fractionAt(clientY) {
    var r = track.getBoundingClientRect();
    return r.height > 0 ? (clientY - r.top) / r.height : 0;
  }
  function enableDrag() {
    head.setAttribute('role', 'scrollbar');
    head.setAttribute('aria-orientation', 'vertical');
    head.setAttribute('aria-valuemin', '0');
    head.setAttribute('aria-valuemax', '100');
    head.tabIndex = 0;
    var dragging = false, grabOffset = 0;
    head.addEventListener('pointerdown', function (ev) {
      if (ev.button !== 0) return;
      ev.preventDefault();
      dragging = true;
      var hr = head.getBoundingClientRect();
      grabOffset = ev.clientY - (hr.top + hr.height / 2);   // keep the point you grabbed under the cursor
      head.setPointerCapture(ev.pointerId);
      rail.classList.add('dragging');
      root.classList.add('rail-dragging');
    });
    head.addEventListener('pointermove', function (ev) {
      if (!dragging) return;
      scrollToFraction(fractionAt(ev.clientY - grabOffset), false);
    });
    function stop(ev) {
      if (!dragging) return;
      dragging = false;
      try { head.releasePointerCapture(ev.pointerId); } catch (_) {}
      rail.classList.remove('dragging');
      root.classList.remove('rail-dragging');
    }
    head.addEventListener('pointerup', stop);
    head.addEventListener('pointercancel', stop);
    // click on the rail (not on a station) jumps there
    track.addEventListener('click', function (ev) {
      if (ev.target.closest('.line-station')) return;
      scrollToFraction(fractionAt(ev.clientY), true);
    });
    head.addEventListener('keydown', function (ev) {
      var page = innerHeight * 0.9, line = 80, y = scrollY, m = maxScroll();
      var to = { ArrowDown: y + line, ArrowUp: y - line, PageDown: y + page, PageUp: y - page, Home: 0, End: m }[ev.key];
      if (to === undefined) return;
      ev.preventDefault();
      window.scrollTo({ top: Math.min(m, Math.max(0, to)), behavior: 'instant' });
    });
  }

  function update() {
    if (!built) return;
    var max = document.documentElement.scrollHeight - innerHeight;
    var p = max > 0 ? Math.min(1, Math.max(0, scrollY / max)) : 0;
    var h = track.clientHeight;
    fill.style.height = (p * 100).toFixed(2) + '%';
    head.style.transform = 'translate(-50%, ' + (p * h).toFixed(1) + 'px)';
    var spin = head.querySelector('.gear-spin');
    if (spin) spin.style.transform = 'rotate(' + ((p * h) / GEAR_R * 180 / Math.PI).toFixed(1) + 'deg)';
    readout.style.transform = 'translateY(' + (p * h).toFixed(1) + 'px)';
    var cur = 0, mid = scrollY + innerHeight * 0.35;
    stations.forEach(function (s, i) { if (s.top <= mid) cur = i; });
    stations.forEach(function (s, i) {
      s.el.classList.toggle('done', i < cur);
      s.el.classList.toggle('now', i === cur);
      if (i === cur) s.el.setAttribute('aria-current', 'step'); else s.el.removeAttribute('aria-current');
    });
    head.setAttribute('aria-valuenow', String(Math.round(p * 100)));
    if (stations[cur]) head.setAttribute('aria-valuetext', Math.round(p * 100) + '% · ' + stations[cur].name);
    if (stations[cur]) {
      readout.querySelector('b').textContent = Math.round(p * 100) + '%';
      readout.querySelector('span').textContent = rail.dataset.word + ' ' + (cur + 1) + '/' + stations.length + ' · ' + stations[cur].name;
    }
    rail.classList.toggle('moving', true);
    clearTimeout(rail._t);
    rail._t = setTimeout(function () { rail.classList.remove('moving'); }, 700);
  }

  function setup() {
    if (wide.matches && !document.body.hasAttribute('data-no-rail')) {
      root.classList.add('has-rail');
      build();
    } else {
      root.classList.remove('has-rail');
    }
  }

  var ticking = false;
  window.addEventListener('scroll', function () {
    if (!wide.matches || ticking) return;
    ticking = true;
    requestAnimationFrame(function () { ticking = false; update(); });
  }, { passive: true });
  var rt;
  function rebuildSoon() { clearTimeout(rt); rt = setTimeout(function () { if (wide.matches) build(); }, 250); }
  window.addEventListener('resize', function () { setup(); rebuildSoon(); });
  window.addEventListener('hashchange', rebuildSoon);   // the test page switches language by #ar / #en
  window.addEventListener('load', rebuildSoon);         // pictures change the page height
  if (wide.addEventListener) wide.addEventListener('change', setup);
  setup();
})();
