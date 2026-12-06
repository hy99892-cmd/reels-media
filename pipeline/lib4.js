// lib4.js — 2D "black drawing" v5 look (2026-12-06): bigger, shaded characters with outfits/hair/expressive faces,
// cinematic layered scenes (parallax city, volumetric light, glossy floor + reflections), kinetic typography,
// camera moves with handheld drift, impact/zoom/whip transitions and a film finish (grade, vignette, grain, light leak).
// Needs lib.js (g, W, H, P poses, ease/eout/cl/lerp/rnd, stroke/line/rrect, captions, finish). Poses use the P format (feet at y=0, ~176 units tall).
const BUF = document.createElement('canvas'); BUF.width = W; BUF.height = H; const bx = BUF.getContext('2d');
const backOut = t => { t = cl(t); const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); };
const sm = t => { t = cl(t); return t * t * (3 - 2 * t); };
function hexA(hex, a) { const n = parseInt(hex.slice(1), 16); return `rgba(${n >> 16 & 255},${n >> 8 & 255},${n & 255},${a})`; }
function shade(hex, k) { const n = parseInt(hex.slice(1), 16); const f = v => Math.max(0, Math.min(255, Math.round(v * k))); return `rgb(${f(n >> 16 & 255)},${f(n >> 8 & 255)},${f(n & 255)})`; }

// ---------- camera: smooth moves + handheld drift + impact shake ----------
let SHAKE = 0;
function cam5(t, { z = 1, x = W / 2, y = H / 2, roll = 0, drift = 1 } = {}) {
  const dx = (Math.sin(t * .7) * 6 + Math.sin(t * 1.9 + 1) * 3) * drift, dy = (Math.sin(t * .9 + 2) * 5 + Math.sin(t * 2.3) * 2) * drift;
  const sx = SHAKE * (rnd(Math.floor(t * 30)) - .5) * 2, sy = SHAKE * (rnd(Math.floor(t * 30) + 77) - .5) * 2;
  g.save(); g.translate(W / 2 + dx + sx, H / 2 + dy + sy); g.rotate(roll + Math.sin(t * .6) * .004 * drift); g.scale(z, z); g.translate(-x, -y);
}
function impact(t, at, amt = 26, dur = .45) { const k = (t - at) / dur; if (k >= 0 && k < 1) SHAKE = Math.max(SHAKE, amt * (1 - k) * (1 - k)); }

