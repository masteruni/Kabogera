// Shared motion toolkit for Kabogera 9:16 reels. Page contract: #c, renderAt(t), TOTAL, ready, EVENTS, ?t=, ?scale=
const W = 1080, H = 1920, Q = new URLSearchParams(location.search), SCALE = parseFloat(Q.get('scale') || '1');
const C = { plum: '#281139', plumDeep: '#150a20', violet: '#482466', mauve: '#76508e', lilac: '#efe7f6', cream: '#faf8f5', ink: '#302637', gold: '#c9a45c', goldHi: '#f3d58f' };
const cv = document.getElementById('c'); cv.width = W * SCALE; cv.height = H * SCALE; const ctx = cv.getContext('2d');
const clamp01 = v => Math.max(0, Math.min(1, v)), lerp = (a, b, k) => a + (b - a) * k, prog = (t, a, b) => clamp01((t - a) / (b - a));
const outCubic = k => 1 - Math.pow(1 - clamp01(k), 3), outQuint = k => 1 - Math.pow(1 - clamp01(k), 5);
const inOutCubic = k => { k = clamp01(k); return k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; };
const inOutSine = k => -(Math.cos(Math.PI * clamp01(k)) - 1) / 2, TAU = Math.PI * 2;
const IM = {}, A = '../../brand/assets/';
const loadImg = (k, src) => new Promise(r => { const i = new Image(); i.onload = () => { IM[k] = i; r(); }; i.onerror = () => r(); i.src = src; });
function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, Math.max(0, Math.min(r, w / 2, h / 2))); }
function shadow(c, col, blur, dy) { c.shadowColor = col; c.shadowBlur = blur * SCALE; c.shadowOffsetX = 0; c.shadowOffsetY = dy * SCALE; }
function noShadow(c) { c.shadowColor = 'transparent'; c.shadowBlur = 0; c.shadowOffsetY = 0; }
function fadeUp(t, t0, d = 0.6) { return outCubic(prog(t, t0, t0 + d)); }
function mix(a, b, k) { const p = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)); const x = p(a), y = p(b); return '#' + x.map((v, i) => Math.round(lerp(v, y[i], k)).toString(16).padStart(2, '0')).join(''); }
// word-by-word: blur -> sharp with a small rise; optional exit the same way
function words(c, lines, t, t0, o = {}) {
  const { x = W / 2, y = 300, size = 78, lh = 1.14, weight = 600, family = 'Serif', fill = C.violet, stagger = 0.075, dur = 0.55, track = -0.02, exit = null, grad = null, align = 'center' } = o;
  c.save(); c.font = `${weight} ${size}px ${family}`; c.letterSpacing = (size * track) + 'px'; let n = 0; const sp = c.measureText(' ').width;
  lines.forEach((ln, li) => { const ws = ln.split(' '), wd = ws.map(w => c.measureText(w).width), tot = wd.reduce((a, b) => a + b, 0) + sp * (ws.length - 1);
    let xx = align === 'center' ? x - tot / 2 : x; const yy = y + li * size * lh;
    ws.forEach((w, i) => { let e = outCubic(prog(t, t0 + n * stagger, t0 + n * stagger + dur)); if (exit != null) e *= 1 - inOutSine(prog(t, exit + n * 0.03, exit + n * 0.03 + 0.4));
      if (e > 0.002) { c.save(); c.globalAlpha *= e; c.filter = e < 0.999 ? `blur(${((1 - e) * 14 * SCALE).toFixed(2)}px)` : 'none';
        if (grad) { const g = c.createLinearGradient(0, yy - size * 0.75, 0, yy + size * 0.1); grad.forEach(([s, col]) => g.addColorStop(s, col)); c.fillStyle = g; } else c.fillStyle = fill;
        c.fillText(w, xx, yy + (1 - e) * size * 0.32); c.restore(); }
      xx += wd[i] + sp; n++; }); });
  c.restore();
}
const GOLD_GRAD = [[0, '#fff3d6'], [0.55, '#f3d58f'], [1, '#b8904a']], inkGrad = col => [[0, col], [0.55, col], [1, mix(col, '#9a8aa8', 0.55)]];
function tracked(c, str, x, y, size, col, alpha = 1, track = 0.28, weight = 500) {
  if (alpha <= 0) return; c.save(); c.globalAlpha *= alpha; c.font = `${weight} ${size}px Sans`; c.letterSpacing = (size * track) + 'px'; c.textAlign = 'center'; c.fillStyle = col; c.fillText(str, x + size * track / 2, y); c.restore(); }
