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

  var GRIPPER = '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false">' +
    '<rect x="20" y="0" width="8" height="10" rx="2" fill="#0a1f44" stroke="#4aa3ff" stroke-width="1.2"/>' +
    '<rect x="11" y="9" width="26" height="7" rx="3" fill="#ea7316"/>' +
    '<path d="M13 16 L9 27 Q8 33 14 37" fill="none" stroke="#0a1f44" stroke-width="5" stroke-linecap="round"/>' +
    '<path d="M35 16 L39 27 Q40 33 34 37" fill="none" stroke="#0a1f44" stroke-width="5" stroke-linecap="round"/>' +
    '<path d="M13 16 L9 27 Q8 33 14 37" fill="none" stroke="#7cc0ff" stroke-width="1.6" stroke-linecap="round"/>' +
    '<path d="M35 16 L39 27 Q40 33 34 37" fill="none" stroke="#7cc0ff" stroke-width="1.6" stroke-linecap="round"/>' +
    '<rect x="17.5" y="20" width="13" height="13" rx="2.5" fill="#1a8cff"/>' +
    '<rect x="21" y="23.5" width="6" height="6" rx="1" fill="#cfe6ff"/>' +
    '<path d="M17.5 23h-3M17.5 26.5h-3M17.5 30h-3M30.5 23h3M30.5 26.5h3M30.5 30h3M21 20v-3M27 20v-3M21 33v3M27 33v3" stroke="#7cc0ff" stroke-width="1.2" stroke-linecap="round"/>' +
    '</svg>';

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
        '<div class="line-head">' + GRIPPER + '</div><div class="line-readout"><b></b><span></span></div>';
      document.body.appendChild(rail);
      track = rail.querySelector('.line-track');
      fill = rail.querySelector('.line-fill');
      head = rail.querySelector('.line-head');
      readout = rail.querySelector('.line-readout');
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

  function update() {
    if (!built) return;
    var max = document.documentElement.scrollHeight - innerHeight;
    var p = max > 0 ? Math.min(1, Math.max(0, scrollY / max)) : 0;
    var h = track.clientHeight;
    fill.style.height = (p * 100).toFixed(2) + '%';
    head.style.transform = 'translate(-50%, ' + (p * h).toFixed(1) + 'px)';
    readout.style.transform = 'translateY(' + (p * h).toFixed(1) + 'px)';
    var cur = 0, mid = scrollY + innerHeight * 0.35;
    stations.forEach(function (s, i) { if (s.top <= mid) cur = i; });
    stations.forEach(function (s, i) {
      s.el.classList.toggle('done', i < cur);
      s.el.classList.toggle('now', i === cur);
      if (i === cur) s.el.setAttribute('aria-current', 'step'); else s.el.removeAttribute('aria-current');
    });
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