// ---------- character ----------
// o: {body, shirt, pants, shoes, hair:{style,col}, glow, rim, mood, face(-1..1), blink, alpha, shadow, reflect, scarf, cap, look:[dx,dy], talk}
function fig2(x, y, s, p, o = {}) {
  const a = o.alpha ?? 1; if (a <= 0) return;
  const body = o.body || '#f3efe6', shirt = o.shirt || '#e9e4da', pants = o.pants || '#2c3142', shoes = o.shoes || '#15161c', glow = o.glow || 'rgba(255,255,255,.55)';
  const flip = (o.face ?? 0) < -.3 ? -1 : 1;
  const P2 = k => [p[k][0] * flip, p[k][1]];
  g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(s, s);
  // contact shadow
  if (o.shadow !== false) { const sg = g.createRadialGradient(0, 0, 2, 0, 0, 60); sg.addColorStop(0, 'rgba(0,0,0,.55)'); sg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = sg; g.save(); g.scale(1, .22); g.beginPath(); g.arc(p.hip[0] * flip * .3, 0, 60, 0, 7); g.fill(); g.restore(); }
  const draw = (refl) => {
    g.lineCap = 'round'; g.lineJoin = 'round';
    const seg = (pts, w, col, hi = true) => { g.strokeStyle = col; g.lineWidth = w; g.beginPath(); g.moveTo(...P2(pts[0])); for (let i = 1; i < pts.length; i++) g.lineTo(...P2(pts[i])); g.stroke();
      if (hi && !refl) { g.save(); g.globalAlpha *= .28; g.strokeStyle = '#fff'; g.lineWidth = w * .28; g.translate(-w * .18, -w * .12); g.beginPath(); g.moveTo(...P2(pts[0])); for (let i = 1; i < pts.length; i++) g.lineTo(...P2(pts[i])); g.stroke(); g.restore(); } };
    const shoe = (k, col) => { const [fx, fy] = P2(k); g.fillStyle = col; rrect(fx - 9, fy - 9, 24, 11, 5); g.fill(); g.fillStyle = 'rgba(255,255,255,.75)'; g.fillRect(fx - 9, fy, 24, 2.5); };
    // far limbs (darker), torso, near limbs
    g.shadowColor = glow; g.shadowBlur = refl ? 0 : 22;
    seg(['hip', 'rk', 'rf'], 12.5, shade(pants, .7)); shoe('rf', shade(shoes, .8));
    seg(['n', 're'], 11, shade(shirt, .78)); seg(['re', 'rh'], 9.5, shade(body, .8), false);
    g.fillStyle = shade(body, .8); g.beginPath(); g.arc(...P2('rh'), 6.5, 0, 7); g.fill();
    // torso: tapered shirt shape
    { const [nx, ny] = P2('n'), [hx, hy] = P2('hip'); const ang = Math.atan2(hy - ny, hx - nx), px = Math.cos(ang + Math.PI / 2), py = Math.sin(ang + Math.PI / 2);
      g.fillStyle = shirt; g.beginPath(); g.moveTo(nx + px * 19, ny + py * 19); g.lineTo(hx + px * 15, hy + py * 15); g.quadraticCurveTo(hx, hy + 6, hx - px * 15, hy - py * 15); g.lineTo(nx - px * 19, ny - py * 19); g.quadraticCurveTo(nx, ny - 9, nx + px * 19, ny + py * 19); g.fill();
      if (!refl) { g.save(); g.shadowBlur = 0; g.clip(); const tg = g.createLinearGradient(nx - 22, 0, nx + 22, 0); tg.addColorStop(0, 'rgba(255,255,255,.22)'); tg.addColorStop(.55, 'rgba(255,255,255,0)'); tg.addColorStop(1, 'rgba(0,0,0,.28)'); g.fillStyle = tg; g.fillRect(nx - 60, ny - 20, 120, hy - ny + 40);
        g.strokeStyle = 'rgba(0,0,0,.22)'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(nx - 7, ny + 1); g.lineTo(nx, ny + 10); g.lineTo(nx + 7, ny + 1); g.stroke(); g.restore(); }
      // belt / pants top
      g.fillStyle = pants; g.beginPath(); g.ellipse(hx, hy, 15, 7, ang - Math.PI / 2, 0, 7); g.fill(); }
    seg(['hip', 'lk', 'lf'], 13, pants); shoe('lf', shoes);
    if (o.scarf) { const [nx, ny] = P2('n'); g.fillStyle = o.scarf; g.beginPath(); g.ellipse(nx, ny - 2, 15, 7, 0, 0, 7); g.fill(); g.strokeStyle = o.scarf; g.lineWidth = 7; g.beginPath(); g.moveTo(nx - 4 * flip, ny); g.quadraticCurveTo(nx - 18 * flip, ny + 14 + (o.wind || 0) * 4, nx - 26 * flip - (o.wind || 0) * 22, ny + 26); g.stroke(); }
    seg(['n', 'le'], 11.5, shirt); seg(['le', 'lh'], 10, body, false); g.fillStyle = body; g.beginPath(); g.arc(...P2('lh'), 7, 0, 7); g.fill();
    // head
    const [hx, hy] = P2('h'); const R0 = 27;
    g.fillStyle = body; g.beginPath(); g.arc(hx, hy, R0, 0, 7); g.fill();
    if (!refl) { g.save(); g.shadowBlur = 0; const hg = g.createRadialGradient(hx - 9, hy - 11, 3, hx, hy, R0); hg.addColorStop(0, 'rgba(255,255,255,.35)'); hg.addColorStop(.6, 'rgba(255,255,255,0)'); hg.addColorStop(1, 'rgba(0,0,0,.22)'); g.fillStyle = hg; g.beginPath(); g.arc(hx, hy, R0, 0, 7); g.fill(); g.restore(); }
    hair2(hx, hy, R0, o.hair, flip, refl);
    if (o.cap) { g.fillStyle = o.cap; g.beginPath(); g.arc(hx, hy - 4, R0 + 1.5, Math.PI * 1.02, Math.PI * 1.98); g.fill(); g.beginPath(); g.ellipse(hx + 18 * flip, hy - 7, 20, 5, 0, 0, 7); g.fill(); }
    if (!refl) face2(hx + (o.face ?? 0) * 7 * flip * flip, hy, o);
  };
  // floor reflection
  if (o.reflect) { g.save(); g.scale(1, -1); g.globalAlpha *= .1; draw(true); g.restore(); }
  draw(false);
  g.restore();
}
function hair2(hx, hy, R0, h, flip, refl) {
  if (!h) return; const col = h.col || '#1b1410'; g.fillStyle = col; g.save(); g.shadowBlur = 0;
  const st = h.style || 'short';
  if (st === 'short' || st === 'tuft' || st === 'spiky') { g.beginPath(); g.arc(hx, hy - 3, R0 + 2.5, Math.PI * 1.05, Math.PI * 1.95); g.quadraticCurveTo(hx + 10 * flip, hy - 14, hx - 2 * flip, hy - 18); g.quadraticCurveTo(hx - 16 * flip, hy - 12, hx - (R0 + 2) * flip, hy - 2); g.fill();
    if (st === 'tuft') { g.beginPath(); g.moveTo(hx - 4, hy - R0 - 1); g.quadraticCurveTo(hx + 6 * flip, hy - R0 - 16, hx + 16 * flip, hy - R0 - 8); g.quadraticCurveTo(hx + 8 * flip, hy - R0 - 4, hx + 6, hy - R0 + 4); g.fill(); }
    if (st === 'spiky') for (let i = -2; i <= 2; i++) { g.beginPath(); g.moveTo(hx + i * 10 - 6, hy - R0 + 4); g.lineTo(hx + i * 12 + 4 * flip, hy - R0 - 14 + Math.abs(i) * 3); g.lineTo(hx + i * 10 + 6, hy - R0 + 4); g.fill(); } }
  else if (st === 'long' || st === 'pony') { g.beginPath(); g.arc(hx, hy - 2, R0 + 3, Math.PI * .98, Math.PI * 2.02); g.lineTo(hx + (R0 + 3), hy + (st === 'long' ? 34 : 4)); g.lineTo(hx + R0 - 6, hy + (st === 'long' ? 34 : 4)); g.lineTo(hx + R0 - 8, hy - 6); g.quadraticCurveTo(hx, hy - 20, hx - R0 + 8, hy - 6); g.lineTo(hx - R0 + 6, hy + (st === 'long' ? 34 : 4)); g.lineTo(hx - R0 - 3, hy + (st === 'long' ? 34 : 4)); g.fill();
    if (st === 'pony') { g.beginPath(); g.ellipse(hx - (R0 + 8) * flip, hy - 4, 9, 22, .5 * flip, 0, 7); g.fill(); } }
  else if (st === 'bun') { g.beginPath(); g.arc(hx, hy - 3, R0 + 2, Math.PI * 1.02, Math.PI * 1.98); g.quadraticCurveTo(hx, hy - 16, hx - R0 - 2, hy - 2); g.fill(); g.beginPath(); g.arc(hx - 4 * flip, hy - R0 - 8, 11, 0, 7); g.fill(); }
  else if (st === 'curly') { for (let i = 0; i < 9; i++) { const an = Math.PI * (1.0 + i / 8); g.beginPath(); g.arc(hx + Math.cos(an) * (R0 + 1), hy - 2 + Math.sin(an) * (R0 + 1), 9.5, 0, 7); g.fill(); } }
  if (!refl) { g.globalAlpha *= .35; g.strokeStyle = '#fff'; g.lineWidth = 2.2; g.beginPath(); g.arc(hx, hy - 3, R0 - 2, Math.PI * 1.25, Math.PI * 1.5); g.stroke(); }
  g.restore();
}
// faces: neutral happy smile sad angry shock determined calm tired
function face2(fx, fy, o) {
  const mood = o.mood || 'neutral', blink = o.blink, [lx, ly] = o.look || [0, 0]; g.save(); g.shadowBlur = 0;
  const ink = '#14161c'; g.fillStyle = ink; g.strokeStyle = ink; g.lineCap = 'round';
  const ex = 9.5, ey = fy - 2;
  const eye = (cx, sc = 1) => { if (blink || mood === 'tired') { g.lineWidth = 2.6; g.beginPath(); g.arc(cx, ey + (blink ? 0 : 1), 4.2, Math.PI * .1, Math.PI * .9); g.stroke(); return; }
    const h = (mood === 'shock' ? 6.2 : mood === 'angry' || mood === 'determined' ? 3.8 : 5) * sc; g.beginPath(); g.ellipse(cx + lx, ey + ly, 3.4 * sc, h, 0, 0, 7); g.fill();
    g.fillStyle = '#fff'; g.beginPath(); g.arc(cx + lx - 1.1, ey + ly - h * .45, 1.2, 0, 7); g.fill(); g.fillStyle = ink; };
  eye(fx - ex); eye(fx + ex);
  // brows
  g.lineWidth = 2.8; const br = (cx, sgn) => { let y1 = ey - 9, y2 = ey - 9; if (mood === 'angry' || mood === 'determined') { y1 = ey - 11 + (sgn < 0 ? 0 : 4); y2 = ey - 11 + (sgn < 0 ? 4 : 0); } if (mood === 'sad' || mood === 'tired') { y1 = ey - 9 + (sgn < 0 ? 2 : -2); y2 = ey - 9 + (sgn < 0 ? -2 : 2); } if (mood === 'shock') { y1 = y2 = ey - 13; }
    g.beginPath(); g.moveTo(cx - 4.5, y1); g.lineTo(cx + 4.5, y2); g.stroke(); };
  br(fx - ex, -1); br(fx + ex, 1);
  // blush
  g.fillStyle = 'rgba(255,110,110,.22)'; g.beginPath(); g.ellipse(fx - 15, fy + 6, 5, 2.6, 0, 0, 7); g.ellipse(fx + 15, fy + 6, 5, 2.6, 0, 0, 7); g.fill();
  g.fillStyle = ink; g.lineWidth = 2.6; const my = fy + 10, tk = o.talk ? Math.abs(Math.sin(o.talk * 18)) : 0;
  if (tk > .25) { g.beginPath(); g.ellipse(fx, my, 4.5, 2 + tk * 3, 0, 0, 7); g.fill(); }
  else if (mood === 'happy') { g.beginPath(); g.moveTo(fx - 7, my - 2); g.quadraticCurveTo(fx, my + 9, fx + 7, my - 2); g.closePath(); g.fill(); }
  else if (mood === 'smile' || mood === 'calm') { g.beginPath(); g.moveTo(fx - 6, my - 1); g.quadraticCurveTo(fx, my + 4, fx + 6, my - 1); g.stroke(); }
  else if (mood === 'sad' || mood === 'tired') { g.beginPath(); g.moveTo(fx - 6, my + 3); g.quadraticCurveTo(fx, my - 3, fx + 6, my + 3); g.stroke(); }
  else if (mood === 'shock') { g.beginPath(); g.ellipse(fx, my + 1, 3.6, 5, 0, 0, 7); g.fill(); }
  else if (mood === 'angry') { g.beginPath(); g.moveTo(fx - 6, my + 2); g.lineTo(fx + 6, my + 1); g.stroke(); }
  else if (mood === 'determined') { g.beginPath(); g.moveTo(fx - 6, my + 1); g.quadraticCurveTo(fx + 2, my + 2, fx + 6, my - 1); g.stroke(); }
  else { g.beginPath(); g.moveTo(fx - 5, my); g.lineTo(fx + 5, my); g.stroke(); }
  if (o.tear) { g.fillStyle = 'rgba(140,200,255,.9)'; const ty = ey + 6 + (o.tear % 1) * 18; g.beginPath(); g.ellipse(fx + ex + 2, ty, 1.8, 2.8, 0, 0, 7); g.fill(); }
  g.restore();
}
// smoother walk/run cycles (bent knees, counter arm swing, bob)
function walk2(ph, run = 0) { const s = Math.sin(ph), c = Math.cos(ph), A = run ? 1.45 : 1, bob = Math.abs(Math.cos(ph)) * (run ? 7 : 4), lean = run ? 14 : 3;
  const o = { h: [lean + 2, -172 + bob - (run ? 6 : 0)], n: [lean, -150 + bob - (run ? 5 : 0)], hip: [0, -82 + bob],
    lf: [26 * s * A, -Math.max(0, -c) * (run ? 26 : 12)], rf: [-26 * s * A, -Math.max(0, c) * (run ? 26 : 12)],
    lk: [12 * s * A + 8 + (run ? 6 : 0), -42 + bob * .5 - Math.max(0, -c) * 8], rk: [-12 * s * A + 8 + (run ? 6 : 0), -42 + bob * .5 - Math.max(0, c) * 8],
    le: [lean - 18 * s * A * .8 - 4, -114 + bob], re: [lean + 18 * s * A * .8 - 4, -114 + bob],
    lh: [lean - 30 * s * A * .9 + (run ? 10 : 0), -84 + bob - (run ? 18 + Math.max(0, -s) * 14 : 0)], rh: [lean + 30 * s * A * .9 + (run ? 10 : 0), -84 + bob - (run ? 18 + Math.max(0, s) * 14 : 0)] };
  return o; }
