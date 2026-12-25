// reel_56 — "PICK YOUR JOB. ONLY ONE REACHES THE TOP." 12 job stickmen climb one dark mountain; gates LAZY / FEAR / EXCUSES / 3 AM / START MONDAY / STORM
// knock them off one by one; the FARMER (red scarf) just keeps walking, plants a seed on the summit. Interactive: comment your job.
// ---------- key times ----------
const PICK = wd(0, 0), ONLY = wd(0, 3), TOPW = wd(0, 7), COMM1 = wd(1, 0), TWELVE = wd(2, 0), MOUNT = wd(2, 3), SHORT = wd(2, 5);
const G1 = wd(3, 2), CHEF = wd(3, 5), DRIVER = wd(3, 9), G2 = wd(4, 2), LOOKS = wd(4, 5), FREEZE = wd(4, 8), NURSE = wd(4, 11);
const G3 = wd(5, 2), BLAME = wd(5, 5), LATE = wd(5, 11), G4 = wd(6, 0), PHONEW = wd(6, 3), PROG = wd(6, 8), STUD = wd(6, 12);
const G5 = wd(7, 2), DOC = wd(7, 5), SOLD = wd(7, 8), MONW = wd(7, 10), STORM = wd(8, 2), BUILD = wd(8, 5), NEVERL = wd(8, 9);
const ONEL = wd(9, 0), FARM = wd(9, 3), NOBODY = wd(9, 4), FAST = wd(10, 2), SMART = wd(10, 5), KEPT = wd(10, 8);
const NEVERJ = wd(11, 2), JOBW = wd(11, 4), STOPW = wd(12, 3), WHAT2 = wd(13, 1), COMM2 = wd(13, 4), END = lend(13) + .35;
const TW = ST[2] - .3;                 // they start walking
const SUMMIT = ST[11] - .9;            // farmer reaches the plateau
const TH = .36, CS = Math.cos(TH), SN = Math.sin(TH), V = 112;
function UC(t) { const d = t - TW; return d <= 0 ? 0 : d < .8 ? V * d * d / 1.6 : V * (d - .4); }
const US = UC(SUMMIT);
function P0(u) { return u <= US ? [u * CS, -u * SN] : [US * CS + (u - US), -US * SN]; }
// ---------- runners (front -> back) ----------
const R = [
  { n: 'SOLDIER', hair: 'spike', f: SOLD + .05, ty: 'monday' },
  { n: 'DOCTOR', hair: 'tuft', f: DOC, ty: 'monday' },
  { n: 'ENGINEER', hair: 'spike', f: BLAME, ty: 'blame' },
  { n: 'CHEF', hair: 'tuft', f: CHEF, ty: 'sit' },
  { n: 'PROGRAMMER', hair: 'tuft', f: PROG - .1, ty: 'phone' },
  { n: 'NURSE', hair: 'long', f: NURSE, ty: 'back' },
  { n: 'DRIVER', hair: 'spike', f: DRIVER, ty: 'nap' },
  { n: 'TEACHER', hair: 'bun', f: LATE - .1, ty: 'late' },
  { n: 'ARTIST', hair: 'long', f: LOOKS, ty: 'freeze' },
  { n: 'STUDENT', hair: 'tuft', f: STUD - .1, ty: 'phone' },
  { n: 'BUILDER', hair: 'spike', f: BUILD - .2, ty: 'shelter' },
  { n: 'FARMER', hair: null, f: 1e9, ty: 'win' },
];
const NR = R.length, FI = 11;
const EV = [...new Set(R.map(r => r.f).filter(f => f < 1e8))].sort((a, b) => a - b);
function spacing(n) { return n <= 1 ? 0 : Math.min(190, 1000 / (n - 1)); }
function cfgAt(tt) { const act = R.map((r, i) => i).filter(i => R[i].f > tt); const n = act.length, D = spacing(n), o = {}; act.forEach((i, j) => o[i] = ((n - 1) / 2 - j) * D); return o; }
const CFG0 = cfgAt(-1), CFGS = EV.map(e => cfgAt(e + .001));
function slotU(i, t) { let s = CFG0[i] ?? 0; EV.forEach((e, k) => { if (t > e && CFGS[k][i] !== undefined) s = lerp(s, CFGS[k][i], sm((t - e - .15) / 1.1)); }); return s; }
function alive(t) { return R.filter(r => r.f > t).length; }
// runner state
function runner(i, t) { const r = R[i]; let u, k = .22, walking = t > TW, fail = t > r.f, ft = t - r.f;
  if (!fail) u = UC(t) + slotU(i, t); else u = UC(r.f) + slotU(i, r.f);
  if (i === FI) u = Math.min(u, US + 70);
  if (fail && r.ty === 'back') u -= Math.max(0, ft - .35) * 70;
  if (fail && r.ty === 'freeze') u -= sm((ft - 1.9) / 1.4) * 260;
  return { u, walking: walking && !fail, ft, fail }; }

