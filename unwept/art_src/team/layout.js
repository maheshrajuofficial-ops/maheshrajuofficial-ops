/* UNWEPT lettering layout: runs in every chapter page. Script positions come from the build; this pass
   moves any caption/bubble/sfx that overlaps earlier lettering, a marked face (.fa), the eyes (.fe) or
   the panel edge, at the reader's actual screen width and fonts. Also exposes window.unweptQA(). */
(function () {
  function rel(r, F) { return { x: r.left - F.left, y: r.top - F.top, w: r.width, h: r.height }; }
  function ov(a, b) {
    var x = Math.min(a.x + a.w, b.x + b.w) - Math.max(a.x, b.x), y = Math.min(a.y + a.h, b.y + b.h) - Math.max(a.y, b.y);
    return x > 0 && y > 0 ? x * y : 0;
  }
  function clipBox(b, W, H) {
    var x = Math.max(0, b.x), y = Math.max(0, b.y), w = Math.min(W, b.x + b.w) - x, h = Math.min(H, b.y + b.h) - y;
    return w > 1 && h > 1 ? { x: x, y: y, w: w, h: h } : null;
  }
  function marks(fig, F, W, H) {
    var A = W * H, out = [];
    fig.querySelectorAll('svg .fa').forEach(function (n) {
      var b = clipBox(rel(n.getBoundingClientRect(), F), W, H);
      if (b) out.push({ b: b, k: b.w * b.h > A * .3 ? .12 : 1.2, t: 'face' });
    });
    fig.querySelectorAll('svg .fe').forEach(function (n) {
      var b = clipBox(rel(n.getBoundingClientRect(), F), W, H);
      if (b) out.push({ b: b, k: 3, t: 'eyes' });
    });
    return out;
  }
  function cost(c, W, H, placed, av, dx, dy) {
    var out = c.w * c.h - ov(c, { x: 0, y: 0, w: W, h: H }), k = 0;
    k += out * 6;
    for (var i = 0; i < placed.length; i++) {
      var p = placed[i];
      k += ov(c, { x: p.x - 5, y: p.y - 5, w: p.w + 10, h: p.h + 10 }) * 8;
    }
    for (var j = 0; j < av.length; j++) k += ov(c, av[j].b) * av[j].k * 3;
    return k + (Math.abs(dx) + Math.abs(dy)) * (c.w + c.h) * .02;
  }
  function lay(fig) {
    var F = fig.getBoundingClientRect(), W = F.width, H = F.height;
    if (!W || !H) return;
    var els = [].slice.call(fig.querySelectorAll(':scope > .lt'));
    if (!els.length) return;
    els.forEach(function (e) {
      if (e.dataset.ox == null) { e.dataset.ox = e.style.left; e.dataset.oy = e.style.top; }
      else { e.style.left = e.dataset.ox; e.style.top = e.dataset.oy; }
    });
    var av = marks(fig, F, W, H), placed = [], st = [0];
    for (var i = 1; i <= 16; i++) st.push(i * .035, -i * .035);
    els.forEach(function (e) {
      var r = rel(e.getBoundingClientRect(), F), best = null;
      for (var a = 0; a < st.length; a++) for (var b = 0; b < st.length; b++) {
        var dx = st[a] * W, dy = st[b] * H, c = { x: r.x + dx, y: r.y + dy, w: r.w, h: r.h };
        var k = cost(c, W, H, placed, av, dx, dy);
        if (!best || k < best.k) best = { k: k, dx: dx, dy: dy, c: c };
        if (a === 0 && b === 0 && k === 0) { a = st.length; break; }
      }
      if (best.dx || best.dy) {
        e.style.left = (parseFloat(e.dataset.ox) + best.dx / W * 100).toFixed(2) + '%';
        e.style.top = (parseFloat(e.dataset.oy) + best.dy / H * 100).toFixed(2) + '%';
      }
      placed.push(best.c);
    });
    fig.dataset.lw = Math.round(W);
  }
  function qa(fig) {
    var F = fig.getBoundingClientRect(), W = F.width, H = F.height, A = W * H, issues = [];
    var els = [].slice.call(fig.querySelectorAll(':scope > .lt')).map(function (e) { return rel(e.getBoundingClientRect(), F); });
    var av = marks(fig, F, W, H);
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      for (var j = 0; j < i; j++) if (ov(e, els[j]) > Math.min(e.w * e.h, els[j].w * els[j].h) * .04) issues.push('text overlaps text');
      av.forEach(function (m) {
        var o = ov(e, m.b);
        if (m.t === 'eyes' && o > m.b.w * m.b.h * .08) issues.push('text on eyes');
        if (m.t === 'face' && m.k > 1 && o > m.b.w * m.b.h * .2) issues.push('text on face');
      });
      if (e.x < -2 || e.y < -2 || e.x + e.w > W + 2 || e.y + e.h > H + 2) issues.push('text outside panel');
    }
    return issues.filter(function (v, k, a) { return a.indexOf(v) === k; });
  }
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (en) {
      if (en.isIntersecting && en.target.dataset.lw != Math.round(en.target.getBoundingClientRect().width)) lay(en.target);
    });
  }, { rootMargin: '1500px 0px' }) : null;
  function all() { document.querySelectorAll('figure.pn').forEach(function (f) { if (io) { io.unobserve(f); io.observe(f); } else lay(f); }); }
  window.unweptLayoutAll = function () { document.querySelectorAll('figure.pn').forEach(lay); };
  window.unweptQA = function () {
    var r = [];
    document.querySelectorAll('figure.pn').forEach(function (f) { var q = qa(f); if (q.length) r.push({ id: f.id, issues: q }); });
    return r;
  };
  var t;
  addEventListener('resize', function () { clearTimeout(t); t = setTimeout(all, 200); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { document.querySelectorAll('figure.pn').forEach(function (f) { delete f.dataset.lw; }); all(); });
  all();
})();