function breathe(p0, t, amt = 1) { const o = {}; const b = Math.sin(t * 2.2) * 2 * amt; for (const k in p0) o[k] = [p0[k][0], p0[k][1] + (['h', 'n', 'le', 're', 'lh', 'rh'].includes(k) ? b * (k === 'h' ? 1.2 : 1) : 0)]; return o; }

// ---------- scenes ----------
function grad(stops, y0 = 0, y1 = H) { const gr = g.createLinearGradient(0, y0, 0, y1); stops.forEach(([o, c]) => gr.addColorStop(o, c)); g.fillStyle = gr; g.fillRect(-W, -H, W * 3, H * 3); }
const SKIES = { night: [[0, '#05060f'], [.55, '#0f1330'], [1, '#1c1838']], dusk: [[0, '#0b0a1e'], [.5, '#3a1f4a'], [1, '#c2553a']], dawn: [[0, '#1a2050'], [.45, '#a8506a'], [.75, '#ffa060'], [1, '#ffd9a0']], gold: [[0, '#3a2a6a'], [.5, '#ff9a5a'], [1, '#ffe6a8']], room: [[0, '#0b0c12'], [1, '#191b26']] };
function skyMix(a, b, k) { const A = SKIES[a], B = SKIES[b]; const pick = (S, o) => { let i = 0; while (i < S.length - 2 && S[i + 1][0] < o) i++; const [o1, c1] = S[i], [o2, c2] = S[i + 1]; const f = cl((o - o1) / (o2 - o1 || 1)); const h = c => parseInt(c.slice(1), 16); const m = (x, y) => Math.round(lerp(x, y, f)); const p = h(c1), q = h(c2); return [m(p >> 16 & 255, q >> 16 & 255), m(p >> 8 & 255, q >> 8 & 255), m(p & 255, q & 255)]; };
  const gr = g.createLinearGradient(0, -200, 0, GY5); for (const o of [0, .25, .5, .75, 1]) { const x = pick(A, o), y = pick(B, o); gr.addColorStop(o, `rgb(${Math.round(lerp(x[0], y[0], k))},${Math.round(lerp(x[1], y[1], k))},${Math.round(lerp(x[2], y[2], k))})`); } g.fillStyle = gr; g.fillRect(-W, -H, W * 3, GY5 + H); }
let GY5 = 1420;
function stars5(t, a = 1, n = 160) { if (a <= 0) return; g.save(); for (let i = 0; i < n; i++) { const x = rnd(i + 7) * W * 1.6 - W * .3, y = rnd(i + 3) * GY5 * .7 - 200, tw = .5 + .5 * Math.sin(t * (1 + rnd(i) * 2) + i); g.globalAlpha = a * (.25 + .6 * tw) * (.4 + rnd(i + 1) * .6); g.fillStyle = '#fff'; g.beginPath(); g.arc(x, y, .8 + rnd(i + 9) * 1.8, 0, 7); g.fill(); } g.restore(); }
function moon(x, y, r, a = 1) { if (a <= 0) return; g.save(); g.globalAlpha = a; const mg = g.createRadialGradient(x, y, r * .5, x, y, r * 5); mg.addColorStop(0, 'rgba(200,215,255,.35)'); mg.addColorStop(1, 'rgba(200,215,255,0)'); g.fillStyle = mg; g.fillRect(x - r * 5, y - r * 5, r * 10, r * 10); g.fillStyle = '#e9eeff'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.fillStyle = 'rgba(150,160,200,.35)'; g.beginPath(); g.arc(x - r * .3, y - r * .2, r * .18, 0, 7); g.arc(x + r * .25, y + r * .3, r * .12, 0, 7); g.fill(); g.restore(); }
function sun5(x, y, r, a = 1, t = 0) { if (a <= 0) return; g.save(); g.globalAlpha = a; const sg = g.createRadialGradient(x, y, r * .3, x, y, r * 7); sg.addColorStop(0, 'rgba(255,230,170,.9)'); sg.addColorStop(.25, 'rgba(255,170,90,.35)'); sg.addColorStop(1, 'rgba(255,140,80,0)'); g.fillStyle = sg; g.fillRect(x - r * 7, y - r * 7, r * 14, r * 14);
  g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 14; i++) { const an = i / 14 * Math.PI * 2 + t * .05; g.fillStyle = 'rgba(255,200,120,.05)'; g.beginPath(); g.moveTo(x, y); g.arc(x, y, r * 9, an, an + .09); g.fill(); } g.globalCompositeOperation = 'source-over'; g.fillStyle = '#fff4d8'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.restore(); }
