CAPY = 300; GY5 = 1350;
const S = 2.1, RU = 110, RI = 64, uR = RU / S, uI = RI / S;
const NEON = '#3fe0ff', GLD = '#ffcf5a', SCOL = '#ffe39a', SGLOW = 'rgba(255,190,60,.95)';
const vt = (i, s) => ST[i] + VOFF + s;
const mix2 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k)];
function hexL(a, b, k) { const h = c => parseInt(c.slice(1), 16), p = h(a), q = h(b), m = (x, y) => Math.round(lerp(x, y, cl(k))); return `rgb(${m(p >> 16 & 255, q >> 16 & 255)},${m(p >> 8 & 255, q >> 8 & 255)},${m(p & 255, q & 255)})`; }
function sprite(w, h, fn) { const c2 = document.createElement('canvas'); c2.width = w; c2.height = h; fn(c2.getContext('2d'), w, h); return c2; }
const cloudSp = (top, bot) => sprite(500, 250, (x, w, h) => { for (let i = 0; i < 70; i++) { const u = rnd(i * 3 + 1), cx = 70 + u * 360, H0 = Math.sin(u * Math.PI), cy = 165 - rnd(i * 5 + 2) * 95 * H0 + (rnd(i) - .5) * 10, r = 26 + rnd(i * 7) * 34 * (.5 + .5 * H0); const rg = x.createRadialGradient(cx, cy, 0, cx, cy, r); rg.addColorStop(0, 'rgba(255,255,255,.55)'); rg.addColorStop(.55, 'rgba(255,255,255,.28)'); rg.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = rg; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); } x.globalCompositeOperation = 'source-atop'; const q = x.createLinearGradient(0, 50, 0, 215); q.addColorStop(0, top); q.addColorStop(1, bot); x.fillStyle = q; x.fillRect(0, 0, w, h); });
const CL_N = cloudSp('#5a74b4', '#121a3a'), CL_G = cloudSp('#ffdcae', '#b0566a');
function sunO(x, y, r, a = 1, t = 0) { if (a <= 0) return; g.save(); g.globalAlpha = a; const sg = g.createRadialGradient(x, y, r * .4, x, y, r * 6); sg.addColorStop(0, 'rgba(255,190,100,.75)'); sg.addColorStop(.25, 'rgba(255,150,80,.32)'); sg.addColorStop(1, 'rgba(255,130,80,0)'); g.fillStyle = sg; g.fillRect(x - r * 6, y - r * 6, r * 12, r * 12); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 14; i++) { const an = i / 14 * 6.2832 + t * .06; g.fillStyle = 'rgba(255,180,90,.055)'; g.beginPath(); g.moveTo(x, y); g.arc(x, y, r * 9, an, an + .1); g.fill(); } g.globalCompositeOperation = 'source-over'; const q = g.createLinearGradient(x, y - r, x, y + r); q.addColorStop(0, '#ffc266'); q.addColorStop(1, '#f0603e'); g.fillStyle = q; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.restore(); }
const SMB = document.createElement('canvas'); SMB.width = 135; SMB.height = 240; const sb = SMB.getContext('2d'); sb.imageSmoothingQuality = 'high';
function bloomCheap(a = .3) { sb.globalCompositeOperation = 'copy'; sb.drawImage(c, 0, 0, 135, 240); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'screen'; g.globalAlpha = a; g.drawImage(SMB, 0, 0, W, H); g.restore(); }
function invertFrame(t, at, dur = .07) { const k = t - at; if (k < 0 || k > dur) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'difference'; g.fillStyle = '#fff'; g.fillRect(0, 0, W, H); g.restore(); }
function glowDot(x, y, r, col, a = 1) { if (a <= 0) return; g.save(); g.globalCompositeOperation = 'lighter'; const q = g.createRadialGradient(x, y, 1, x, y, r); q.addColorStop(0, `rgba(${col},${a})`); q.addColorStop(1, `rgba(${col},0)`); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
function vgrad(stops, y0 = 0, y1 = H) { const q = g.createLinearGradient(0, y0, 0, y1); stops.forEach(([o, c]) => q.addColorStop(o, c)); g.fillStyle = q; g.fillRect(-W, -H, W * 3, H * 3); }

// ---------- key times ----------
const HARDW = vt(0, .98), ROCKW = vt(1, .1), COMM1 = vt(1, 1.34);
const F10 = vt(2, 1.8), F20 = vt(2, 2.74), F30 = vt(2, 3.38), CHEERW = vt(3, .3);
const ONEST = vt(4, 2.1), FALLT = vt(4, 2.86), LANDT = vt(4, 3.25), MOREST = vt(4, 4.0);
const LAUGHW = vt(5, 1.7), KEEPW = vt(5, 2.32), CARBY = vt(5, .55);
const DINGW = vt(6, 1.2), FLIPW = vt(6, 1.68), DOORW = vt(6, 1.95);
const BTNW = vt(7, 0), B51W = vt(7, 1.0), DARKW = ST[7] + VO[7] + .15, FEETW = ST[8] - .05;
const ARRW = ST[9] - .12, PASTW = vt(9, .95), EDGEW = vt(9, 2.1), BUILDW = vt(10, 1.1);
const L60 = vt(11, 0), L80 = vt(11, .9), L100 = vt(11, 1.75);
const DOWNW = ST[12] - .1, STARTW = vt(12, 2.14), STEP1W = vt(12, 2.95);
const LASTW = vt(13, .5), DONTW = vt(13, 1.9), WHICH2 = vt(14, 0), COMM2 = vt(14, 1.44), END = ST[14] + VO[14] + .35;

// ---------- stair climbing (true foot planting on every step) ----------
// n = continuous step position; returns {pose (facing right), B: body height in steps}. up=-1 -> walking down.
function climb(n, k = 0, up = 1) {
  const i = Math.floor(n), f = n - i, B = up > 0 ? i + sm((f - .35) / .65) : i + sm(f / .62);
  const hip = [4 + 6 * k, -76 - 1.5 * Math.sin(f * Math.PI)], lean = up > 0 ? .17 + .2 * k : .04;
  const N0 = [hip[0] + Math.sin(lean) * 68, hip[1] - Math.cos(lean) * 68], h = [N0[0] + Math.sin(lean * .7) * 22 + 1, N0[1] - Math.cos(lean * .7) * 22 + Math.cos(f * 6.283) * .8];
  const foot = p => { const j = p + 2 * Math.floor((n + .5 - p) / 2), u = (n - (j + .45)) / 1.05; let X = j, Y = j, lift = 0; if (u > 0) { X = j + 2 * sm(u); Y = j + 2 * (up > 0 ? sm(u * 1.35) : sm(u * 1.35 - .35)); lift = Math.sin(Math.PI * cl(u)) * (9 + 14 * k); }
    return [(X - n) * uR, -up * (Y - B) * uI - lift]; };
  const a = foot(0), b = foot(1), L = ik2(hip[0], hip[1], a[0], a[1], LTH, LSH, 1), R = ik2(hip[0], hip[1], b[0], b[1], LTH, LSH, 1);
  const s = Math.cos((n - 1.5) * Math.PI), sw = lerp(.5, 1.0, k), bd = lerp(.55, 1.7, k), sh = [N0[0] - 1, N0[1] + 5];
  const aL = arm2(sh[0], sh[1], -s * sw + lean * .5, bd), aR = arm2(sh[0], sh[1], s * sw + lean * .5, bd);
  return { pose: { h, n: N0, hip, lk: L.j, lf: L.e, rk: R.j, rf: R.e, le: aL.e, lh: aL.h, re: aR.e, rh: aR.h }, B }; }
const SX = n => n * RU, SY = n => -n * RI;
// stairs a..b-1: tread j spans SX(j)±RU/2 at height SY(j)
function stairs(a, b, { lit = () => 0, top = 'rgba(210,225,255,.85)', body0 = '#1a2036', body1 = '#070910', thick = 150, num = null } = {}) {
  g.save(); g.beginPath(); g.moveTo(SX(a) - RU / 2, SY(a) + RI);
  for (let j = a; j < b; j++) { g.lineTo(SX(j) - RU / 2, SY(j)); g.lineTo(SX(j) + RU / 2, SY(j)); }
  g.lineTo(SX(b) - RU / 2, SY(b) + thick + RI); g.lineTo(SX(a) - RU / 2, SY(a) + thick + RI * 1.4); g.closePath();
  const q = g.createLinearGradient(SX((a + b) / 2), SY((a + b) / 2), SX((a + b) / 2) + 90, SY((a + b) / 2) + 170); q.addColorStop(0, body0); q.addColorStop(1, body1); g.fillStyle = q; g.fill();
  for (let j = a; j < b; j++) { g.fillStyle = 'rgba(255,255,255,.05)'; g.fillRect(SX(j) - RU / 2, SY(j), RU, 12); }
  g.lineJoin = 'round'; g.strokeStyle = top; g.lineWidth = 5; g.shadowColor = '#9fc0ff'; g.shadowBlur = 16; g.beginPath(); g.moveTo(SX(a) - RU / 2, SY(a) + RI); for (let j = a; j < b; j++) { g.lineTo(SX(j) - RU / 2, SY(j)); g.lineTo(SX(j) + RU / 2, SY(j)); } g.stroke(); g.shadowBlur = 0;
  for (let j = a; j < b; j++) { const v = lit(j); if (v > .01) { g.save(); g.globalCompositeOperation = 'lighter'; g.strokeStyle = `rgba(255,214,130,${v})`; g.lineWidth = 9; g.shadowColor = '#ffb040'; g.shadowBlur = 30; g.beginPath(); g.moveTo(SX(j) - RU / 2 + 5, SY(j)); g.lineTo(SX(j) + RU / 2 - 5, SY(j)); g.stroke(); g.restore(); glowDot(SX(j), SY(j), 110, '255,180,80', .4 * v); }
    if (num) { const tx = num(j); if (tx) { g.font = '900 34px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = v > .05 ? '#ffe2a0' : 'rgba(190,205,240,.6)'; g.fillText(tx, SX(j), SY(j) + 36); } } }
  g.restore(); }
// one floating golden step that assembles itself; k 0..1
function slab(j, k, num, hot = 0) { if (k <= 0) return; const x = SX(j), y = SY(j), w = RU + 4, h = 46;
  if (k < 1) { g.save(); for (let i = 0; i < 12; i++) { const e = eout(cl(k * 1.15 - rnd(i + j) * .15)), an = rnd(i * 7 + j * 3) * 6.28, R = 170 + rnd(i + j * 5) * 260; const tx = x - w / 2 + (i % 6 + .5) * w / 6, ty = y + (i < 6 ? 12 : 34); const px = lerp(tx + Math.cos(an) * R, tx, e), py = lerp(ty + Math.sin(an) * R, ty, e); g.save(); g.translate(px, py); g.rotate((1 - e) * (4 + an)); g.globalAlpha = cl(k * 4); g.fillStyle = '#ffe2a0'; g.shadowColor = '#ffa830'; g.shadowBlur = 14; g.fillRect(-w / 12, -11, w / 6 - 1, 22); g.restore(); } g.restore(); return; }
  g.save(); const q = g.createLinearGradient(0, y, 0, y + h); q.addColorStop(0, '#6a4a1a'); q.addColorStop(1, '#1c1208'); g.fillStyle = q; rrect(x - w / 2, y, w, h, 6); g.fill(); g.strokeStyle = '#ffd27a'; g.lineWidth = 3; g.shadowColor = '#ffa830'; g.shadowBlur = 18; g.stroke(); g.lineWidth = 7; g.strokeStyle = '#fff0c8'; g.beginPath(); g.moveTo(x - w / 2 + 4, y + 1); g.lineTo(x + w / 2 - 4, y + 1); g.stroke(); g.shadowBlur = 0;
  if (num) { g.font = '900 28px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#ffe7b0'; g.fillText(num, x, y + 26); } g.restore(); if (hot > 0) glowDot(x, y, 190, '255,200,110', .6 * hot); }

// ---------- characters ----------
const CALMP = { ...P.stand, le: [-14, -114], re: [16, -114], lh: [-8, -82], rh: [10, -82] };
const FLYBACK = { h: [-46, -150], n: [-34, -130], hip: [0, -84], le: [-6, -168], re: [24, -156], lh: [14, -196], rh: [46, -186], lk: [22, -44], rk: [34, -54], lf: [30, -8], rf: [56, -24] };
const LOOKUP = { ...CALMP, h: [-5, -173], n: [0, -150] };
const LAUGH = { h: [-10, -168], n: [-6, -148], hip: [2, -82], le: [-32, -118], re: [24, -112], lh: [2, -98], rh: [6, -92], lk: [-12, -41], rk: [13, -41], lf: [-19, 0], rf: [19, 0] };
const PTDOWN = { ...LAUGH, re: [34, -134], rh: [66, -112] };
const SHOW = { h: [0, -174], n: [0, -152], hip: [0, -84], le: [-34, -140], re: [34, -140], lh: [-62, -172], rh: [62, -172], lk: [-13, -42], rk: [13, -42], lf: [-22, 0], rf: [22, 0] };
const COOL = { h: [2, -173], n: [0, -151], hip: [0, -83], le: [-26, -122], re: [26, -122], lh: [12, -116], rh: [-12, -124], lk: [-12, -41], rk: [14, -41], lf: [-20, 0], rf: [22, 0] };
const PANIC = { h: [0, -168], n: [0, -148], hip: [0, -82], le: [-34, -146], re: [34, -146], lh: [-18, -184], rh: [18, -184], lk: [-13, -41], rk: [13, -41], lf: [-20, 0], rf: [20, 0] };
const SLUMP = { h: [12, -152], n: [6, -134], hip: [-2, -78], le: [-8, -104], re: [12, -102], lh: [2, -70], rh: [20, -68], lk: [6, -40], rk: [10, -40], lf: [-10, 0], rf: [12, 0] };
const SITB = { h: [-4, -112], n: [-6, -90], hip: [-14, -24], le: [-34, -58], re: [18, -66], lh: [-44, -24], rh: [30, -34], lk: [22, -46], rk: [30, -40], lf: [44, -4], rf: [52, 0] };
function crownAt(x, y, sc, rot, a = 1) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); g.rotate(rot); g.scale(sc, sc); g.fillStyle = '#ffd24a'; g.strokeStyle = '#fff2c0'; g.lineWidth = 1.6; g.lineJoin = 'round'; g.shadowColor = '#ffae20'; g.shadowBlur = 20; g.beginPath(); g.moveTo(-17, 0); g.lineTo(-20, -20); g.lineTo(-9, -10); g.lineTo(0, -25); g.lineTo(9, -10); g.lineTo(20, -20); g.lineTo(17, 0); g.closePath(); g.fill(); g.shadowBlur = 0; g.stroke(); g.fillStyle = '#fff'; for (const [a2, b2] of [[-20, -21], [0, -26], [20, -21]]) { g.beginPath(); g.arc(a2, b2, 2.6, 0, 7); g.fill(); } g.fillStyle = '#c07a10'; g.fillRect(-15, -5, 30, 2.4); g.restore(); }
// SHORTCUT: gold line figure, spiky hair, crown + bow tie. o.crown 1 on / 0 off, o.scarf 0..1, o.pale 0..1
function shorty(x, y, s, p, t, o = {}) { const fl = (o.face ?? 0) < -.3 ? -1 : 1, crown = o.crown ?? 1; const pale = o.pale || 0;
  fig3(x, y, s, p, { color: hexL('#ffe39a', '#c9cbd8', pale), glow: pale > .5 ? 'rgba(170,180,210,.6)' : SGLOW, hair: crown > 0 ? null : 'spike', mood: o.mood || 'happy', face: o.face ?? 0, look: o.look, blink: o.blink ?? ((t + .7) % 2.9 < .1), alpha: o.alpha ?? 1, shadow: o.shadow, talk: o.talk, tear: o.tear, t, dim: o.dim, accent: o.scarf > .5 ? '#ff3b2f' : null, wind: o.wind || .3 });
  g.save(); g.globalAlpha *= o.alpha ?? 1;
  if (crown > 0) crownAt(x + p.h[0] * fl * s + (o.cx || 0), y + (p.h[1] - 18) * s + (o.cy || 0), s * 1.02, (o.crot || 0) + (p.h[0] - p.n[0]) * fl * .012);
  if (!(o.scarf > .5) && !o.nobow) { const nx = x + p.n[0] * fl * s, ny = y + (p.n[1] + 2) * s; g.translate(nx, ny); g.scale(s, s); g.fillStyle = pale > .5 ? '#8d8fa0' : '#ffb21e'; g.shadowColor = '#ffae20'; g.shadowBlur = 10; g.beginPath(); g.moveTo(0, 0); g.lineTo(-12, -7); g.lineTo(-12, 7); g.closePath(); g.moveTo(0, 0); g.lineTo(12, -7); g.lineTo(12, 7); g.closePath(); g.fill(); g.beginPath(); g.arc(0, 0, 3, 0, 7); g.fill(); }
  g.restore(); }
function hero(x, y, s, p, t, o = {}) { fig3(x, y, s, p, { mood: o.mood || 'determined', face: o.face ?? 1, look: o.look, hair: 'tuft', accent: '#ff3b2f', wind: o.wind ?? .5, t, shadow: o.shadow ?? false, blink: o.blink ?? ((t % 3.3) < .1), alpha: o.alpha ?? 1, tear: 0, reflect: o.reflect });
  if (o.sweat) { const fl = (o.face ?? 1) < -.3 ? -1 : 1, hx = x + p.h[0] * fl * s, hy = y + p.h[1] * s; g.save(); g.fillStyle = '#8fd4ff'; g.shadowColor = '#4ab0ff'; g.shadowBlur = 8; for (let i = 0; i < 5; i++) { const u = (t * 1.3 + i * .21) % 1; g.globalAlpha = o.sweat * (1 - u); g.beginPath(); g.ellipse(hx - fl * (26 + u * 46 + i * 5) * s / 2, hy - (34 - i * 7) * s / 2 + (u * u * 90 - u * 40) * s / 2, 3.2 * s / 2, 5.4 * s / 2, .5 * fl, 0, 7); g.fill(); } g.restore(); } }
function person(x, y, s, t, i, o = {}) { const cols = ['#8a8ea0', '#7d86a0', '#9a94a4', '#80909a']; const jump = o.jump ? Math.abs(Math.sin(t * (6 + rnd(i)) + i * 1.7)) * 26 : 0; let p = o.pose || mix(idle2(t * 1.5 + i), P.win, .85 + .15 * Math.sin(t * 9 + i)); fig3(x, y - jump * s, s, p, { color: cols[i % 4], glow: 'rgba(140,160,210,.5)', mood: o.mood || 'happy', face: o.face ?? 0, hair: ['long', 'tuft', 'bun', 'spike'][i % 4], shadow: false, t, blink: ((t + rnd(i) * 3) % 3) < .1 }); }

// ---------- elevator ----------
function panel(x, y, w, h, txt, col, { flip = 1, a = 1, size = 0 } = {}) { g.save(); g.globalAlpha *= a; g.translate(x, y); rrect(-w / 2, -h / 2, w, h, 14); g.fillStyle = '#05070d'; g.shadowColor = col; g.shadowBlur = 24; g.fill(); g.shadowBlur = 0; const q = g.createLinearGradient(-w / 2, -h / 2, w / 2, h / 2); q.addColorStop(0, '#ffe9a8'); q.addColorStop(.5, '#a8751a'); q.addColorStop(1, '#ffdf80'); g.strokeStyle = q; g.lineWidth = 7; g.stroke();
  g.save(); rrect(-w / 2 + 6, -h / 2 + 6, w - 12, h - 12, 9); g.clip(); g.scale(1, Math.max(.02, flip)); let fs = size || h * .72; g.font = `900 ${fs}px Mont`; const mw = g.measureText(txt).width; if (mw > w - 40) { fs *= (w - 40) / mw; g.font = `900 ${fs}px Mont`; } g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = col; g.shadowColor = col; g.shadowBlur = 22; g.fillText(txt, 0, 4); g.restore();
  g.fillStyle = 'rgba(0,0,0,.28)'; for (let yy = -h / 2 + 8; yy < h / 2 - 6; yy += 6) g.fillRect(-w / 2 + 6, yy, w - 12, 2); g.restore(); }
// front view car: x centre, yb floor
function car(x, yb, w, h, t, { open = 1, disp = '1', dcol = NEON, power = 1, panelOn = 1 } = {}, inside) { const L = x - w / 2, T = yb - h; g.save();
  if (power > 0) { glowDot(x, yb - h / 2, w * 1.1, '60,200,255', .22 * power); }
  g.fillStyle = '#0a0f1c'; rrect(L - 22, T - 22, w + 44, h + 34, 16); g.fill();
  const ig = g.createLinearGradient(0, T, 0, yb); ig.addColorStop(0, hexL('#0b0e16', '#1d6f8a', power)); ig.addColorStop(.6, hexL('#080a10', '#0d3348', power)); ig.addColorStop(1, hexL('#05060a', '#0a1c2a', power)); g.fillStyle = ig; g.fillRect(L, T, w, h);
  g.strokeStyle = `rgba(255,207,90,${.25 + .5 * power})`; g.lineWidth = 3; g.beginPath(); for (const f of [.2, .5, .8]) { g.moveTo(L + w * f, T); g.lineTo(L + w * f, yb - 6); } g.stroke(); g.lineWidth = 8; g.beginPath(); g.moveTo(L, yb - h * .36); g.lineTo(L + w, yb - h * .36); g.stroke();
  if (power > 0) { g.save(); g.globalAlpha = power; g.fillStyle = '#eafcff'; g.shadowColor = NEON; g.shadowBlur = 40; g.fillRect(L + w * .15, T + 8, w * .7, 9); g.restore(); }
  g.save(); g.beginPath(); g.rect(L, T - 400, w, h + 400); g.clip(); if (open > .02 && inside) inside();
  // art-deco doors
  if (open < .98) { const s2 = open * w / 2; for (const sd of [-1, 1]) { g.save(); g.beginPath(); g.rect(sd < 0 ? L : x, T, w / 2, h); g.clip(); g.translate(sd * s2, 0); const x0 = sd < 0 ? L : x; const dg = g.createLinearGradient(x0, 0, x0 + w / 2, 0); dg.addColorStop(0, '#27314a'); dg.addColorStop(.5, '#4a5a80'); dg.addColorStop(1, '#1c2438'); g.fillStyle = dg; g.fillRect(x0, T, w / 2, h); g.strokeStyle = 'rgba(255,207,90,.85)'; g.lineWidth = 5; for (let i = 0; i < 5; i++) { const o2 = i * h * .16; g.beginPath(); g.moveTo(x, T + o2 + h * .1); g.lineTo(x + sd * w / 2, T + o2 + h * .26); g.stroke(); } g.lineWidth = 4; g.strokeRect(x0 + 3, T + 3, w / 2 - 6, h - 6); g.restore(); } }
  g.restore();
  // frame: gold + neon tubes
  const fg2 = g.createLinearGradient(L, T, L + w, yb); fg2.addColorStop(0, '#ffe9a8'); fg2.addColorStop(.35, '#9a6a18'); fg2.addColorStop(.6, '#ffdc78'); fg2.addColorStop(1, '#8a5a10'); g.strokeStyle = fg2; g.lineWidth = 16; rrect(L - 10, T - 10, w + 20, h + 16, 12); g.stroke();
  if (power > 0) { g.globalAlpha = power; g.globalCompositeOperation = 'lighter'; g.strokeStyle = NEON; g.lineWidth = 6; g.shadowColor = NEON; g.shadowBlur = 34; rrect(L - 26, T - 26, w + 52, h + 42, 20); g.stroke(); g.globalCompositeOperation = 'source-over'; g.shadowBlur = 0; g.globalAlpha = 1; }
  if (panelOn) panel(x, T - 68, w * .56, 84, disp, dcol);
  g.restore(); }
// full-frame ride: inside the glass car looking at SHORTCUT, floors rushing past behind him
function ride(t, { F = 1, sp = 1, power = 1, brick = 0, disp = '', dcol = NEON, flip = 1 } = {}) {
  vgrad([[0, '#04060d'], [1, '#080c18']]); const X0 = 120, X1 = 960, T = 640, B = 1400, BH = 620;
  g.save(); g.beginPath(); g.rect(X0, T, X1 - X0, B - T); g.clip();
  const off = (F * BH) % BH, fi = Math.floor(F);
  for (let q = -1; q < 3; q++) { const y = T - BH + q * BH + off, num = fi - q + 1; const wg = g.createLinearGradient(0, y, 0, y + BH); wg.addColorStop(0, '#0d1730'); wg.addColorStop(.5, '#152648'); wg.addColorStop(1, '#0b1226'); g.fillStyle = wg; g.fillRect(X0, y, X1 - X0, BH);
    g.fillStyle = '#05080f'; g.fillRect(X0, y + BH - 60, X1 - X0, 60); g.save(); g.globalAlpha = power; g.fillStyle = '#9ff0ff'; g.shadowColor = NEON; g.shadowBlur = 30; g.fillRect(X0, y + BH - 66, X1 - X0, 8); g.fillStyle = '#ffd27a'; g.shadowColor = '#ffb030'; g.fillRect(X0, y + BH - 6, X1 - X0, 5); g.restore();
    if (sp < .8 && num > 0) { g.font = '900 150px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = `rgba(120,200,255,${.22 * power})`; g.fillText(num, 240, y + BH / 2); g.fillText(num, 840, y + BH / 2); } }
  if (sp > .15) { g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 46; i++) { const x = X0 + rnd(i) * (X1 - X0), ln = (120 + rnd(i + 2) * 380) * sp, y = T - 400 + ((rnd(i + 4) * 1600 + t * 3600 * sp) % 1600); const sg = g.createLinearGradient(0, y, 0, y + ln); const cc = i % 3 ? '90,220,255' : '255,205,100'; sg.addColorStop(0, `rgba(${cc},0)`); sg.addColorStop(1, `rgba(${cc},${.55 * sp})`); g.fillStyle = sg; g.fillRect(x, y, 3 + rnd(i + 6) * 4, ln); } g.restore(); }
  if (brick > 0) { // the back doors open onto a wall
    const w2 = (X1 - X0) / 2 * brick; g.save(); g.beginPath(); g.rect(540 - w2, T, 2 * w2, B - T); g.clip(); g.fillStyle = hexL('#0c0a0c', '#3a2a2c', .35 + .65 * power); g.fillRect(X0, T, X1 - X0, B - T);
    for (let r = 0; r < 13; r++) for (let q = -1; q < 8; q++) { const bx2 = X0 + q * 124 + (r % 2) * 62, by = T + r * 60; const v = .3 + rnd(r * 9 + q) * .25; g.fillStyle = `rgba(${150 * v + 40 * power},${84 * v + 20 * power},${74 * v + 20 * power},1)`; g.fillRect(bx2 + 3, by + 3, 118, 54); }
    const sh = g.createRadialGradient(540, 960, 120, 540, 960, 560); sh.addColorStop(0, 'rgba(0,0,0,0)'); sh.addColorStop(1, 'rgba(0,0,0,.75)'); g.fillStyle = sh; g.fillRect(X0, T, X1 - X0, B - T); g.restore();
    for (const sd of [-1, 1]) { g.save(); const ex = 540 + sd * w2; g.fillStyle = '#33405e'; g.fillRect(sd > 0 ? ex : X0, T, sd > 0 ? X1 - ex : ex - X0, B - T); g.strokeStyle = 'rgba(255,207,90,.9)'; g.lineWidth = 7; g.beginPath(); g.moveTo(ex, T); g.lineTo(ex, B); g.stroke(); g.restore(); } }
  g.restore();
  // car shell
  g.save(); const gold = g.createLinearGradient(X0, T, X1, B); gold.addColorStop(0, '#ffe9a8'); gold.addColorStop(.3, '#8f6216'); gold.addColorStop(.6, '#ffdc78'); gold.addColorStop(1, '#7a5010');
  g.fillStyle = '#0a0e1a'; g.beginPath(); g.moveTo(X0, B); g.lineTo(X1, B); g.lineTo(1160, 1540); g.lineTo(-80, 1540); g.fill(); g.strokeStyle = `rgba(120,230,255,${.35 * power})`; g.lineWidth = 3; for (let i = 0; i <= 8; i++) { const u = i / 8; g.beginPath(); g.moveTo(lerp(X0, X1, u), B); g.lineTo(lerp(-80, 1160, u), 1540); g.stroke(); }
  g.fillStyle = '#0a0e18'; g.fillRect(-200, T - 700, 200 + X0, 1900); g.fillRect(X1, T - 700, 320, 1900); g.fillRect(-200, T - 760, 1480, 760);
  g.strokeStyle = gold; g.lineWidth = 18; g.strokeRect(X0, T, X1 - X0, B - T); g.lineWidth = 10; g.beginPath(); g.moveTo(X0, 1130); g.lineTo(X1, 1130); g.stroke();
  if (power > 0) { g.globalAlpha = power; g.globalCompositeOperation = 'lighter'; g.strokeStyle = NEON; g.lineWidth = 7; g.shadowColor = NEON; g.shadowBlur = 36; g.strokeRect(X0 - 24, T - 24, X1 - X0 + 48, B - T + 48); g.fillStyle = '#dffaff'; g.fillRect(300, T + 14, 480, 10); g.restore(); g.save(); beam(540, T + 20, 460, 900, 760, '120,225,255', .16 * power); }
  g.restore();
  g.save(); g.fillStyle = 'rgba(0,0,0,.45)'; g.beginPath(); g.ellipse(540, 1470, 190, 26, 0, 0, 7); g.fill(); g.restore();
  panel(540, T + 74, 420, 104, disp, dcol, { flip }); }