// ---------- poses ----------
const PZ = {
  sitG: { h: [8, -114], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [18, -60], lh: [34, -42], rh: [40, -40], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  sitPh: { h: [10, -112], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [26, -64], lh: [34, -42], rh: [32, -88], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  sitWave: { h: [6, -114], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [24, -110], lh: [34, -42], rh: [36, -140], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  lieG: { h: [-150, -24], n: [-128, -24], hip: [-60, -20], le: [-100, -42], re: [-96, -8], lh: [-118, -48], rh: [-66, -6], lk: [-20, -26], rk: [-20, -14], lf: [22, -22], rf: [24, -10] },
  look: { h: [12, -160], n: [4, -146], hip: [0, -82], le: [-22, -112], re: [22, -114], lh: [-28, -78], rh: [26, -80], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  blame: { h: [8, -168], n: [4, -148], hip: [0, -82], le: [-30, -120], re: [34, -124], lh: [-26, -96], rh: [76, -104], lk: [-12, -41], rk: [12, -41], lf: [-20, 0], rf: [20, 0] },
  hammer: { h: [14, -150], n: [8, -130], hip: [-2, -62], le: [26, -112], re: [30, -150], lh: [40, -88], rh: [44, -176], lk: [22, -38], rk: [-14, -30], lf: [30, 0], rf: [-26, 0] },
  hammer2: { h: [16, -146], n: [10, -126], hip: [-2, -62], le: [34, -100], re: [46, -98], lh: [44, -80], rh: [76, -66], lk: [22, -38], rk: [-14, -30], lf: [30, 0], rf: [-26, 0] },
  kneel: { h: [30, -120], n: [20, -100], hip: [-6, -46], le: [32, -66], re: [40, -64], lh: [56, -14], rh: [60, -10], lk: [28, -40], rk: [-32, -8], lf: [30, 0], rf: [-64, 0] },
  lean: { h: [34, -158], n: [24, -140], hip: [2, -80], le: [10, -112], re: [36, -116], lh: [-8, -92], rh: [52, -108], lk: [14, -40], rk: [-10, -40], lf: [16, 0], rf: [-22, 0] },
};
function slopeP(p, on = 1) { if (!on) return p; const o = {}; for (const k in p) { const v = p[k]; const f = (k === 'lf' || k === 'rf') ? 1 : (k === 'lk' || k === 'rk') ? .55 : 0; o[k] = [v[0], v[1] - v[0] * Math.tan(TH) * f]; } return o; }
const GOLDA = '#ffcf5a', ACC = '#efe7d2';
// ---------- accessories ----------
function accLine(pts, w, col = ACC, blur = 10) { g.save(); g.strokeStyle = col; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.shadowColor = col; g.shadowBlur = blur; g.beginPath(); pts.forEach((q, i) => i ? g.lineTo(...q) : g.moveTo(...q)); g.stroke(); g.restore(); }
function accessory(name, x, y, s, p, fc, t, col) { const fl = fc < -.3 ? -1 : 1; const J = j => [x + p[j][0] * s * fl, y + p[j][1] * s]; const [hx, hy] = J('h'), [nx, ny] = J('n'), r = 22 * s, w = 4.5 * s; const C = col || ACC;
  g.save(); g.fillStyle = C; g.strokeStyle = C; g.shadowColor = C; g.shadowBlur = 10;
  if (name === 'CHEF') { g.beginPath(); g.rect(hx - r * .7, hy - r * 1.55, r * 1.4, r * .8); g.fill(); for (let i = -1; i <= 1; i++) { g.beginPath(); g.arc(hx + i * r * .55, hy - r * 1.85, r * .55, 0, 7); g.fill(); } }
  else if (name === 'ENGINEER') { g.beginPath(); g.arc(hx, hy - r * .55, r * 1.02, Math.PI, 0); g.fill(); g.fillRect(hx - r * 1.35, hy - r * .62, r * 2.7, r * .22); g.fillStyle = '#20232e'; g.fillRect(hx - r * .12, hy - r * 1.5, r * .24, r * .9); }
  else if (name === 'FARMER') { g.beginPath(); g.ellipse(hx, hy - r * .72, r * 1.9, r * .3, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(hx, hy - r * 1.05, r * .95, r * .55, 0, Math.PI, 0); g.fill(); g.fillStyle = '#8a6a30'; g.fillRect(hx - r * .95, hy - r * 1.02, r * 1.9, r * .16); }
  else if (name === 'NURSE') { g.beginPath(); g.moveTo(hx - r * .9, hy - r * .7); g.lineTo(hx - r * .6, hy - r * 1.35); g.lineTo(hx + r * .6, hy - r * 1.35); g.lineTo(hx + r * .9, hy - r * .7); g.closePath(); g.fill(); g.fillStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.fillRect(hx - r * .1, hy - r * 1.28, r * .2, r * .5); g.fillRect(hx - r * .25, hy - r * 1.13, r * .5, r * .2); }
  else if (name === 'SOLDIER') { g.beginPath(); g.ellipse(hx - 3 * s * fl, hy - r * .8, r * 1.15, r * .45, -.15 * fl, 0, 7); g.fill(); ['lf', 'rf'].forEach(j => { const [fx, fy] = J(j); rrect(fx - 6 * s, fy - 16 * s, 18 * s, 16 * s, 3 * s); g.fill(); }); }
  else if (name === 'DOCTOR') { accLine([[nx - 8 * s, ny - 2 * s], [nx - 12 * s, ny + 22 * s], [nx, ny + 34 * s], [nx + 12 * s, ny + 22 * s], [nx + 8 * s, ny - 2 * s]], 3 * s, C); g.beginPath(); g.arc(nx, ny + 38 * s, 5 * s, 0, 7); g.fill(); }
  else if (name === 'PROGRAMMER') { const [ax, ay] = J('lh'); g.save(); g.translate(ax, ay); g.rotate(-.3 * fl); g.fillStyle = '#1a1e2c'; g.strokeStyle = C; g.lineWidth = 3 * s; rrect(-26 * s, -18 * s, 52 * s, 34 * s, 4 * s); g.fill(); g.stroke(); g.fillStyle = 'rgba(140,190,255,.9)'; g.fillRect(-20 * s, -12 * s, 40 * s, 22 * s); g.restore(); }
  else if (name === 'DRIVER') { const [ax, ay] = J('rh'); g.lineWidth = 3.6 * s; g.beginPath(); g.arc(ax + 6 * s * fl, ay - 4 * s, 15 * s, 0, 7); g.stroke(); g.beginPath(); g.moveTo(ax + 6 * s * fl - 15 * s, ay - 4 * s); g.lineTo(ax + 6 * s * fl + 15 * s, ay - 4 * s); g.moveTo(ax + 6 * s * fl, ay - 4 * s); g.lineTo(ax + 6 * s * fl, ay + 11 * s); g.stroke(); }
  else if (name === 'TEACHER') { g.lineWidth = 2.2 * s; g.strokeStyle = '#0b0b10'; g.shadowBlur = 0; const ex = 7.5 * s; [-1, 1].forEach(d => { g.beginPath(); g.arc(hx + 5 * s * fl + d * ex, hy - 2 * s, 5.5 * s, 0, 7); g.stroke(); }); const [ax, ay] = J('rh'); accLine([[ax, ay], [ax + 10 * s * fl, ay - 10 * s]], 4 * s, '#ffffff'); }
  else if (name === 'ARTIST') { const [ax, ay] = J('rh'); accLine([[ax - 8 * s * fl, ay + 10 * s], [ax + 22 * s * fl, ay - 28 * s]], 3.4 * s, C); g.fillStyle = '#7ec8ff'; g.shadowColor = '#7ec8ff'; g.beginPath(); g.ellipse(ax + 24 * s * fl, ay - 31 * s, 3.5 * s, 6 * s, .6 * fl, 0, 7); g.fill(); g.fillStyle = C; g.beginPath(); g.ellipse(hx - 2 * s * fl, hy - r * .85, r * 1.05, r * .38, -.25 * fl, 0, 7); g.fill(); }
  else if (name === 'STUDENT') { const bx0 = nx - 20 * s * fl, by0 = ny + 6 * s; g.fillStyle = '#20263a'; g.strokeStyle = C; g.lineWidth = 3 * s; rrect(bx0 - 14 * s, by0, 28 * s, 46 * s, 9 * s); g.fill(); g.stroke(); }
  else if (name === 'BUILDER') { const [ax, ay] = J('rh'); const an = Math.atan2(p.rh[1] - p.re[1], (p.rh[0] - p.re[0]) * fl); g.save(); g.translate(ax, ay); g.rotate(an); g.lineWidth = 3.6 * s; g.beginPath(); g.moveTo(-4 * s, 0); g.lineTo(26 * s, 0); g.stroke(); g.fillRect(22 * s, -9 * s, 9 * s, 18 * s); g.restore(); }
  g.restore(); }
// ---------- world ----------
function bgSky(t) { const night = 1 - sm((t - SUMMIT) / 3.2); const storm = sm((t - STORM + .6) / .8) * (1 - sm((t - SUMMIT + 1.2) / 1.5));
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.translate(0, 0);
  const old = GY5; GY5 = 1900; skyMix('night', 'dawn', 1 - night); GY5 = old;
  if (storm > 0) { g.fillStyle = `rgba(10,12,20,${.55 * storm})`; g.fillRect(0, 0, W, H); }
  stars5(t, night * (1 - storm) * .9, 140);
  const isMoon = night * (1 - storm); if (isMoon > 0) moon(830, 260 + UC(t) * .02, 46, isMoon * (t > G4 - .5 && t < G5 ? 1 : .55));
  // distant ranges (parallax) with the glowing summit
  const pan = UC(t);
  [[.05, '#0c0f1e', 1150, 380, 11], [.11, '#090b16', 1350, 300, 23]].forEach(([par, col, base, amp, sd], li) => { g.fillStyle = col; g.beginPath(); g.moveTo(-50, H); for (let x = -50; x <= W + 60; x += 60) { const xx = x + pan * par; const hgt = amp * (.5 + .5 * Math.sin(xx * .004 + sd) * Math.cos(xx * .0017 + sd * 2)) + 40 * rnd(Math.floor(xx / 60) + sd); g.lineTo(x, base - hgt + pan * par * .35); } g.lineTo(W + 60, H); g.closePath(); g.fill(); });
  // the far peak (top right) that they climb toward
  const py = 520 + pan * .03, px = 760 - pan * .01, pk = 1 - sm((t - SUMMIT + 2) / 2);
  if (pk > 0) { g.save(); g.globalAlpha = pk; g.fillStyle = '#0e1222'; g.beginPath(); g.moveTo(px - 520, py + 900); g.lineTo(px - 60, py + 60); g.lineTo(px, py); g.lineTo(px + 70, py + 70); g.lineTo(px + 600, py + 900); g.closePath(); g.fill(); g.strokeStyle = 'rgba(190,200,255,.35)'; g.lineWidth = 3; g.beginPath(); g.moveTo(px - 180, py + 320); g.lineTo(px - 60, py + 60); g.lineTo(px, py); g.lineTo(px + 70, py + 70); g.lineTo(px + 190, py + 300); g.stroke();
    glowDot(px, py - 10, 200, '255,210,120', .5 + .25 * Math.sin(t * 2)); g.fillStyle = '#ffe2a0'; g.shadowColor = '#ffcf5a'; g.shadowBlur = 30; g.beginPath(); g.arc(px, py - 4, 7, 0, 7); g.fill(); g.restore(); }
  if (night < 1) sun5(W * .5, 1500 - (1 - night) * 650, 70, 1 - night, t);
  g.restore(); }
function ground(t) { // mountain body under the path
  const u0 = UC(t) - 1600, u1 = Math.max(UC(t) + 1600, US + 900); const a = P0(u0), b = P0(u1);
  g.save(); const q = g.createLinearGradient(0, a[1] - 400, 0, a[1] + 600); g.fillStyle = '#07080f';
  g.beginPath(); g.moveTo(a[0], a[1]); for (let u = u0; u <= u1; u += 40) { const p = P0(u); g.lineTo(p[0], p[1] + Math.sin(u * .05) * 2); } g.lineTo(b[0], b[1] + 3000); g.lineTo(a[0], a[1] + 3000); g.closePath(); g.fill();
  // glowing path edge
  g.strokeStyle = 'rgba(170,185,255,.55)'; g.lineWidth = 4; g.shadowColor = 'rgba(150,170,255,.9)'; g.shadowBlur = 16; g.beginPath(); for (let u = u0; u <= u1; u += 30) { const p = P0(u); u === u0 ? g.moveTo(...p) : g.lineTo(...p); } g.stroke(); g.shadowBlur = 0;
  // strata + rocks
  for (let i = Math.floor(u0 / 90); i < u1 / 90; i++) { const p = P0(i * 90 + rnd(i) * 60); const rs = 6 + rnd(i + 3) * 14; g.fillStyle = `rgba(120,130,180,${.15 + rnd(i + 9) * .2})`; g.beginPath(); g.moveTo(p[0] - rs, p[1] + 3); g.lineTo(p[0] - rs * .3, p[1] - rs * .7); g.lineTo(p[0] + rs, p[1] + 3); g.fill();
    g.strokeStyle = 'rgba(120,130,200,.08)'; g.lineWidth = 2; g.beginPath(); g.moveTo(p[0], p[1] + 40 + rnd(i + 2) * 80); g.lineTo(p[0] + 160, p[1] + 40 + rnd(i + 2) * 80 - 50); g.stroke(); }
  g.restore(); }
function arch(u, txt, t, at, col = '#ff3b2f') { const k = t - at; if (k < 0) return; const e = backOut(cl(k / .45)), a = P0(u - 75), b = P0(u + 75), hgt = 330 * e;
  g.save(); g.globalAlpha = cl(k / .2); g.lineCap = 'round';
  [a, b].forEach(p => { g.fillStyle = '#121626'; g.strokeStyle = 'rgba(200,210,255,.6)'; g.lineWidth = 4; g.fillRect(p[0] - 14, p[1] - hgt, 28, hgt); g.strokeRect(p[0] - 14, p[1] - hgt, 28, hgt); });
  const ax = a[0], ay = a[1] - hgt, bx2 = b[0], by = b[1] - hgt; g.save(); g.translate((ax + bx2) / 2, (ay + by) / 2 - 10); g.rotate(-TH); g.fillStyle = 'rgba(8,8,14,.9)'; g.strokeStyle = col; g.shadowColor = col; g.shadowBlur = 30; g.lineWidth = 5; rrect(-130, -40, 260, 80, 14); g.fill(); g.stroke();
  g.font = `900 ${txt.length > 6 ? 36 : 46}px Mont`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = col; g.fillText(txt, 0, 2); g.restore();
  if (k < .6) dustPuff((ax + bx2) / 2, (a[1] + b[1]) / 2, k / .6, 2);
  glowDot((ax + bx2) / 2, (ay + by) / 2, 260, '255,60,50', .22 * (1 - cl((k - 1.5) / 2) * .5)); g.restore(); }
function shelter(x, y, k, t) { if (k <= 0) return; g.save(); const w = 150, h = 150 * sm(k); g.fillStyle = 'rgba(20,22,34,.92)'; g.strokeStyle = 'rgba(255,210,150,.75)'; g.lineWidth = 5; g.shadowColor = 'rgba(255,190,110,.8)'; g.shadowBlur = 16;
  g.fillRect(x - w / 2, y - h, w, h); g.strokeRect(x - w / 2, y - h, w, h); if (k > .6) { const r2 = sm((k - .6) / .4); g.beginPath(); g.moveTo(x - w / 2 - 20, y - h); g.lineTo(x, y - h - 80 * r2); g.lineTo(x + w / 2 + 20, y - h); g.closePath(); g.fill(); g.stroke(); }
  if (k > .9) { g.fillStyle = `rgba(255,200,120,${.8 * sm((k - .9) / .1)})`; g.fillRect(x + 10, y - 70, 40, 70); } g.restore(); }
function bolt(x0, y0, x1, y1, t, at, seed) { const k = t - at; if (k < 0 || k > .35) return; g.save(); g.globalAlpha = 1 - k / .35; g.strokeStyle = '#eaf2ff'; g.shadowColor = '#9cc8ff'; g.shadowBlur = 40; g.lineWidth = 8; g.beginPath(); g.moveTo(x0, y0); const n = 10; for (let i = 1; i <= n; i++) { const f = i / n; g.lineTo(lerp(x0, x1, f) + (i < n ? (rnd(seed + i) - .5) * 120 : 0), lerp(y0, y1, f)); } g.stroke(); g.lineWidth = 3; g.shadowBlur = 0; g.stroke(); g.restore(); }
function seedTree(x, y, k, t) { if (k <= 0) return; g.save(); g.globalCompositeOperation = 'lighter'; g.lineCap = 'round';
  const br = (bx, by, ang, len, d) => { if (d > 7) return; const kk = cl(k * 8 - d); if (kk <= 0) return; const ex = bx + Math.cos(ang) * len * kk, ey = by + Math.sin(ang) * len * kk; g.strokeStyle = `rgba(255,${200 + d * 6},${110 + d * 15},${.9 - d * .06})`; g.shadowColor = 'rgba(255,190,90,1)'; g.shadowBlur = 20; g.lineWidth = Math.max(1.5, 16 - d * 2.1); g.beginPath(); g.moveTo(bx, by); g.lineTo(ex, ey); g.stroke(); if (kk >= 1) { const sp = .42 + rnd(d * 13 + bx * .01) * .2; br(ex, ey, ang - sp + Math.sin(t * .8 + d) * .03, len * .74, d + 1); br(ex, ey, ang + sp + Math.sin(t * .7 + d) * .03, len * .74, d + 1); } else if (d >= 6) { } };
  br(x, y, -Math.PI / 2, 150, 0); if (k > .8) for (let i = 0; i < 40; i++) { const an = rnd(i) * 6.28, rr = 120 + rnd(i + 5) * 260; glowDot(x + Math.cos(an) * rr, y - 420 + Math.sin(an) * rr * .7, 18, '255,220,140', .5 * sm((k - .8) / .2) * (.5 + .5 * Math.sin(t * 3 + i))); }
  g.restore(); }
function label(txt, x, y, s, a, { col = '#fff', out = 0, pop = 0, gold = 0 } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); const sc = (1 + .35 * pop) * s; g.scale(sc, sc); g.font = '900 30px Mont'; const w = g.measureText(txt).width + 26;
  g.fillStyle = gold ? 'rgba(60,40,10,.85)' : 'rgba(6,8,14,.8)'; g.strokeStyle = gold ? GOLDA : out ? 'rgba(150,150,160,.6)' : 'rgba(220,230,255,.75)'; g.lineWidth = 3; rrect(-w / 2, -23, w, 46, 23); g.fill(); g.stroke();
  g.fillStyle = gold ? GOLDA : out ? '#7c8090' : col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 2);
  if (out) { g.strokeStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 10; g.lineWidth = 4; g.beginPath(); g.moveTo(-w / 2 + 6, 2); g.lineTo(-w / 2 + 6 + (w - 12) * cl(out), 2); g.stroke(); } g.restore(); }
// ---------- draw one runner ----------
const S0 = 1.0;
function drawRunner(i, t, z) { const r = R[i], st = runner(i, t), ft = st.ft; let [x, y] = P0(st.u); const onSlope = st.u <= US;
  let p, face = 1, mood = 'determined', col = undefined, sx = S0, extra = {}, phase = (t - TW) * 10.5 + i * 1.7;
  const greyK = st.fail ? sm((ft - 1.1) / .8) : 0; const aside = st.fail ? sm(ft / .5) : 0;
  if (!st.fail) { if (t < TW) { p = idle2(t + i, 1); mood = 'neutral'; } else { const k = i === FI && t > STORM ? lerp(.22, .5, sm((t - STORM) / 2)) : .22; p = gait(phase, k); if (i === FI && t > SUMMIT - .1) { const sk = sm((t - SUMMIT) / .9); p = mix(gait(phase, k * (1 - sk)), idle2(t), sk); } } }
  else { const ty = r.ty; const tr = sm(ft / .35);
    if (ty === 'sit') { p = mix(gait(phase, .22), PZ.sitG, tr); mood = 'tired'; }
    else if (ty === 'nap') { p = mix(gait(phase, .22), PZ.lieG, tr); mood = 'calm'; extra.blink = 1; }
    else if (ty === 'freeze') { p = ft < 1.9 ? tremble(PZ.look, t, 3) : mix(PZ.look, K.crouch, sm((ft - 1.9) / .3)); mood = 'shock'; extra.look = [1, 2]; }
    else if (ty === 'back') { if (ft < .35) p = mix(gait(phase, .22), idle2(t), tr); else { p = gait((t - r.f) * 9, .18); face = -1; } mood = 'sad'; }
    else if (ty === 'blame') { p = mix(gait(phase, .22), PZ.blame, tr); mood = 'angry'; extra.talk = ft < 1.6 ? t : 0; }
    else if (ty === 'late') { p = mix(gait(phase, .22), PZ.sitG, tr); mood = 'tired'; }
    else if (ty === 'phone') { p = mix(gait(phase, .22), PZ.sitPh, tr); mood = 'neutral'; extra.look = [1, -1.5]; }
    else if (ty === 'monday') { p = mix(gait(phase, .22), ft > .8 ? mix(PZ.sitG, PZ.sitWave, .5 + .5 * Math.sin(ft * 6)) : PZ.sitG, tr); mood = 'smile'; }
    else if (ty === 'shelter') { const sw = Math.sin(ft * 11); p = ft < 2.6 ? mix(gait(phase, .22), sw > 0 ? PZ.hammer : PZ.hammer2, tr) : PZ.sitG; mood = 'determined'; }
  }
  if (i === FI && t > SUMMIT + .9) { const kk = sm((t - SUMMIT - .9) / .5), up = sm((t - JOBW + .6) / .6); p = mix(p, mix(PZ.kneel, K.victory, up * .0 + 0), kk * (1 - up)); if (up > 0) p = mix(p, idle2(t), up); mood = kk > .5 ? 'calm' : 'determined'; if (t > STOPW) mood = 'smile'; }
  if (i === FI && t > STORM && t < SUMMIT && p) { p = mix(p, slopeP(PZ.lean, 0), 0); }
  y += aside * 26; sx *= 1 - aside * .08; if (greyK > 0) col = `rgb(${lerp(251, 120, greyK) | 0},${lerp(250, 124, greyK) | 0},${lerp(246, 140, greyK) | 0})`;
  p = slopeP(p, onSlope);
  if (i === FI && t > KEPT - 1.2 && t < SUMMIT) { const a = sm((t - KEPT + 1.2) / .5) * (1 - sm((t - SUMMIT + .4) / .4)); aura(x, y, sx, t, a, '255,200,90'); }
  fig3(x, y, sx, p, { hair: r.hair, mood, face, t, col: undefined, color: col, accent: i === FI ? '#ff3b2f' : undefined, wind: i === FI && t > STORM ? 1 : .3, ...extra });
  accessory(r.n, x, y, sx, p, face, t, greyK > .5 ? '#9a9caa' : undefined);
  // props per fail type
  if (st.fail) { const ty = r.ty;
    if (ty === 'phone') { const h = [x + p.rh[0] * sx, y + p.rh[1] * sx]; phone(h[0] + 4, h[1] - 6, .9, .15, { screen: 1, t }); glowDot(h[0], h[1] - 10, 140, '140,180,255', .55); }
    if (ty === 'nap') for (let q = 0; q < 3; q++) { const kk = ((ft * .5) + q / 3) % 1; g.save(); g.globalAlpha = Math.sin(Math.PI * kk) * .8; g.fillStyle = '#cfd8ff'; g.font = '900 34px Mont'; g.fillText('z', x - 100 + kk * 40 + q * 8, y - 60 - kk * 110); g.restore(); }
    if (ty === 'freeze' && ft > 1.9 && ft < 3.4) { speedLines(t, .25, x, y - 100); dustPuff(x + 30, y, (ft - 1.9) / 1.2, 1.4); }
  }
  // label
  const n = alive(t), D = spacing(Math.max(2, n)); const row = (2 - i % 3) * (1 - sm((D - 120) / 60)); const ly = y - (st.fail && (r.ty === 'nap') ? 90 : st.fail && /sit|late|phone|monday/.test(r.ty) ? 150 : 215) * sx - row * 52;
  const pop = Math.max(0, 1 - Math.abs(t - (COMM1 + i * .09)) / .18) + Math.max(0, 1 - Math.abs(t - r.f) / .2);
  const outK = st.fail ? cl((ft - .2) / .5) : 0;
  const la = (i === FI && t > NEVERJ) ? 1 - sm((t - NEVERJ) / .5) : st.fail ? 1 - sm((ft - 2.6) / .8) * .55 : 1;
  if (row > .02) line5(x, y - 200 * sx + 6, x, ly + 22, 'rgba(220,230,255,.25)', 2, 0);
  label(r.n, x, ly, Math.min(1.25, 1 / Math.max(.7, z)) * (n > 8 ? .88 : 1) * (i === FI && t > ONEL ? 1.2 : 1), la, { out: outK, pop: Math.min(1, pop), gold: i === FI && t > FARM - .1 });
  return [x, y]; }
// ---------- camera ----------
function victimsAt(t) { const gates = [[G1 - .3, [3, 6]], [G2 - .3, [8, 5]], [G3 - .3, [2, 7]], [G4 - .3, [4, 9]], [G5 - .3, [1, 0]], [STORM - .3, [10, 11]]]; let v = gates[0][1]; gates.forEach(([a, l]) => { if (t >= a) v = l; }); return v; }
function camAt(t) { const gu = UC(t) + (t < TW ? 0 : 0); let [gx, gy] = P0(gu);
  const vs = victimsAt(t); let vx = 0, vy = 0; vs.forEach(i => { const st = runner(i, t); const p = P0(st.u); vx += p[0] / vs.length; vy += p[1] / vs.length; });
  const fk = t > ONEL - .3 ? [P0(runner(FI, t).u)] : null;
  // weight toward the victims during each gate
  const W1 = kf([[0, 0], [G1 - .2, 0], [G1 + .4, .9], [DRIVER + 1.4, .9], [G2 - .3, .5], [G2 + .3, .9], [NURSE + 1.2, .9], [G3 - .3, .5], [G3 + .3, .9], [LATE + 1.2, .9], [G4 - .3, .5], [G4 + .3, .9], [STUD + 1.2, .9], [G5 - .3, .5], [G5 + .3, .9], [MONW + .8, .9], [STORM - .2, .6], [BUILD + 1.4, .8], [ONEL - .2, 0]], t);
  let fx = lerp(gx, vx, W1), fy = lerp(gy, vy, W1);
  if (fk) { const kk = sm((t - ONEL + .3) / .6); fx = lerp(fx, fk[0][0], kk); fy = lerp(fy, fk[0][1], kk); }
  const z = kf([[0, .98], [ONLY, 1.04], [ST[2] - .2, 1.0], [MOUNT, .95], [G1, 1.25], [DRIVER + 1, 1.35], [G2, 1.3], [NURSE + 1, 1.4], [G3, 1.35], [LATE + 1, 1.45], [G4, 1.4], [STUD + 1, 1.55], [G5, 1.5], [MONW, 1.6], [STORM, 1.25], [BUILD + 1, 1.45], [ONEL, 1.7], [FARM, 1.95], [NOBODY + .8, 1.75], [FAST, 1.5], [KEPT, 1.35], [SUMMIT, 1.25], [NEVERJ, 1.3], [STOPW, 1.15], [END, .9]], t);
  const yo = kf([[0, -270], [SUMMIT, -270], [NEVERJ, -360], [END, -400]], t);
  return { fx, fy: fy + yo, z }; }
// ---------- render ----------
function render(t) { SHAKE = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  [G1, G2, G3, G4, G5].forEach(a => impact(t, a - .05, 14, .35)); impact(t, STORM, 22, .5); impact(t, KEPT - .3, 18, .45); impact(t, SUMMIT + 1.6, 10, .4);
  bgSky(t);
  const C = camAt(t); cam5(t, { z: C.z, x: C.fx, y: C.fy, roll: (t > STORM && t < SUMMIT) ? Math.sin(t * 1.3) * .012 : 0 });
  ground(t);
  // gates (arches at the victims' stop point)
  const gates = [['LAZY', [3, 6], G1], ['FEAR', [8, 5], G2], ['EXCUSES', [2, 7], G3], ['3 AM', [4, 9], G4], ['MONDAY', [1, 0], G5], ['STORM', [10], STORM]];
  gates.forEach(([txt, vs, at]) => { const u = vs.reduce((s, i) => s + UC(R[i].f) + slotU(i, R[i].f), 0) / vs.length + 40; if (t > at - .3 && UC(t) - u < 2200) arch(u, txt, t, at - .3); });
  // builder's shelter
  { const st = runner(10, t); if (st.fail) { const p = P0(st.u); shelter(p[0] + 40, p[1] - 14 + 26, cl(st.ft / 2.4), t); } }
  // runners: back to front, farmer last
  const ord = [...Array(NR).keys()].filter(i => i !== FI).reverse(); let fpos = null;
  ord.forEach(i => { const st = runner(i, t); const [x] = P0(st.u); if (Math.abs(x - C.fx) < 1400) drawRunner(i, t, C.z); });
  fpos = drawRunner(FI, t, C.z);
  // summit seed + tree of light
  if (t > SUMMIT + 1.2) { const sx = fpos[0] + 70, sy = fpos[1]; const pl = sm((t - SUMMIT - 1.2) / .4); glowDot(sx, sy, 60, '255,210,120', pl); seedTree(sx + 60, sy, cl((t - SUMMIT - 1.6) / 3.4), t); if (t < SUMMIT + 2.2) shock(sx, sy, (t - SUMMIT - 1.4) / .8, '255,220,150', 300); }
  // storm FX in world
  if (t > STORM - .2 && t < SUMMIT + .3) { const [fx, fy] = P0(runner(FI, t).u); bolt(fx + 260, fy - 1400, fx + 160, fy, t, STORM - .05, 3); bolt(fx + 140, fy - 1400, fx + 120, fy, t, KEPT - .3, 9); bolt(fx - 300, fy - 1400, fx - 200, fy + 20, t, FAST - .1, 17);
    if (t > KEPT - .3 && t < KEPT + 1.2) { crater(fx + 120, fy, (t - KEPT + .3) / 1, 1); } }
  g.restore();
  // screen-space weather
  if (t > STORM - .4 && t < SUMMIT + .5) { const a = sm((t - STORM + .4) / .5) * (1 - sm((t - SUMMIT) / .5)); rain(t, a, 140, 'rgba(200,215,255,.45)'); speedLines(t, .18 * a, W * 1.2, H * .4); }
  if (t > G4 - .2 && t < G5 - .3) { clockBig(t); }
  [STORM - .05, KEPT - .3, FAST - .1].forEach(a => flash(t, a, .25, .55, '210,225,255'));
  flash(t, SUMMIT + 1.4, .5, .35, '255,220,160');
  [G1, G2, G3, G4, G5, STORM].forEach(a => zoomBlur(t, a - .05, .22, .1)); whip(t, ONEL - .2, .2, 1);
  { const pg = g.createLinearGradient(0, 1480, 0, H); pg.addColorStop(0, 'rgba(0,0,0,0)'); pg.addColorStop(1, 'rgba(0,0,0,.7)'); g.fillStyle = pg; g.fillRect(0, 1480, W, H - 1480); }
  // LEFT counter (top)
  if (t > TW - .5 && t < NEVERJ) { const n = alive(t), lastE = EV.filter(e => e <= t).pop() || -9, pop = Math.max(0, 1 - (t - lastE) / .35); g.save(); g.globalAlpha = cl((t - TW + .5) / .4) * (1 - sm((t - NEVERJ + .5) / .5)); g.translate(W / 2, 1535); g.scale(1 + pop * .35, 1 + pop * .35); g.font = '900 78px Mont'; g.textAlign = 'right'; g.textBaseline = 'middle'; g.fillStyle = n === 1 ? GOLDA : '#ff3b2f'; g.shadowColor = g.fillStyle; g.shadowBlur = 30; g.fillText(String(n), -10, 0); g.textAlign = 'left'; g.fillStyle = '#fff'; g.shadowColor = 'rgba(0,0,0,.8)'; g.fillText('LEFT', 10, 0); g.restore(); }
  // kinetic text (bottom)
  const sl = (w, red, at, o = {}) => slamL(w, red, t, at, { y: 1700, size: 120, ...o });
  if (t < TWELVE - .3) { sl(['PICK', 'YOUR', 'JOB.'], 2, -.15, { size: 150, dur: ONLY - .3 + .15, out: .08 }); if (t > ONLY - .2) sl(['ONLY', 'ONE', 'REACHES', 'THE', 'TOP.'], [1, 4], ONLY - .2, { size: 110, dur: COMM1 - ONLY - .1, out: .08 }); if (t > COMM1 - .15) sl(['COMMENT', 'YOUR', 'JOB', '👇'], 0, COMM1 - .15, { size: 110, dur: TWELVE - COMM1 - .3 }); }
  if (t > TWELVE - .1 && t < G1 - .3) sl(['12', 'JOBS.', '1', 'MOUNTAIN.'], [0, 2], TWELVE - .1, { size: 110, dur: G1 - TWELVE - .45 });
  const gs = [['LAZY', G1, NURSE], ['FEAR', G2, G3], ['EXCUSES', G3, G4], ['3 AM', G4, G5], ['START', G5, STORM]];
  gs.forEach(([w, a, b], k) => { if (t > a - .15 && t < a + 1.6) sl(k === 4 ? ['START', 'MONDAY'] : ['GATE', String(k + 1) + ':', w], k === 4 ? 1 : 2, a - .15, { size: 120, dur: 1.4 }); });
  if (t > MONW - .1 && t < STORM - .2) sl(['"MONDAY."'], 0, MONW - .1, { size: 130, dur: STORM - MONW - .4 });
  if (t > STORM - .1 && t < BUILD - .3) sl(['THE', 'STORM.'], 1, STORM - .1, { size: 140, dur: BUILD - STORM - .3 });
  if (t > NEVERL - .1 && t < ONEL - .2) sl(['NEVER', 'LEAVES.'], 0, NEVERL - .1, { size: 120, dur: ONEL - NEVERL - .3 });
  if (t > ONEL - .1 && t < FAST - .3) sl(['1', 'LEFT.'], 0, ONEL - .1, { size: 150, dur: FAST - ONEL - .4, rc: GOLDA });
  if (t > KEPT - .2 && t < SUMMIT + .8) sl(['HE', 'KEPT', 'WALKING.'], [1, 2], KEPT - .2, { size: 120, dur: SUMMIT - KEPT + .6 });
  if (t > NEVERJ - .2 && t < STOPW - .5) sl(['NEVER', 'THE', 'JOB.'], [0], NEVERJ - .2, { size: 140, dur: STOPW - NEVERJ - .4, rc: '#ff3b2f' });
  if (t > STOPW - .45 && t < WHAT2 - .2) sl(["WHO", "DIDN'T", 'STOP.'], [1, 2], STOPW - .45, { size: 130, dur: WHAT2 - STOPW, rc: GOLDA, accent: GOLDA });
  if (t > WHAT2 - .2 && t < END + .2) { chips(t, WHAT2 - .2); sl(['COMMENT', 'YOUR', 'JOB', '👇'], 0, COMM2 - .1, { size: 110, dur: END - COMM2 + .2 }); }
  bloomCheap(.2); film(t, { vig: .6, grain: .05, leak: t > SUMMIT + 1 ? .3 * sm((t - SUMMIT - 1) / 1.5) : 0, leakCol: '255,180,110', bloom: 0 });
  if (t > END) { g.save(); g.globalAlpha = cl((t - END) / .35) * .66; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); cta(t, t - END); } else captions(t);
  const f = Math.min(1, cl((TOTAL - .1 - t) / .5)); if (f < 1) { g.globalAlpha = 1 - f; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } }
function clockBig(t) { const k = sm((t - G4 + .2) / .3) * (1 - sm((t - G5 + .6) / .3)); if (k <= 0) return; g.save(); g.globalAlpha = k; g.translate(W - 170, 420); g.fillStyle = 'rgba(8,8,12,.85)'; g.strokeStyle = 'rgba(255,80,60,.6)'; g.lineWidth = 4; rrect(-120, -55, 240, 110, 18); g.fill(); g.stroke(); g.font = '900 66px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 24; g.fillText(t % 1 < .5 ? '3:00' : '3 00', 0, 4); g.restore(); }
function chips(t, at) { const names = R.map(r => r.n); names.forEach((nm, i) => { const k = t - at - i * .06; if (k <= 0) return; const e = backOut(cl(k / .3)), col = i % 2, row = Math.floor(i / 2); const x = col ? W - 200 : 200, y = 830 + row * 84; g.save(); g.translate(x, y); g.scale(e, e); g.font = '900 38px Mont'; const w = 330; g.fillStyle = 'rgba(6,8,14,.82)'; g.strokeStyle = nm === 'FARMER' ? GOLDA : 'rgba(220,230,255,.7)'; g.lineWidth = 3; rrect(-w / 2, -32, w, 64, 32); g.fill(); g.stroke(); g.fillStyle = nm === 'FARMER' ? GOLDA : '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(nm, 0, 2); g.restore(); }); }
window.KT = { PICK, ONLY, COMM1, TWELVE, G1, CHEF, DRIVER, G2, LOOKS, FREEZE, NURSE, G3, BLAME, LATE, G4, PHONEW, PROG, STUD, G5, DOC, SOLD, MONW, STORM, BUILD, NEVERL, ONEL, FARM, NOBODY, FAST, SMART, KEPT, SUMMIT, NEVERJ, JOBW, STOPW, WHAT2, COMM2, END, TW };