// layered city: depth 0 (far) .. 2 (near); lit windows; parallax by camera pan px
function city5(pan, { a = 1, lit = 1, tone = '#0d0f1c', seed = 3 } = {}) {
  const layers = [[.25, 260, 560, .55, shade(tone, 1.6)], [.5, 160, 420, .8, shade(tone, 1.2)], [.85, 90, 300, 1, tone]];
  layers.forEach(([d, hmin, hvar, al, col], li) => { g.save(); g.globalAlpha = a * al; let x = -600 - ((pan * d) % 2400), i = 0;
    while (x < W + 600) { const w = 90 + rnd(seed * 40 + li * 99 + i) * 140, h = hmin + rnd(seed * 70 + li * 13 + i) * hvar, top = GY5 - h; g.fillStyle = col; g.fillRect(x, top, w - 6, h);
      if (rnd(i + li) > .6) { g.fillRect(x + w * .3, top - 30, w * .2, 30); }
      if (lit > 0 && li > 0) for (let wy = top + 24; wy < GY5 - 30; wy += 34) for (let wx = x + 14; wx < x + w - 24; wx += 26) { const r = rnd(wx * .37 + wy * 1.7 + li); if (r > .72) { g.fillStyle = r > .93 ? `rgba(255,200,120,${.75 * lit})` : `rgba(255,220,160,${.32 * lit})`; g.fillRect(wx, wy, 11, 15); g.fillStyle = col; } }
      x += w; i++; }
    g.restore(); });
}
function hills5(pan, cols = ['#2a1a3a', '#1a1028', '#0c0814'], a = 1) { cols.forEach((c, li) => { const d = .3 + li * .35; g.save(); g.globalAlpha = a; g.fillStyle = c; g.beginPath(); g.moveTo(-W, GY5 + 10); for (let x = -W; x <= W * 2; x += 40) { const X = x - pan * d; g.lineTo(x, GY5 - 120 - li * -40 - Math.sin(X * .004 + li * 2) * 90 - Math.sin(X * .011 + li) * 40 + li * 30); } g.lineTo(W * 2, GY5 + 10); g.fill(); g.restore(); }); }
// glossy floor with perspective lines + horizon glow
function ground5(col = '#08080e', line = 'rgba(160,170,255,.22)', glowCol = 'rgba(255,190,130,.0)', pan = 0) {
  const gr = g.createLinearGradient(0, GY5, 0, H + 200); gr.addColorStop(0, shade(col, 2.2)); gr.addColorStop(.15, col); gr.addColorStop(1, '#000'); g.fillStyle = gr; g.fillRect(-W, GY5, W * 3, H);
  g.save(); g.strokeStyle = line; g.lineWidth = 1.5; for (let i = -14; i <= 14; i++) { const x0 = W / 2 + i * 90 - (pan % 90); g.beginPath(); g.moveTo(x0, GY5); g.lineTo(W / 2 + (x0 - W / 2) * 4.5, H + 300); g.stroke(); }
  for (let j = 1; j < 9; j++) { const y = GY5 + Math.pow(j / 8, 2.2) * (H - GY5 + 200); g.globalAlpha = .6 * (1 - j / 10); g.beginPath(); g.moveTo(-W, y); g.lineTo(W * 2, y); g.stroke(); } g.restore();
  const hg = g.createLinearGradient(0, GY5 - 40, 0, GY5 + 40); hg.addColorStop(0, 'rgba(0,0,0,0)'); hg.addColorStop(.5, glowCol); hg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = hg; g.fillRect(-W, GY5 - 40, W * 3, 80);
  line5(-W, GY5, W * 2, GY5, 'rgba(255,255,255,.25)', 2, 8); }
function line5(x1, y1, x2, y2, col, w, blur = 0) { g.save(); g.strokeStyle = col; g.lineWidth = w; g.shadowColor = col; g.shadowBlur = blur; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2, y2); g.stroke(); g.restore(); }
// volumetric cone of light (street lamp, window, spotlight)
function beam(x, y, w0, w1, len, col = '255,225,170', a = .35, ang = 0) { if (a <= 0) return; g.save(); g.translate(x, y); g.rotate(ang); const bg2 = g.createLinearGradient(0, 0, 0, len); bg2.addColorStop(0, `rgba(${col},${a})`); bg2.addColorStop(1, `rgba(${col},0)`); g.fillStyle = bg2; g.globalCompositeOperation = 'lighter'; g.beginPath(); g.moveTo(-w0 / 2, 0); g.lineTo(w0 / 2, 0); g.lineTo(w1 / 2, len); g.lineTo(-w1 / 2, len); g.fill();
  const pg = g.createRadialGradient(0, len, 5, 0, len, w1 * .6); pg.addColorStop(0, `rgba(${col},${a * .6})`); pg.addColorStop(1, `rgba(${col},0)`); g.fillStyle = pg; g.save(); g.translate(0, len); g.scale(1, .25); g.beginPath(); g.arc(0, 0, w1 * .6, 0, 7); g.fill(); g.restore(); g.restore(); }
function lamp5(x, a = 1, on = 1, h = 620) { g.save(); g.globalAlpha *= a; g.strokeStyle = '#1a1c24'; g.lineWidth = 14; g.lineCap = 'round'; g.beginPath(); g.moveTo(x, GY5); g.lineTo(x, GY5 - h); g.quadraticCurveTo(x, GY5 - h - 40, x + 60, GY5 - h - 40); g.stroke(); g.fillStyle = '#1a1c24'; rrect(x + 40, GY5 - h - 52, 70, 22, 8); g.fill();
  if (on > 0) { g.fillStyle = `rgba(255,236,190,${on})`; g.shadowColor = '#ffd89a'; g.shadowBlur = 40; rrect(x + 46, GY5 - h - 32, 58, 8, 4); g.fill(); g.shadowBlur = 0; } g.restore(); if (on > 0) beam(x + 75, GY5 - h - 28, 50, 560, h + 28, '255,220,160', .22 * on * a); }
function bench5(x, a = 1) { g.save(); g.globalAlpha *= a; g.fillStyle = '#20222c'; for (let i = 0; i < 3; i++) { rrect(x - 170, GY5 - 112 - i * 22, 340, 14, 5); g.fill(); } rrect(x - 170, GY5 - 200, 340, 14, 5); g.fill(); rrect(x - 170, GY5 - 230, 340, 14, 5); g.fill(); g.fillRect(x - 150, GY5 - 112, 12, 112); g.fillRect(x + 138, GY5 - 112, 12, 112); g.restore(); }
// foreground blurred element (depth of field) — big soft silhouette passing in front of the lens
function fgBlur(x, y, w, h, col = '#000', a = .9, r = 40) { g.save(); g.globalAlpha *= a; g.filter = `blur(${r}px)`; g.fillStyle = col; rrect(x - w / 2, y - h / 2, w, h, w * .3); g.fill(); g.filter = 'none'; g.restore(); }
// floating light particles / bokeh
function bokeh5(t, a = 1, col = '255,210,150', n = 26, spd = 1) { if (a <= 0) return; g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < n; i++) { const z = .3 + rnd(i * 3) * .7, x = (rnd(i) * W * 1.2 + t * 14 * spd * z) % (W * 1.2) - W * .1, y = (rnd(i + 5) * H - t * 22 * spd * z + H * 2) % H, r = 4 + z * 22;
  const bg3 = g.createRadialGradient(x, y, 0, x, y, r); bg3.addColorStop(0, `rgba(${col},${.35 * a * z})`); bg3.addColorStop(.7, `rgba(${col},${.12 * a * z})`); bg3.addColorStop(1, `rgba(${col},0)`); g.fillStyle = bg3; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); } g.restore(); }