function cover(c, img, x, y, w, h, fx = 0.5, fy = 0.5, zoom = 1) { if (!img) return; const s = Math.max(w / img.width, h / img.height) * zoom, iw = img.width * s, ih = img.height * s; c.drawImage(img, x + (w - iw) * fx, y + (h - ih) * fy, iw, ih); }
function drawLogo(c, cx, cy, size, alpha = 1, blur = 0) { if (!IM.logo || alpha <= 0) return; const s = size / 512; c.save(); c.globalAlpha = alpha; if (blur > 0.05) c.filter = `blur(${(blur * SCALE).toFixed(2)}px)`; c.drawImage(IM.logo, cx - 256 * s, cy - 266 * s, 512 * s, 512 * s); c.restore(); }
const LOGO_RING = { dy: -44, r: 156 };
function dust(c, lt, rgba, amt) { for (let i = 0; i < 50; i++) { const r1 = Math.abs(Math.sin(i * 91.7) * 43758.5 % 1), r2 = Math.abs(Math.sin(i * 12.9) * 15731.7 % 1), r3 = Math.abs(Math.sin(i * 47.3) * 9631.1 % 1);
  const x = ((r1 * W * 1.2 + lt * (8 + r3 * 14)) % (W * 1.2)) - W * 0.1, y = ((r2 * H * 1.1 - lt * (18 + r3 * 22)) % (H * 1.1) + H * 1.1) % (H * 1.1) - H * 0.05, tw = 0.5 + 0.5 * Math.sin(lt * 1.3 + i);
  c.fillStyle = rgba + (amt * tw).toFixed(3) + ')'; c.beginPath(); c.arc(x, y, 1.2 + r3 * 2.6, 0, TAU); c.fill(); } }
function plumField(c, lt, cx = W / 2, cy = H * 0.45) { const g = c.createRadialGradient(cx, cy, 0, cx, cy, 1300); g.addColorStop(0, '#4b2270'); g.addColorStop(0.5, C.plum); g.addColorStop(1, C.plumDeep); c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600); dust(c, lt, 'rgba(243,213,143,', 0.32); }
function creamField(c, lt) { c.fillStyle = C.cream; c.fillRect(-300, -300, W + 600, H + 600); const g = c.createRadialGradient(W / 2, H * 0.4, 0, W / 2, H * 0.4, 1100); g.addColorStop(0, '#ffffff'); g.addColorStop(1, 'rgba(239,231,246,0.9)'); c.fillStyle = g; c.fillRect(-300, -300, W + 600, H + 600); dust(c, lt, 'rgba(201,164,92,', 0.2); }
function star(c, x, y, r, col, inner = 0.28, pts = 4) { c.fillStyle = col; c.beginPath(); for (let i = 0; i < pts * 2; i++) { const a = i * Math.PI / pts - Math.PI / 2, q = i % 2 ? r * inner : r; c.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } c.closePath(); c.fill(); }
function burst(c, x, y, k, R, cols, n = 18, seed = 1) { // firework: rays fly out and fade, sparks at the tips
  if (k <= 0 || k >= 1) return; const e = outCubic(k), fade = 1 - inOutSine(prog(k, 0.45, 1));
  for (let i = 0; i < n; i++) { const a = i / n * TAU + seed, rr_ = R * (0.75 + 0.25 * Math.abs(Math.sin(i * 7.1 + seed))), r0 = rr_ * Math.max(0, e - 0.35), r1 = rr_ * e;
    c.save(); c.globalAlpha = fade; c.strokeStyle = cols[i % cols.length]; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0 + k * k * 40); c.lineTo(x + Math.cos(a) * r1, y + Math.sin(a) * r1 + k * k * 60); c.stroke();
    c.fillStyle = cols[(i + 1) % cols.length]; c.beginPath(); c.arc(x + Math.cos(a) * r1, y + Math.sin(a) * r1 + k * k * 60, 5, 0, TAU); c.fill(); c.restore(); } }
// end card shared by every reel
function endCard(c, t, t0, lines, foot) {
  const kl = outCubic(prog(t, t0, t0 + 0.9));
  if (kl > 0) { const fl = Math.max(0, 1 - Math.abs(t - (t0 + 0.7)) / 0.45) * 0.5, g = c.createRadialGradient(W / 2, 760, 0, W / 2, 760, 520); g.addColorStop(0, `rgba(243,213,143,${fl})`); g.addColorStop(1, 'rgba(243,213,143,0)'); c.fillStyle = g; c.fillRect(0, 200, W, 1200); }
  drawLogo(c, W / 2, 760, 540, kl, (1 - kl) * 14);
  words(c, lines, t, t0 + 0.55, { y: 1150, size: 60, weight: 500, grad: GOLD_GRAD, stagger: 0.08 });
  foot.forEach((f, i) => tracked(c, f, W / 2, 1330 + i * 52, i ? 22 : 26, i ? 'rgba(201,189,212,0.85)' : C.goldHi, fadeUp(t, t0 + 1.1 + i * 0.2), 0.2, i ? 400 : 500));
}
function boot(render, END, assets, events) {
  window.EVENTS = events; window.TOTAL = END;
  window.renderAt = t => { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, cv.width, cv.height); ctx.setTransform(SCALE, 0, 0, SCALE, 0, 0); render(ctx, t); };
  window.ready = Promise.all([loadImg('logo', A + 'kabogera-logo-cutout-512.png'), ...Object.entries(assets).map(([k, s]) => loadImg(k, s)),
    document.fonts.load('600 80px Serif'), document.fonts.load('500 40px Sans'), document.fonts.load('400 40px Sans')])
    .then(() => { if (Q.has('t')) renderAt(parseFloat(Q.get('t'))); else (function tick(n) { renderAt((n / 1000) % END); requestAnimationFrame(tick); })(0); return true; });
}