function dustPuff(x, y, k, s = 1) { if (k < 0 || k > 1) return; g.save(); for (let i = 0; i < 6; i++) { const an = Math.PI + (i / 5) * Math.PI; g.globalAlpha = (1 - k) * .35; g.fillStyle = '#cfc6b8'; g.beginPath(); g.arc(x + Math.cos(an) * k * 50 * s, y + Math.sin(an) * k * 14 * s - k * 10, (6 + k * 16) * s, 0, 7); g.fill(); } g.restore(); }
function shards(x, y, t0, t, n = 24, col = '#fff') { const k = t - t0; if (k < 0 || k > 1.4) return; g.save(); for (let i = 0; i < n; i++) { const an = rnd(i + 1) * 6.28, sp = 300 + rnd(i + 2) * 700; const px = x + Math.cos(an) * sp * k, py = y + Math.sin(an) * sp * k + 600 * k * k; g.globalAlpha = 1 - k / 1.4; g.fillStyle = col; g.save(); g.translate(px, py); g.rotate(k * 8 + i); g.beginPath(); g.moveTo(0, -12); g.lineTo(9, 8); g.lineTo(-8, 6); g.fill(); g.restore(); } g.restore(); }
function shock(x, y, k, col = '255,255,255', r = 520) { if (k < 0 || k > 1) return; g.save(); g.globalAlpha = (1 - k) * .8; g.strokeStyle = `rgb(${col})`; g.lineWidth = 18 * (1 - k) + 2; g.shadowColor = `rgb(${col})`; g.shadowBlur = 30; g.beginPath(); g.arc(x, y, 30 + eout(k) * r, 0, 7); g.stroke(); g.restore(); }
function speedLines(t, a = 1, cx = W / 2, cy = H / 2, col = '255,255,255') { if (a <= 0) return; g.save(); for (let i = 0; i < 70; i++) { const an = rnd(i) * 6.28, ph = (t * 2.2 + rnd(i + 4)) % 1, r1 = 300 + ph * 900; g.globalAlpha = a * (1 - ph) * .5; g.strokeStyle = `rgb(${col})`; g.lineWidth = 2 + rnd(i) * 3; g.beginPath(); g.moveTo(cx + Math.cos(an) * r1, cy + Math.sin(an) * r1); g.lineTo(cx + Math.cos(an) * (r1 + 120 + ph * 200), cy + Math.sin(an) * (r1 + 120 + ph * 200)); g.stroke(); } g.restore(); }

// ---------- kinetic typography ----------
// slam: big word drops in with overshoot, motion trail and RGB split, then holds / exits
function slam5(word, t, at, { x = W / 2, y = 760, size = 190, col = '#fff', accent = '#ff3b2f', dur = 1.2, rot = -.04, out = .25 } = {}) {
  const k = t - at; if (k < 0 || k > dur + out) return; const e = backOut(k / .32), o = k > dur ? 1 - (k - dur) / out : 1;
  g.save(); g.translate(x, y); g.rotate(rot * (1 - cl(k / .3)) + rot * .4); const sc = lerp(2.6, 1, e) * (1 + Math.max(0, k - .4) * .03); g.font = `900 ${size}px Mont`; g.textAlign = 'center'; g.textBaseline = 'middle';
  for (let i = 3; i >= 1; i--) { g.save(); g.globalAlpha = o * cl(1 - k / .35) * .18 * i; g.scale(sc * (1 + i * .08), sc * (1 + i * .08)); g.fillStyle = accent; g.fillText(word, 0, 0); g.restore(); }
  g.scale(sc, sc); g.globalAlpha = o * cl(k / .08);
  g.globalCompositeOperation = 'lighter'; g.fillStyle = 'rgba(255,40,60,.75)'; g.fillText(word, -5 * (1 - cl(k / .5)) - 2, 0); g.fillStyle = 'rgba(40,200,255,.75)'; g.fillText(word, 5 * (1 - cl(k / .5)) + 2, 0); g.globalCompositeOperation = 'source-over';
  g.fillStyle = col; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 30; g.fillText(word, 0, 0);
  // underline swipe
  const w = g.measureText(word).width; g.shadowBlur = 0; g.fillStyle = accent; g.fillRect(-w / 2, size * .52, w * eout(cl((k - .15) / .35)), size * .07); g.restore(); }
// slanted strip label (lkanimator style) sliding in
function strip5(txt, t, at, { y = 560, col = '#ff3b2f', fg = '#fff', size = 64, dur = 2, from = -1 } = {}) { const k = t - at; if (k < 0 || k > dur + .3) return; const e = eout(cl(k / .35)), o = k > dur ? 1 - (k - dur) / .3 : 1;
  g.save(); g.globalAlpha = o; g.translate(W / 2 + from * (1 - e) * 1200, y); g.rotate(-.06); g.font = `900 ${size}px Mont`; const w = g.measureText(txt).width + 80; g.fillStyle = col; g.beginPath(); g.moveTo(-w / 2 - 20, -size * .75); g.lineTo(w / 2 + 20, -size * .75); g.lineTo(w / 2, size * .75); g.lineTo(-w / 2 - 40, size * .75); g.fill(); g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, -10, 4); g.restore(); }
// counter / number ticking up
function counter5(t, at, from, to, dur, { x = W / 2, y = 600, size = 150, col = '#ffd27a', suffix = '' } = {}) { const k = cl((t - at) / dur); if (t < at) return; const v = Math.round(lerp(from, to, eout(k))); g.save(); g.font = `900 ${size}px Mont`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = col; g.shadowColor = col; g.shadowBlur = 30; g.fillText(v.toLocaleString('en') + suffix, x, y); g.restore(); }

// ---------- transitions (operate on the finished frame) ----------
function snap() { bx.setTransform(1, 0, 0, 1, 0, 0); bx.clearRect(0, 0, W, H); bx.drawImage(g.canvas, 0, 0); }
// zoom blur burst (impact / scene change)
function zoomBlur(t, at, dur = .4, amt = .12) { const k = (t - at) / dur; if (k < -1 || k > 1) return; const s = (1 - Math.abs(k)) * amt; if (s <= .002) return; snap(); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); for (let i = 1; i <= 5; i++) { const z = 1 + s * i / 5; g.globalAlpha = .22; g.drawImage(BUF, W / 2 - W * z / 2, H / 2 - H * z / 2, W * z, H * z); } g.restore(); }
// whip pan: horizontal smear
function whip(t, at, dur = .35, dir = 1) { const k = (t - at) / dur; if (k < -1 || k > 1) return; const s = (1 - Math.abs(k)); if (s <= .02) return; snap(); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); for (let i = 1; i <= 6; i++) { g.globalAlpha = .2; g.drawImage(BUF, dir * s * 60 * i, 0); } g.restore(); }
// iris / circle wipe from black
function iris(t, at, dur = .6, x = W / 2, y = H / 2, open = true) { const k = cl((t - at) / dur); if (t < at || k >= 1) return; const r = (open ? eout(k) : 1 - eout(k)) * 1300; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = '#000'; g.beginPath(); g.rect(0, 0, W, H); g.arc(x, y, Math.max(1, r), 0, 7, true); g.fill('evenodd'); g.restore(); }

// ---------- film finish: grade + bloom-ish glow + vignette + grain + light leak ----------
const GRAIN = [0, 1, 2, 3].map(i => { const c2 = document.createElement('canvas'); c2.width = 256; c2.height = 256; const x = c2.getContext('2d'); const id = x.createImageData(256, 256); for (let j = 0; j < id.data.length; j += 4) { const v = rnd(j * .13 + i * 911) * 255; id.data[j] = id.data[j + 1] = id.data[j + 2] = v; id.data[j + 3] = 255; } x.putImageData(id, 0, 0); return c2; });
function film(t, { vig = .55, grain = .06, leak = 0, leakCol = '255,150,80', bloom = .25, warm = 0 } = {}) {
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  if (bloom > 0) { snap(); g.globalCompositeOperation = 'screen'; g.globalAlpha = bloom; g.filter = 'blur(18px) brightness(1.1)'; g.drawImage(BUF, 0, 0); g.filter = 'none'; g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; }
  if (warm) { g.globalCompositeOperation = 'soft-light'; g.fillStyle = warm > 0 ? `rgba(255,170,90,${warm})` : `rgba(80,140,255,${-warm})`; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'source-over'; }
  if (leak > 0) { const lx = W * (.15 + .7 * (.5 + .5 * Math.sin(t * .35))), lg = g.createRadialGradient(lx, -100, 50, lx, -100, 1100); lg.addColorStop(0, `rgba(${leakCol},${.45 * leak})`); lg.addColorStop(1, `rgba(${leakCol},0)`); g.globalCompositeOperation = 'screen'; g.fillStyle = lg; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'source-over'; }
  const vg = g.createRadialGradient(W / 2, H * .5, H * .25, W / 2, H * .5, H * .78); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(0,0,0,${vig})`); g.fillStyle = vg; g.fillRect(0, 0, W, H);
  if (grain > 0) { g.globalAlpha = grain; g.globalCompositeOperation = 'overlay'; const gc = GRAIN[Math.floor(t * 24) % 4]; for (let y = 0; y < H; y += 256) for (let x = 0; x < W; x += 256) g.drawImage(gc, x, y); g.globalCompositeOperation = 'source-over'; g.globalAlpha = 1; }
  // cinematic letterbox hint
  g.restore(); }

// ---------- fig3: the classic glowing line stickman, drawn better (user 2026-12-06: keep the simple line style) ----------
// smooth bent limbs (curves through the joints), tapered brush strokes, neon glow, round white head with a clean expressive face,
// optional tiny hair tuft lines, a single accent (scarf line) and a soft reflection. o: {color, glow, lw, mood, face, blink, alpha, look, tear, talk, hair:'tuft'|'spike'|'bun'|'long', accent, wind, reflect, dim}
function fig3(x, y, s, p, o = {}) {
  const a = o.alpha ?? 1; if (a <= 0) return; const col = o.color || '#fbfaf6', glow = o.glow || 'rgba(255,255,255,.75)', lw = o.lw || 7.5;
  const flip = (o.face ?? 0) < -.3 ? -1 : 1; const Q = k => [p[k][0] * flip, p[k][1]];
  g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(s, s); g.lineCap = 'round'; g.lineJoin = 'round';
  if (o.shadow !== false) { const sg = g.createRadialGradient(0, 0, 2, 0, 0, 50); sg.addColorStop(0, 'rgba(0,0,0,.6)'); sg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = sg; g.save(); g.scale(1, .2); g.beginPath(); g.arc(0, 0, 50, 0, 7); g.fill(); g.restore(); }
  const curve = (k1, k2, k3, w) => { const A = Q(k1), B = Q(k2), C = Q(k3); const cx = 2 * B[0] - (A[0] + C[0]) / 2, cy = 2 * B[1] - (A[1] + C[1]) / 2; g.lineWidth = w; g.beginPath(); g.moveTo(...A); g.quadraticCurveTo(cx, cy, ...C); g.stroke(); };
  const body = (refl) => {
    g.strokeStyle = col; g.fillStyle = col;
    for (const pass of (refl ? [0] : [0, 1])) {
      g.shadowColor = glow; g.shadowBlur = refl ? 0 : (pass ? 10 : 30);
      const w = pass ? lw * .62 : lw;
      // far limbs a touch thinner, near limbs full
      curve('hip', 'rk', 'rf', w * .92); curve('n', 're', 'rh', w * .86);
      // spine with a soft S-curve
      { const N = Q('n'), Hh = Q('hip'); g.lineWidth = w * 1.12; g.beginPath(); g.moveTo(...N); g.bezierCurveTo(N[0] + 4 * flip, N[1] + 22, Hh[0] - 3 * flip, Hh[1] - 22, ...Hh); g.stroke(); }
      curve('hip', 'lk', 'lf', w); curve('n', 'le', 'lh', w);
      // hands + feet
      for (const k of ['lh', 'rh']) { const [hx, hy] = Q(k); g.beginPath(); g.arc(hx, hy, w * .78, 0, 7); g.fill(); }
      for (const k of ['lf', 'rf']) { const [fx, fy] = Q(k); g.lineWidth = w * .95; g.beginPath(); g.moveTo(fx - 3 * flip, fy); g.lineTo(fx + 9 * flip, fy); g.stroke(); }
      // neck
      { const N = Q('n'), Hd = Q('h'); g.lineWidth = w * .8; g.beginPath(); g.moveTo(...N); g.lineTo(lerp(N[0], Hd[0], .45), lerp(N[1], Hd[1], .45)); g.stroke(); }
      // head
      const [hx, hy] = Q('h'); g.beginPath(); g.arc(hx, hy, 22, 0, 7); g.fill();
      if (o.hair && !refl) { g.lineWidth = w * .55; const H = o.hair; g.beginPath();
        if (H === 'tuft') { g.moveTo(hx - 2, hy - 21); g.quadraticCurveTo(hx + 4 * flip, hy - 34, hx + 14 * flip, hy - 30); g.moveTo(hx + 4 * flip, hy - 22); g.quadraticCurveTo(hx + 10 * flip, hy - 30, hx + 18 * flip, hy - 25); }
        else if (H === 'spike') { for (let i = -2; i <= 2; i++) { g.moveTo(hx + i * 7, hy - 21 + Math.abs(i) * 2); g.lineTo(hx + i * 9 + 3 * flip, hy - 33 + Math.abs(i) * 3); } }
        else if (H === 'bun') { g.stroke(); g.beginPath(); g.arc(hx - 4 * flip, hy - 28, 8, 0, 7); g.fill(); g.beginPath(); }
        else if (H === 'long') { g.moveTo(hx - 20 * flip, hy - 8); g.quadraticCurveTo(hx - 30 * flip, hy + 14, hx - 24 * flip, hy + 34); g.moveTo(hx + 20 * flip, hy - 8); g.quadraticCurveTo(hx + 28 * flip, hy + 12, hx + 22 * flip, hy + 28); }
        g.stroke(); }
    }
    if (o.accent && !refl) { const [nx, ny] = Q('n'), wd = o.wind || 0, ph = Math.sin((o.t || 0) * 9) * 3; g.save(); g.strokeStyle = o.accent; g.shadowColor = o.accent; g.shadowBlur = 18; g.lineWidth = lw * .9; g.beginPath(); g.moveTo(nx - 9, ny - 3); g.lineTo(nx + 9, ny - 3); g.moveTo(nx - 3 * flip, ny - 2); g.quadraticCurveTo(nx - 16 * flip, ny + 10 + ph, nx - (22 + wd * 22) * flip, ny + 22 - wd * 8 + ph); g.stroke(); g.restore(); }
  };
  if (o.reflect) { g.save(); g.scale(1, -1); g.globalAlpha *= .1; body(true); g.restore(); }
  body(false);
  if (!o.dim) { const [hx, hy] = Q('h'); face3(hx + (o.face ?? 0) * 5 * flip * flip, hy, o); }
  g.restore();
}
function face3(fx, fy, o) {
  const mood = o.mood || 'neutral', [lx, ly] = o.look || [0, 0]; g.save(); g.shadowBlur = 0; const ink = '#0b0b10'; g.fillStyle = ink; g.strokeStyle = ink; g.lineCap = 'round';
  const ex = 7.5, ey = fy - 2;
  const eye = cx => { if (o.blink || mood === 'tired') { g.lineWidth = 2.4; g.beginPath(); g.arc(cx, ey, 3.4, Math.PI * .1, Math.PI * .9); g.stroke(); return; }
    const h = mood === 'shock' ? 4.8 : (mood === 'angry' || mood === 'determined') ? 2.9 : 3.8; g.beginPath(); g.ellipse(cx + lx, ey + ly, 2.7, h, 0, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(cx + lx - .9, ey + ly - h * .45, .95, 0, 7); g.fill(); g.fillStyle = ink; };
  eye(fx - ex); eye(fx + ex); g.lineWidth = 2.3;
  const br = (cx, sg) => { let y1 = ey - 8, y2 = ey - 8; if (mood === 'angry' || mood === 'determined') { y1 = ey - 9 + (sg < 0 ? 0 : 3); y2 = ey - 9 + (sg < 0 ? 3 : 0); } else if (mood === 'sad' || mood === 'tired') { y1 = ey - 8 + (sg < 0 ? 2 : -2); y2 = ey - 8 + (sg < 0 ? -2 : 2); } else if (mood === 'shock') { y1 = y2 = ey - 11; } else if (mood === 'neutral' || mood === 'smile' || mood === 'calm' || mood === 'happy') { y1 = y2 = ey - 9; } g.beginPath(); g.moveTo(cx - 3.6, y1); g.lineTo(cx + 3.6, y2); g.stroke(); };
  if (mood !== 'neutral') { br(fx - ex, -1); br(fx + ex, 1); }
  const my = fy + 9, tk = o.talk ? Math.abs(Math.sin(o.talk * 18)) : 0; g.lineWidth = 2.4;
  if (tk > .25) { g.beginPath(); g.ellipse(fx, my, 3.6, 1.6 + tk * 2.4, 0, 0, 7); g.fill(); }
  else if (mood === 'happy') { g.beginPath(); g.moveTo(fx - 6, my - 2); g.quadraticCurveTo(fx, my + 7, fx + 6, my - 2); g.closePath(); g.fill(); }
  else if (mood === 'smile' || mood === 'calm') { g.beginPath(); g.moveTo(fx - 5, my - 1); g.quadraticCurveTo(fx, my + 3, fx + 5, my - 1); g.stroke(); }
  else if (mood === 'sad' || mood === 'tired') { g.beginPath(); g.moveTo(fx - 5, my + 2); g.quadraticCurveTo(fx, my - 3, fx + 5, my + 2); g.stroke(); }
  else if (mood === 'shock') { g.beginPath(); g.ellipse(fx, my + 1, 3, 4, 0, 0, 7); g.fill(); }
  else if (mood === 'angry') { g.beginPath(); g.moveTo(fx - 5, my + 1); g.lineTo(fx + 5, my); g.stroke(); }
  else if (mood === 'determined') { g.beginPath(); g.moveTo(fx - 5, my); g.quadraticCurveTo(fx + 1, my + 1.5, fx + 5, my - 1); g.stroke(); }
  else { g.beginPath(); g.moveTo(fx - 4, my); g.lineTo(fx + 4, my); g.stroke(); }
  if (o.tear) { g.fillStyle = 'rgba(120,190,255,.95)'; const ty = ey + 5 + (o.tear % 1) * 14; g.beginPath(); g.ellipse(fx + ex + 1.5, ty, 1.5, 2.3, 0, 0, 7); g.fill(); }
  g.restore();
}

// ================= motion v2 (2026-12-06): realistic IK gait + energetic / superhuman / fantasy moves =================
const LTH = 42, LSH = 42, LUA = 37, LFA = 35;
// 2-bone IK: root -> target, returns the middle joint; bend = +1 joint toward +x, -1 toward -x
function ik2(ax, ay, tx, ty, l1, l2, bend) { let dx = tx - ax, dy = ty - ay, d = Math.hypot(dx, dy); const dm = Math.min(d, l1 + l2 - .01); if (d > dm) { dx *= dm / d; dy *= dm / d; d = dm; }
  const a = Math.atan2(dy, dx), c = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)))); const an = a - bend * c * Math.sign(dy || 1);
  return { j: [ax + Math.cos(an) * l1, ay + Math.sin(an) * l1], e: [ax + dx, ay + dy] }; }
// arm from shoulder by swing angle (0 = hanging down, + = forward) and elbow bend (forearm rotates forward)
function arm2(sx, sy, swing, bend) { const e = [sx + Math.sin(swing) * LUA, sy + Math.cos(swing) * LUA], th = swing + bend; return { e, h: [e[0] + Math.sin(th) * LFA, e[1] + Math.cos(th) * LFA] }; }
// gait(ph, k): k 0 = relaxed walk .. 1 = full sprint. Stance/swing foot paths, knees by IK, hip bob, forward lean, counter arm swing.
function gait(ph, k = 0) { const u0 = ph / (Math.PI * 2), S = lerp(32, 64, k), lift = lerp(11, 36, k), duty = lerp(.6, .36, k);
  const foot = (u) => { u = (u % 1 + 1) % 1; if (u < duty) return [S / 2 - (u / duty) * S, 0]; const s = (u - duty) / (1 - duty); return [-S / 2 + sm(s) * S, -Math.sin(Math.PI * s) * lift - Math.sin(Math.PI * s * 2) * k * 6]; };
  const bobW = -2.6 * Math.cos(u0 * Math.PI * 4), bobR = -6 - 6 * Math.sin(u0 * Math.PI * 4 - .6);
  const hip = [lerp(0, 6, k), -82 + lerp(bobW, bobR, k) * (k > .02 ? 1 : 1) + (1 - k) * .5];
  const lean = lerp(.06, .34, k) + Math.sin(u0 * Math.PI * 4) * .02 * k;
  const n = [hip[0] + Math.sin(lean) * 68, hip[1] - Math.cos(lean) * 68]; const h = [n[0] + Math.sin(lean * .8) * 22 + 1, n[1] - Math.cos(lean * .8) * 22 + Math.cos(u0 * Math.PI * 4) * .8];
  const fl = foot(u0), fr = foot(u0 + .5); const L = ik2(hip[0], hip[1], fl[0], fl[1], LTH, LSH, 1), R = ik2(hip[0], hip[1], fr[0], fr[1], LTH, LSH, 1);
  const sw = lerp(.42, 1.05, k), bnd = lerp(.28, 1.75, k), sh = [n[0] - 1, n[1] + 5];
  const aL = arm2(sh[0], sh[1], -Math.sin(ph) * sw + lean * .5, bnd + Math.max(0, -Math.sin(ph)) * .3 * k), aR = arm2(sh[0], sh[1], Math.sin(ph) * sw + lean * .5, bnd + Math.max(0, Math.sin(ph)) * .3 * k);
  return { h, n, hip, lk: L.j, lf: L.e, rk: R.j, rf: R.e, le: aL.e, lh: aL.h, re: aR.e, rh: aR.h }; }
// idle with weight shift + breathing + small head motion
function idle2(t, amt = 1) { const w = Math.sin(t * .8) * 3 * amt, b = Math.sin(t * 2.1) * 1.6 * amt; const p = JSON.parse(JSON.stringify(P.stand)); p.hip[0] += w; p.n[0] += w * .6; p.h[0] += w * .5 + Math.sin(t * .5) * 1.5; ['h', 'n', 'le', 're', 'lh', 'rh'].forEach(k => p[k][1] += b); p.lh[0] += Math.sin(t * 1.3) * 1.5; p.rh[0] -= Math.sin(t * 1.1) * 1.5; return p; }
// keyframe poses (facing right)
const K = {
  crouch: { h: [16, -140], n: [10, -120], hip: [-4, -56], le: [-12, -98], re: [-6, -98], lh: [-34, -80], rh: [-28, -76], lk: [16, -34], rk: [10, -32], lf: [-8, 0], rf: [12, 0] },
  launch: { h: [8, -182], n: [6, -160], hip: [2, -92], le: [16, -180], re: [10, -182], lh: [24, -212], rh: [16, -214], lk: [4, -50], rk: [-2, -48], lf: [-4, -6], rf: [-8, -10] },
  tuck: { h: [8, -170], n: [4, -148], hip: [0, -84], le: [24, -124], re: [-16, -126], lh: [34, -104], rh: [-26, -110], lk: [24, -82], rk: [18, -72], lf: [4, -54], rf: [-2, -46] },
  heroLand: { h: [30, -122], n: [18, -102], hip: [-6, -46], le: [-10, -94], re: [28, -62], lh: [-44, -114], rh: [36, -4], lk: [28, -40], rk: [-32, -8], lf: [30, 0], rf: [-64, 0] },
  rise: { h: [26, -140], n: [18, -120], hip: [-2, -58], le: [16, -88], re: [20, -86], lh: [16, -58], rh: [20, -56], lk: [24, -40], rk: [18, -38], lf: [10, 0], rf: [16, 0] },
  power: { h: [0, -170], n: [0, -148], hip: [0, -78], le: [-30, -120], re: [30, -120], lh: [-28, -92], rh: [28, -92], lk: [-22, -40], rk: [22, -40], lf: [-32, 0], rf: [32, 0] },
  levitate: { h: [0, -174], n: [0, -152], hip: [0, -84], le: [-34, -138], re: [34, -138], lh: [-68, -132], rh: [68, -132], lk: [-6, -46], rk: [7, -48], lf: [-4, -8], rf: [9, -12] },
  victory: { h: [0, -178], n: [0, -154], hip: [0, -84], le: [-26, -184], re: [30, -170], lh: [-30, -220], rh: [52, -196], lk: [-12, -42], rk: [12, -42], lf: [-20, 0], rf: [20, 0] },
  windup: { h: [-6, -168], n: [-6, -146], hip: [0, -80], le: [-30, -126], re: [14, -122], lh: [-44, -138], rh: [26, -142], lk: [-16, -42], rk: [16, -40], lf: [-26, 0], rf: [24, 0] },
  strike: { h: [16, -166], n: [12, -144], hip: [2, -80], le: [48, -144], re: [-20, -120], lh: [86, -146], rh: [-6, -138], lk: [22, -42], rk: [-18, -38], lf: [36, 0], rf: [-28, 0] },
  fly: { h: [74, -150], n: [52, -142], hip: [-14, -120], le: [86, -150], re: [30, -128], lh: [118, -156], rh: [8, -118], lk: [-50, -124], rk: [-48, -112], lf: [-88, -128], rf: [-84, -108] }
};
// keyframe track: [[time, pose], ...] with smoothstep blending
function track(keys, k) { if (k <= keys[0][0]) return keys[0][1]; for (let i = 0; i < keys.length - 1; i++) { const [t1, p1] = keys[i], [t2, p2] = keys[i + 1]; if (k <= t2) return mix(p1, p2, sm((k - t1) / (t2 - t1))); } return keys[keys.length - 1][1]; }
function tremble(p, t, a = 1.5) { const o = {}; for (const k in p) o[k] = [p[k][0] + (rnd(Math.floor(t * 40) + k.length * 7) - .5) * a, p[k][1] + (rnd(Math.floor(t * 40) + k.length * 13) - .5) * a]; return o; }
// superhuman jump: returns {pose, x, y} for k in 0..1 (anticipation, launch, airborne tuck, hero landing)
function superJump(k, x0, x1, h = 520) { const pose = track([[0, K.crouch], [.14, K.crouch], [.2, K.launch], [.38, K.tuck], [.72, K.tuck], [.82, K.launch], [.9, K.heroLand], [1, K.heroLand]], k);
  const a = cl((k - .18) / (.88 - .18)); return { pose, x: lerp(x0, x1, sm(a)), y: -Math.sin(Math.PI * a) * h * (k > .18 && k < .88 ? 1 : 0) }; }
// effects for powers
function afterimages(fn, t, n = 5, gap = .035, col = '120,200,255') { for (let i = n; i >= 1; i--) fn(t - i * gap, .5 * (1 - i / (n + 1)), `rgba(${col},.9)`); }
function aura(x, y, s, t, a = 1, col = '255,200,90') { if (a <= 0) return; g.save(); g.globalCompositeOperation = 'lighter'; const ag = g.createRadialGradient(x, y - 95 * s, 10, x, y - 95 * s, 150 * s); ag.addColorStop(0, `rgba(${col},${.45 * a})`); ag.addColorStop(1, `rgba(${col},0)`); g.fillStyle = ag; g.beginPath(); g.ellipse(x, y - 95 * s, 110 * s, 170 * s, 0, 0, 7); g.fill();
  for (let i = 0; i < 40; i++) { const ph = (t * 1.3 + rnd(i)) % 1, px = x + (rnd(i + 3) - .5) * 120 * s * (1 - ph * .5), py = y - ph * 260 * s; g.globalAlpha = a * (1 - ph) * .8; g.fillStyle = `rgb(${col})`; g.beginPath(); g.ellipse(px, py, 3 * s, 10 * s * (1 - ph) + 2, 0, 0, 7); g.fill(); } g.restore(); }
function charge(x, y, k, col = '255,220,140', n = 30) { if (k <= 0 || k >= 1) return; g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < n; i++) { const an = rnd(i) * 6.28, r = (1 - ((k * 1.6 + rnd(i + 2)) % 1)) * 420; g.globalAlpha = .7 * (1 - r / 420); g.strokeStyle = `rgb(${col})`; g.lineWidth = 3; g.beginPath(); g.moveTo(x + Math.cos(an) * r, y + Math.sin(an) * r); g.lineTo(x + Math.cos(an) * (r + 40), y + Math.sin(an) * (r + 40)); g.stroke(); } g.restore(); }
function crater(x, y, k, s = 1) { if (k < 0 || k > 1.5) return; shock(x, y, k / .8, '255,230,180', 600 * s); g.save(); g.globalAlpha = cl(1.5 - k); g.fillStyle = 'rgba(0,0,0,.55)'; g.beginPath(); g.ellipse(x, y + 4, 150 * s * eout(cl(k * 4)), 18 * s, 0, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,220,170,.6)'; g.lineWidth = 3; for (let i = 0; i < 7; i++) { const dx = (i - 3) * 40 * s; g.beginPath(); g.moveTo(x + dx * .3, y); g.lineTo(x + dx * eout(cl(k * 3)) * 1.4, y + 6 + rnd(i) * 10); g.stroke(); } g.restore();
  for (let i = 0; i < 16; i++) { const an = Math.PI + rnd(i + 9) * Math.PI, sp = 200 + rnd(i) * 500, kk = cl(k); const px = x + Math.cos(an) * sp * kk, py = y + Math.sin(an) * sp * kk * .8 + 900 * kk * kk; if (py > y + 10) continue; g.save(); g.globalAlpha = 1 - kk; g.fillStyle = '#d8cbb8'; g.fillRect(px, py, 7 + rnd(i) * 8, 6 + rnd(i + 1) * 6); g.restore(); } for (let i = 0; i < 2; i++) dustPuff(x + (i ? 1 : -1) * 40, y, k / 1.2, 3 * s); }
