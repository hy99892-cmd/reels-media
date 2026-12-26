// reel_58 — "FIND YOUR MONTH. DID YOU SURVIVE?" Birth Month League: 12 month stickmen on a floating platform in a storm.
// 5 temptation rounds (PHONE AT 3 AM / 5 MORE MINUTES / START MONDAY / WHAT WILL THEY SAY? / I'LL DO IT LATER) + the storm knock them off;
// SEPTEMBER (red scarf) just holds on, takes a lightning bolt and gets the gold crown. Interactive: comment your month.
// ---------- key times ----------
const FIND = wd(0, 0), DID = wd(0, 3), COMM1 = wd(1, 0), TWELVE = wd(2, 0), PLAT = wd(2, 2), STORM1 = wd(2, 4);
const R1 = wd(3, 0), PHONEW = wd(3, 3), JANT = wd(3, 7), MAYT = wd(3, 10), TOO = wd(3, 13);
const R2 = wd(4, 0), DECT = wd(4, 5), APRT = wd(4, 8), TWICE = wd(4, 11);
const R3 = wd(5, 0), MART = wd(5, 4), NOVT = wd(5, 6), MONW = wd(5, 8);
const R4 = wd(6, 0), JUNT = wd(6, 6), FEBT = wd(6, 8), BLOW = wd(6, 13);
const R5 = wd(7, 0), AUGT = wd(7, 6), OCTT = wd(7, 9);
const TWO = wd(8, 0), STORM = wd(8, 5), JULT = wd(8, 6), STOPS = wd(8, 12);
const SEPT = wd(9, 0), HOLDS = wd(9, 5), STRONG = wd(10, 3), EXC = wd(11, 1), WHAT2 = wd(12, 1), COMM2 = wd(12, 4), END = lend(12) + .35;
const BOLT = HOLDS - .05, CLEAR = HOLDS + .7, CROWN = HOLDS + 1.0;
// ---------- months (left -> right in calendar order) ----------
const SP = 88, S0 = .8, GOLDA = '#ffcf5a';
const M = [
  { n: 'JAN', col: '#9fd8ff', acc: 'beanie', hair: null, ty: 'phone', a: JANT, d: MAYT + .3 },
  { n: 'FEB', col: '#ff9ec7', acc: 'bow', hair: 'long', ty: 'blown', a: FEBT, d: BLOW - .1 },
  { n: 'MAR', col: '#9ff0a8', acc: 'cap', hair: null, ty: 'monday', a: MART, d: MONW + .35 },
  { n: 'APR', col: '#e3b8ff', acc: 'flower', hair: 'bun', ty: 'snooze', a: APRT, d: lend(4) - .1 },
  { n: 'MAY', col: '#b6ff7a', acc: 'shades', hair: 'tuft', ty: 'phone', a: MAYT, d: lend(3) - .05 },
  { n: 'JUN', col: '#ffe27a', acc: 'headband', hair: 'spike', ty: 'freeze', a: JUNT, d: FEBT + .3 },
  { n: 'JUL', col: '#ffb36b', acc: 'sunhat', hair: null, ty: 'gust', a: JULT, d: STOPS + .15 },
  { n: 'AUG', col: '#ff8a6b', acc: 'headphones', hair: 'tuft', ty: 'later', a: AUGT, d: lend(7) - .05 },
  { n: 'SEP', col: '#fbfaf6', acc: null, hair: 'spike', ty: 'win', a: 1e9, d: 1e9 },
  { n: 'OCT', col: '#ff9d3b', acc: 'leaf', hair: 'tuft', ty: 'later', a: OCTT, d: lend(7) - .05 },
  { n: 'NOV', col: '#d6b48a', acc: 'glasses', hair: 'spike', ty: 'monday', a: NOVT, d: MONW + .35 },
  { n: 'DEC', col: '#cfe0ff', acc: 'pom', hair: null, ty: 'snooze', a: DECT, d: APRT + .35 },
];
const NM = 12, WIN = 8, XS = i => (i - 5.5) * SP;
const DROPS = [...new Set(M.map(m => m.d).filter(d => d < 1e8))].sort((a, b) => a - b);
function alive(t) { return M.filter(m => m.d > t).length; }
const rgbOf = h => { const v = parseInt(h.slice(1), 16); return `${v >> 16},${(v >> 8) & 255},${v & 255}`; };
// ---------- poses ----------
const PZ = {
  sitG: { h: [8, -114], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [18, -60], lh: [34, -42], rh: [40, -40], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  sitPh: { h: [10, -110], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [26, -64], lh: [34, -42], rh: [30, -84], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  sitWave: { h: [6, -114], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [24, -110], lh: [34, -42], rh: [36, -140], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  lieG: { h: [-66, -22], n: [-44, -22], hip: [24, -18], le: [-16, -40], re: [-12, -6], lh: [-34, -46], rh: [18, -6], lk: [64, -24], rk: [64, -12], lf: [106, -20], rf: [108, -8] },
  slap: { h: [-66, -22], n: [-44, -22], hip: [24, -18], le: [-40, -60], re: [-12, -6], lh: [-30, -92], rh: [18, -6], lk: [64, -24], rk: [64, -12], lf: [106, -20], rf: [108, -8] },
  hug: { h: [12, -96], n: [4, -76], hip: [-10, -22], le: [20, -58], re: [24, -56], lh: [36, -44], rh: [40, -42], lk: [30, -62], rk: [34, -60], lf: [30, 0], rf: [36, 0] },
  ear: { h: [6, -168], n: [2, -148], hip: [0, -82], le: [-20, -116], re: [26, -138], lh: [-24, -80], rh: [16, -172], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  grip: { h: [26, -104], n: [16, -86], hip: [-12, -40], le: [30, -50], re: [36, -46], lh: [40, -6], rh: [48, -4], lk: [20, -34], rk: [-26, -8], lf: [22, 0], rf: [-52, 0] },
  flail: { h: [0, -172], n: [0, -150], hip: [0, -82], le: [-34, -170], re: [36, -168], lh: [-56, -196], rh: [60, -200], lk: [-20, -40], rk: [18, -50], lf: [-34, -6], rf: [26, -12] },
};
// ---------- accessories (drawn after the figure, in world space) ----------
function accessory(m, x, y, s, p, face, col) { if (!m.acc) return; const fl = face < -.3 ? -1 : 1, J = j => [x + p[j][0] * s * fl, y + p[j][1] * s]; const [hx, hy] = J('h'), r = 22 * s, C = col || m.col;
  g.save(); g.fillStyle = C; g.strokeStyle = C; g.shadowColor = C; g.shadowBlur = 12; g.lineCap = 'round'; const A = m.acc;
  if (A === 'beanie' || A === 'pom') { g.beginPath(); g.arc(hx, hy - r * .35, r * 1.02, Math.PI * 1.05, Math.PI * 1.95); g.closePath(); g.fill(); g.fillRect(hx - r * 1.08, hy - r * .5, r * 2.16, r * .32); if (A === 'pom') { g.fillStyle = '#fff'; g.shadowColor = '#fff'; g.beginPath(); g.arc(hx, hy - r * 1.42, r * .36, 0, 7); g.fill(); } }
  else if (A === 'bow') { g.beginPath(); g.moveTo(hx + r * .5 * fl, hy - r * .95); g.lineTo(hx + r * 1.2 * fl, hy - r * 1.45); g.lineTo(hx + r * 1.25 * fl, hy - r * .65); g.closePath(); g.moveTo(hx + r * .5 * fl, hy - r * .95); g.lineTo(hx - r * .15 * fl, hy - r * 1.5); g.lineTo(hx - r * .25 * fl, hy - r * .75); g.closePath(); g.fill(); }
  else if (A === 'cap') { g.beginPath(); g.arc(hx, hy - r * .3, r * 1.02, Math.PI * 1.02, Math.PI * 1.98); g.closePath(); g.fill(); g.beginPath(); g.ellipse(hx + r * .95 * fl, hy - r * .42, r * .8, r * .2, 0, 0, 7); g.fill(); }
  else if (A === 'flower') { const fx = hx + r * .75 * fl, fy = hy - r * .85; for (let k = 0; k < 5; k++) { const an = k / 5 * 6.283; g.beginPath(); g.arc(fx + Math.cos(an) * r * .32, fy + Math.sin(an) * r * .32, r * .26, 0, 7); g.fill(); } g.fillStyle = '#ffe27a'; g.beginPath(); g.arc(fx, fy, r * .2, 0, 7); g.fill(); }
  else if (A === 'shades') { g.fillStyle = '#05060a'; g.shadowBlur = 0; g.strokeStyle = C; g.lineWidth = 2 * s; [-1, 1].forEach(d => { rrect(hx + 5 * s * fl + d * 8 * s - 6.5 * s, hy - 7 * s, 13 * s, 9 * s, 3 * s); g.fill(); g.stroke(); }); }
  else if (A === 'headband') { g.lineWidth = 5 * s; g.beginPath(); g.arc(hx, hy, r * 1.02, Math.PI * 1.1, Math.PI * 1.9); g.stroke(); g.beginPath(); g.moveTo(hx - r * .95 * fl, hy - r * .4); g.lineTo(hx - r * 1.6 * fl, hy - r * .1); g.moveTo(hx - r * .95 * fl, hy - r * .4); g.lineTo(hx - r * 1.5 * fl, hy + r * .3); g.stroke(); }
  else if (A === 'sunhat') { g.beginPath(); g.ellipse(hx, hy - r * .7, r * 1.75, r * .28, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(hx, hy - r * 1.0, r * .9, r * .55, 0, Math.PI, 0); g.fill(); g.fillStyle = '#ff6b3b'; g.fillRect(hx - r * .9, hy - r * 1.0, r * 1.8, r * .16); }
  else if (A === 'headphones') { g.lineWidth = 4.5 * s; g.beginPath(); g.arc(hx, hy, r * 1.15, Math.PI * 1.05, Math.PI * 1.95); g.stroke(); [-1, 1].forEach(d => { rrect(hx + d * r * 1.05 - 5 * s, hy - 6 * s, 10 * s, 16 * s, 4 * s); g.fill(); }); }
  else if (A === 'leaf') { g.beginPath(); g.ellipse(hx + r * .3 * fl, hy - r * 1.35, r * .3, r * .55, .7 * fl, 0, 7); g.fill(); g.lineWidth = 2.5 * s; g.beginPath(); g.moveTo(hx + r * .1 * fl, hy - r * .95); g.lineTo(hx + r * .2 * fl, hy - r * 1.15); g.stroke(); }
  else if (A === 'glasses') { g.shadowBlur = 0; g.lineWidth = 2.3 * s; g.strokeStyle = '#0b0b10'; [-1, 1].forEach(d => { g.beginPath(); g.arc(hx + 5 * s * fl + d * 7.5 * s, hy - 2 * s, 5.5 * s, 0, 7); g.stroke(); }); }
  g.restore(); }
function crownD(x, y, sz, a, t) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(sz, sz); g.fillStyle = GOLDA; g.shadowColor = '#ffb030'; g.shadowBlur = 30;
  g.beginPath(); g.moveTo(-26, 0); g.lineTo(-30, -30); g.lineTo(-14, -14); g.lineTo(0, -38); g.lineTo(14, -14); g.lineTo(30, -30); g.lineTo(26, 0); g.closePath(); g.fill();
  g.shadowBlur = 0; g.fillStyle = '#ff3b2f'; g.beginPath(); g.arc(0, -10, 4.5, 0, 7); g.fill(); g.fillStyle = '#fff6d8'; [-30, 0, 30].forEach((dx, k) => { g.beginPath(); g.arc(dx, k === 1 ? -40 : -32, 3.6, 0, 7); g.fill(); }); g.restore(); }
// ---------- props ----------
function alarmClock(x, y, s, t, ring = 1, a = 1) { if (a <= 0) return; g.save(); g.globalAlpha *= a; const j = ring ? Math.sin(t * 60) * 4 : 0; g.translate(x + j, y); g.rotate(ring ? Math.sin(t * 50) * .12 : 0); g.scale(s, s);
  g.fillStyle = '#10121a'; g.strokeStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 20; g.lineWidth = 5; g.beginPath(); g.arc(0, 0, 40, 0, 7); g.fill(); g.stroke();
  [-1, 1].forEach(d => { g.beginPath(); g.arc(d * 30, -36, 13, 0, 7); g.fill(); g.stroke(); });
  g.shadowBlur = 0; g.fillStyle = '#ff3b2f'; g.font = '900 24px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('+5', 0, 2);
  if (ring) { g.strokeStyle = 'rgba(255,90,70,.8)'; g.lineWidth = 3; for (let k = 0; k < 3; k++) { const rr = 52 + ((t * 3 + k / 3) % 1) * 40; g.globalAlpha = a * (1 - ((t * 3 + k / 3) % 1)); g.beginPath(); g.arc(0, 0, rr, -1.2, -.4); g.stroke(); g.beginPath(); g.arc(0, 0, rr, Math.PI + .4, Math.PI + 1.2); g.stroke(); } }
  g.restore(); }
function calCard(x, y, k, t) { if (k <= 0) return; const e = backOut(cl(k / .3)); g.save(); g.translate(x, y + Math.sin(t * 2) * 6); g.scale(e, e); g.rotate(-.06);
  g.fillStyle = '#f4f1e8'; g.shadowColor = 'rgba(255,255,255,.6)'; g.shadowBlur = 24; rrect(-95, -70, 190, 140, 14); g.fill(); g.shadowBlur = 0; g.fillStyle = '#e0231a'; rrect(-95, -70, 190, 44, 14); g.fill(); g.fillRect(-95, -40, 190, 14);
  g.fillStyle = '#fff'; g.font = '900 26px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('MONDAY', 0, -46); g.fillStyle = '#20232e'; g.font = '900 58px Mont'; g.fillText('1', 0, 22);
  [-1, 1].forEach(d => { g.fillStyle = '#555'; g.fillRect(d * 50 - 4, -80, 8, 22); }); g.restore(); }
function couch(x, y, k, s = 1) { if (k <= 0) return; const e = backOut(cl(k / .35)); g.save(); g.translate(x, y); g.scale(e * s, e * s); g.fillStyle = '#4a2a1c'; g.strokeStyle = 'rgba(255,190,130,.85)'; g.shadowColor = 'rgba(255,160,90,.9)'; g.shadowBlur = 18; g.lineWidth = 4;
  rrect(-95, -92, 190, 56, 18); g.fill(); g.stroke(); rrect(-105, -44, 210, 36, 12); g.fill(); g.stroke(); rrect(-118, -70, 26, 62, 10); g.fill(); g.stroke(); rrect(92, -70, 26, 62, 10); g.fill(); g.stroke(); g.fillRect(-92, -8, 10, 10); g.fillRect(82, -8, 10, 10); g.restore(); }
// ---------- fall / state ----------
const GACC = 2400;
function fallK(i, t) { const m = M[i], k = t - m.d; if (k <= 0) return null; return k; }
function segOff(i, t) { const m = M[i]; if (m.ty === 'blown' || m.ty === 'gust') return null; const k = fallK(i, t); if (k === null) return null; return { dy: .5 * GACC * k * k + 20 * k, rot: (rnd(i * 7) - .5) * 1.6 * k, dx: (rnd(i * 3) - .5) * 80 * k }; }
// ---------- background ----------
function bgSky(t) { const clear = sm((t - CLEAR) / 1.8), storm = sm((t - STORM + .5) / .7) * (1 - clear);
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); const old = GY5; GY5 = 1900; skyMix('night', 'dawn', clear); GY5 = old;
  if (storm > 0) { g.fillStyle = `rgba(6,8,16,${.5 * storm})`; g.fillRect(0, 0, W, H); }
  stars5(t, (1 - clear) * (1 - storm) * .7, 120);
  if (clear > 0) sun5(W * .5, 1250 - clear * 420, 70, clear, t);
  // storm clouds (screen space, slow drift; parallax with camera x)
  const cx = CAM.fx * .08;
  for (let L = 0; L < 3; L++) { const n = 9, yb = 260 + L * 170; for (let i = 0; i < n; i++) { const x = ((rnd(i + L * 20) * 1600 + t * (12 + L * 10) * (1 + storm * 3) - cx * (L + 1)) % 1700) - 300, y = yb + rnd(i + L * 40) * 120, r = 170 + rnd(i + 5 + L) * 160;
      const q = g.createRadialGradient(x, y, 10, x, y, r); const c0 = clear > .5 ? `rgba(255,190,140,${.16 * (1 - L * .2)})` : `rgba(${60 + L * 18},${66 + L * 18},${96 + L * 16},${(.35 + .2 * storm) * (1 - clear * .6)})`; q.addColorStop(0, c0); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); } }
  // the storm eye: slow spiral of cloud arms over the platform
  { const sa = (.45 + .55 * storm) * (1 - clear); if (sa > 0) { const vx = 540 - CAM.fx * .05, vy = 700; g.save(); g.translate(vx, vy); g.scale(1, .42); g.globalCompositeOperation = 'lighter';
      for (let k = 0; k < 90; k++) { const arm = k % 3, u = Math.floor(k / 3) / 30, ang = arm * 2.094 + u * 4.2 - t * (.25 + storm * .5), r = 60 + u * 760; const x = Math.cos(ang) * r, y = Math.sin(ang) * r, rr = 60 + u * 150;
        const q = g.createRadialGradient(x, y, 4, x, y, rr); q.addColorStop(0, `rgba(120,135,200,${.07 * sa * (1 - u * .6)})`); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x - rr, y - rr, 2 * rr, 2 * rr); }
      const eg = g.createRadialGradient(0, 0, 5, 0, 0, 220); eg.addColorStop(0, `rgba(170,190,255,${.22 * sa * (.7 + .3 * Math.sin(t * 3))})`); eg.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = eg; g.fillRect(-240, -240, 480, 480); g.restore(); } }
  // distant lightning flicker inside the clouds
  const lf = Math.floor(t * 2.3); if (rnd(lf * 13) > .78 && (t * 2.3) % 1 < .18 && clear < .5) { const x = rnd(lf) * W, y = 300 + rnd(lf + 2) * 300; glowDot(x, y, 420, '170,190,255', .35); }
  g.restore(); }
// sea of clouds under the platform (screen space, bottom)
function cloudSea(t) { const clear = sm((t - CLEAR) / 1.8); g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  for (let L = 0; L < 3; L++) for (let i = 0; i < 10; i++) { const x = ((rnd(i * 3 + L) * 1500 - t * (20 + L * 15) - CAM.fx * .2 * (L + 1)) % 1500 + 1500) % 1500 - 200, y = 1600 + L * 110 + rnd(i + 9) * 60, r = 220 + rnd(i + L * 5) * 140;
    const q = g.createRadialGradient(x, y, 10, x, y, r); q.addColorStop(0, clear > .3 ? `rgba(255,${190 + L * 10},${150 + L * 20},${.22 + L * .06})` : `rgba(${70 + L * 20},${80 + L * 20},${120 + L * 15},${.22 + L * .07})`); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  g.restore(); }
// ---------- platform ----------
const PL = -575, PR = 575;
function depthAt(x) { const u = x / 620; return 120 + 430 * Math.pow(Math.max(0, 1 - u * u), .8) + (rnd(Math.floor((x + 1000) / 23)) - .5) * 40; }
function segPoly(x0, x1) { const pts = [[x0, GY]]; pts.push([x1, GY]); for (let x = x1; x >= x0 - 1; x -= 22) pts.push([x, GY + depthAt(x)]); return pts; }
function drawSeg(x0, x1, t, off, crack, gold) { g.save(); if (off) { const cx = (x0 + x1) / 2; g.translate(cx + off.dx, GY + off.dy); g.rotate(off.rot); g.translate(-cx, -GY); }
  const pts = segPoly(x0, x1); g.beginPath(); pts.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.closePath();
  const q = g.createLinearGradient(0, GY, 0, GY + 500); q.addColorStop(0, '#1b1f30'); q.addColorStop(1, '#07080e'); g.fillStyle = q; g.fill();
  g.save(); g.clip(); for (let k = 0; k < 6; k++) { const y = GY + 40 + k * 70; g.strokeStyle = `rgba(130,140,200,${.12 - k * .015})`; g.lineWidth = 2; g.beginPath(); g.moveTo(x0, y + rnd(x0 + k) * 20); g.lineTo(x1, y + rnd(x1 + k) * 20); g.stroke(); }
  if (crack > 0) { g.strokeStyle = `rgba(255,70,50,${crack})`; g.shadowColor = '#ff3b2f'; g.shadowBlur = 16; g.lineWidth = 4; [x0 + 2, x1 - 2].forEach((xx, s2) => { g.beginPath(); g.moveTo(xx, GY); for (let k = 1; k <= 6; k++) g.lineTo(xx + (rnd(xx + k * 3) - .5) * 18, GY + k * 70 * crack); g.stroke(); }); }
  g.restore();
  g.strokeStyle = gold > 0 ? `rgba(255,${lerp(190, 210, gold) | 0},${lerp(255, 120, gold) | 0},.85)` : 'rgba(180,195,255,.75)'; g.lineWidth = 4; g.shadowColor = gold > 0 ? 'rgba(255,190,90,.9)' : 'rgba(150,170,255,.9)'; g.shadowBlur = 16; g.beginPath(); g.moveTo(x0, GY); g.lineTo(x1, GY); g.stroke();
  g.restore(); }
function platform(t) { const gold = sm((t - CLEAR) / 1.5);
  // glow under the island (rune core)
  glowDot(0, GY + 300, 520, gold > .3 ? '255,190,110' : '110,130,255', .16 + .05 * Math.sin(t * 2));
  drawSeg(PL, XS(0) - SP / 2, t, null, 0, gold); drawSeg(XS(11) + SP / 2, PR, t, null, 0, gold);
  for (let i = 0; i < NM; i++) { const off = segOff(i, t); if (off && off.dy > 2600) continue; const m = M[i]; const cr = (m.ty === 'blown' || m.ty === 'gust') ? 0 : cl((t - (m.d - .45)) / .4); drawSeg(XS(i) - SP / 2 - .5, XS(i) + SP / 2 + .5, t, off, t > m.d - .45 ? cr : 0, gold);
    if (off && off.dy < 60) { dustPuff(XS(i), GY, (t - m.d) / .7, 1.2); } }
}
// ---------- one month ----------
function drawMonth(i, t) { const m = M[i]; let x = XS(i), y = GY, s = S0, p, face = 0, mood = 'neutral', extra = {}, rot = 0, a = 1; const k = t - m.a, fk = t - m.d, fail = t > m.d;
  // base idle: everyone glances around nervously; storm = lean into the wind
  p = idle2(t * (1 + rnd(i) * .3) + i * 1.3, 1); if (t < R1) { mood = i % 3 ? 'neutral' : 'smile'; extra.look = [Math.sin(t * .7 + i) * 1.5, 0]; }
  if (t > STORM - .3 && i === WIN && t < CLEAR) { p = tremble(mix(idle2(t), PZ.grip, sm((t - STORM + .3) / .4)), t, 2); mood = 'determined'; face = 1; }
  const T = m.ty;
  if (k > 0) {
    if (T === 'phone') { p = mix(p, PZ.sitPh, sm(k / .4)); mood = 'neutral'; extra.look = [1, 2]; face = .4; }
    else if (T === 'snooze') { p = mix(p, (T === 'snooze' && i === 3 && t > TWICE - .2 && t < TWICE + .6) || (i === 3 && t > APRT + .1 && t < APRT + .5) ? PZ.slap : PZ.lieG, sm(k / .45)); mood = 'tired'; extra.blink = 1; }
    else if (T === 'monday') { p = mix(p, k > .6 ? mix(PZ.sitG, PZ.sitWave, .5 + .5 * Math.sin(k * 6 + i)) : PZ.sitG, sm(k / .4)); mood = 'happy'; }
    else if (T === 'freeze') { p = tremble(mix(p, PZ.ear, 0), t, 1.5 * (1 - sm(k / 1.2))); mood = 'shock'; extra.look = [1.5, -1]; }
    else if (T === 'blown') { p = mix(p, PZ.ear, sm(k / .35)); mood = 'sad'; extra.look = [-1.5, 0]; }
    else if (T === 'later') { p = mix(p, PZ.lieG, sm((k - .2) / .4)); mood = 'calm'; extra.blink = k > .8 ? 1 : 0; }
    else if (T === 'gust') { p = mix(p, PZ.hug, sm(k / .4)); mood = 'sad'; }
  }
  // falling
  let col = m.col, greyK = 0;
  if (fail) { greyK = sm((fk - .5) / .8);
    if (T === 'blown') { p = tremble(PZ.flail, t, 2); mood = 'shock'; const kk = fk; x += 1300 * Math.pow(kk, 1.6) - 40 * kk; y += -260 * kk + 700 * kk * kk; rot = kk * 7; a = 1 - sm((kk - 1.1) / .4); }
    else if (T === 'gust') { p = tremble(PZ.flail, t, 2); mood = 'shock'; const kk = fk; x -= 900 * Math.pow(kk, 1.4); y -= 700 * kk + 200 * kk * kk; rot = -kk * 5; a = 1 - sm((kk - 1.2) / .5); }
    else { const off = segOff(i, t); y += off.dy; x += off.dx; rot = off.rot * .8; if (T === 'freeze') { p = PZ.ear; } else if (T !== 'phone' && T !== 'snooze' && T !== 'later' && T !== 'monday') p = PZ.flail; if (fk > .25 && T !== 'phone') { mood = 'shock'; extra.blink = 0; } a = 1 - sm((fk - 1.0) / .3); }
  }
  if (T === 'freeze' && k > .4) greyK = Math.max(greyK, .75 * sm((k - .4) / .6));
  if (greyK > 0) { const c0 = rgbOf(m.col).split(',').map(Number); col = `rgb(${lerp(c0[0], 120, greyK) | 0},${lerp(c0[1], 124, greyK) | 0},${lerp(c0[2], 140, greyK) | 0})`; }
  if (a <= 0) return null;
  // winner: rise, power, bolt, crown
  if (i === WIN && t > SEPT - .4) { const up = sm((t - SEPT + .4) / .6); p = mix(p, track([[0, K.rise], [.5, K.power]], cl((t - SEPT + .1) / .8)), up); mood = 'determined'; face = 0;
    if (t > BOLT) { p = mix(K.power, idle2(t), sm((t - CLEAR) / 1)); if (t > CROWN + .6) mood = 'smile'; }
    if (t > STRONG + .5 && t < END) { p = mix(p, K.victory, sm((t - EXC - .2) / .5) * (1 - sm((t - WHAT2) / .5))); } }
  g.save(); g.globalAlpha *= a; if (rot) { g.translate(x, y - 90 * s); g.rotate(rot); g.translate(-x, -(y - 90 * s)); }
  if (i === WIN && t > SEPT - .2 && t < CLEAR + 1.2) aura(x, y, s, t, sm((t - SEPT + .2) / .5) * (1 - sm((t - CLEAR) / 1.2)) * (t > BOLT ? 1.4 : .8), '255,200,90');
  const wind = t > STORM - .3 && t < CLEAR ? 1.2 : .25;
  fig3(x, y, s, p, { hair: m.hair, mood, face, t, color: col, glow: `rgba(${greyK > .5 ? '150,150,170' : rgbOf(m.col)},.8)`, accent: i === WIN ? '#ff3b2f' : undefined, wind: i === WIN ? wind : .3, ...extra });
  accessory(m, x, y, s, p, face, greyK > .5 ? '#9a9caa' : undefined);
  // held props
  if (T === 'phone' && k > .25) { const fl = face < -.3 ? -1 : 1, hx = x + p.rh[0] * s * fl, hy = y + p.rh[1] * s; phone(hx + 3, hy - 8, .62, .15, { screen: 1, t }); glowDot(hx, hy - 12, 120, '140,180,255', .6); }
  if (i === WIN && t > CROWN - .2) { const [hx, hy] = [x + p.h[0] * s, y + p.h[1] * s]; const dk = sm((t - CROWN + .2) / .9); crownD(hx, lerp(hy - 420, hy - 18 * s, dk), .9, cl((t - CROWN + .2) / .3), t); if (dk >= 1 && t < CROWN + 1.6) shock(hx, hy - 20, (t - CROWN - .7) / .8, '255,220,150', 260); }
  g.restore();
  return [x, y, a]; }
// labels (screen-ish but placed in world above heads; staggered)
function label(txt, x, y, s, a, { col = '#fff', out = 0, pop = 0, gold = 0, edge = '#fff' } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); const sc = (1 + .35 * pop) * s; g.scale(sc, sc); g.font = '900 30px Mont'; const w = g.measureText(txt).width + 24;
  g.fillStyle = gold ? 'rgba(60,40,10,.9)' : 'rgba(6,8,14,.85)'; g.strokeStyle = gold ? GOLDA : out ? 'rgba(150,150,160,.6)' : edge; g.lineWidth = 3; g.shadowColor = g.strokeStyle; g.shadowBlur = out ? 0 : 10; rrect(-w / 2, -22, w, 44, 22); g.fill(); g.stroke(); g.shadowBlur = 0;
  g.fillStyle = gold ? GOLDA : out ? '#7c8090' : col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 2);
  if (out) { g.strokeStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 10; g.lineWidth = 4; g.beginPath(); g.moveTo(-w / 2 + 6, 2); g.lineTo(-w / 2 + 6 + (w - 12) * cl(out), 2); g.stroke(); } g.restore(); }
// ---------- camera ----------
let CAM = { fx: 0, fy: 1175, z: .95 };
function focusOf(list) { return list.reduce((s, i) => s + XS(i), 0) / list.length; }
function camAt(t) {
  const keys = [[0, 0, .95], [COMM1, 0, .97], [TWELVE, 0, .93], [STORM1, 0, .98],
    [R1 - .1, focusOf([0, 4]), 1.35], [MAYT + .2, focusOf([0, 4]), 1.5], [TOO + .8, focusOf([0, 4]), 1.25],
    [R2 - .1, focusOf([3, 11]), 1.0], [DECT, XS(11) - 40, 1.6], [APRT - .3, XS(11) - 40, 1.6], [APRT + .2, XS(3), 1.65], [TWICE + .7, XS(3), 1.5],
    [R3 - .1, 0, 1.0], [MART, focusOf([2, 10]), 1.0], [MONW + .9, focusOf([2, 10]), 1.05],
    [R4 - .1, focusOf([1, 5]), 1.3], [JUNT, XS(5), 1.7], [FEBT - .3, XS(5), 1.7], [FEBT + .2, XS(1), 1.7], [BLOW + .3, XS(1) + 140, 1.45],
    [R5 - .1, focusOf([7, 9]), 1.35], [OCTT + .4, focusOf([7, 9]), 1.6], [lend(7) + .4, focusOf([7, 9]), 1.4],
    [TWO, focusOf([6, 8]), 1.55], [STORM, focusOf([6, 8]), 1.45], [JULT, XS(6), 1.75], [STOPS + .2, XS(6), 1.65], [SEPT - .3, XS(8), 1.65], [HOLDS, XS(8), 2.0], [CLEAR, XS(8), 1.9],
    [STRONG, XS(8), 1.45], [EXC, XS(8), 1.15], [WHAT2, XS(8), .95], [END, 0, .9]];
  let fx = keys[0][1], z = keys[0][2]; for (let i = 0; i < keys.length - 1; i++) { const [a, x0, z0] = keys[i], [b, x1, z1] = keys[i + 1]; if (t >= a && t <= b) { const u = sm((t - a) / (b - a)); fx = lerp(x0, x1, u); z = lerp(z0, z1, u); } } if (t > keys[keys.length - 1][0]) { fx = keys[keys.length - 1][1]; z = keys[keys.length - 1][2]; }
  const fy = GY - 290 / z;
  return { fx, fy, z }; }
// ---------- render ----------
function render(t) { SHAKE = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  [R1, R2, R3, R4, R5].forEach(a => impact(t, a - .05, 12, .35)); DROPS.forEach(d => impact(t, d, 9, .3)); impact(t, STORM, 22, .5); impact(t, BOLT, 30, .6); impact(t, BLOW - .1, 14, .4);
  CAM = camAt(t);
  bgSky(t); cloudSea(t);
  const roll = (t > STORM - .3 && t < CLEAR) ? Math.sin(t * 1.4) * .018 : 0;
  cam5(t, { z: CAM.z, x: CAM.fx, y: CAM.fy, roll });
  platform(t);
  // round props behind figures
  if (t > R2 - .2 && t < lend(4) + .6) { [[11, DECT], [3, APRT]].forEach(([i, a0]) => { const k = t - (R2 + (i === 3 ? .25 : 0)); if (k > 0 && t < M[i].d + .2) alarmClock(XS(i) + (i === 11 ? -70 : 70), GY - 330 - Math.sin(t * 3 + i) * 6, .9, t, t < a0 + .1 || (i === 3 && t > TWICE - .3 && t < TWICE + .2), cl(k / .25)); }); }
  if (t > R3 - .1 && t < MONW + 1.6) { calCard(focusOf([2, 10]), GY - 520, t - R3 + .1, t); }
  if (t > R5 + .2 && t < lend(7) + 1) { [7, 9].forEach(i => { const off = segOff(i, t); g.save(); if (off) { g.translate(off.dx, off.dy); } couch(XS(i) + 26, GY, (t - (i === 7 ? R5 + .3 : R5 + .5)), .62); g.restore(); }); }
  // figures
  const pos = []; for (let i = 0; i < NM; i++) pos[i] = drawMonth(i, t);
  // whispers (round 4) around June / February
  if (t > R4 + .2 && t < BLOW + .6) { const W4 = ['CRINGE', 'WHO ARE YOU?', "YOU'LL FAIL", 'LOL', 'TOO LATE', 'SIT DOWN']; W4.forEach((w, q) => { const tgt = q % 2 ? 1 : 5, k0 = R4 + .25 + q * .28, k = t - k0; if (k <= 0) return; const bx = XS(tgt) + (q % 3 - 1) * 105 + Math.sin(t * 2 + q) * 8, by = GY - 265 - (q % 3) * 52 + Math.cos(t * 1.7 + q) * 8; const gone = t > BLOW - .1 ? sm((t - BLOW + .1) / .4) : 0;
      g.save(); g.translate(gone * 900, -gone * 120); bubble(w, bx, by, k, XS(tgt), GY - 170, { kind: 'angry', size: 26, maxW: 220, out: 1 - gone }); g.restore(); });
    if (t > BLOW - .3 && t < BLOW + .6) speedLines(t, .5 * (1 - sm((t - BLOW - .1) / .5)), XS(1) - 400, GY - 150); }
  // labels
  for (let i = 0; i < NM; i++) { const m = M[i], P_ = pos[i]; if (!P_) continue; const [x, y, a] = P_; const fail = t > m.d; const row = i % 2;
    const lifted = !fail && (m.ty === 'phone' || m.ty === 'snooze' || m.ty === 'monday' || m.ty === 'later' || m.ty === 'gust') && t > m.a ? 60 : 0;
    const ly = y - (172 * S0 + 52 + row * 50) + lifted * (row ? .6 : 1) * (m.ty === 'snooze' || m.ty === 'later' ? 1.6 : 1); const pop = Math.max(0, 1 - Math.abs(t - (COMM1 + i * .09)) / .18) + Math.max(0, 1 - Math.abs(t - m.a) / .2);
    const outK = fail ? cl((t - m.d) / .4) : 0; const la = a * (fail ? 1 - sm((t - m.d - .7) / .4) : 1) * (i === WIN && t > WHAT2 - .3 ? 1 - sm((t - WHAT2 + .3) / .3) : 1);
    if (i === WIN && t > CROWN + .2) continue;
    label(m.n, x, ly, Math.min(1.2, 1 / Math.max(.75, CAM.z)) * 1.08, la, { out: outK, pop: Math.min(1, pop), gold: i === WIN && t > SEPT - .2, col: m.col, edge: m.col }); }
  if (t > CROWN + .2 && pos[WIN]) { const [x, y] = pos[WIN]; label('SEPTEMBER', x, y - 172 * S0 - 135, 1 / CAM.z * 1.15, sm((t - CROWN - .2) / .3) * (1 - sm((t - WHAT2 + .3) / .3)), { gold: 1, pop: Math.max(0, 1 - Math.abs(t - CROWN - .35) / .2) }); }
  // storm FX in world
  if (t > STORM - .2 && t < CLEAR + .2) { const sx = XS(WIN); bolt(sx + 380, CAM.fy - 1200, sx + 250, GY, t, STORM - .05, 3); bolt(sx - 500, CAM.fy - 1200, XS(6) - 60, GY, t, JULT + .4, 11); bolt(sx + 30, CAM.fy - 1400, sx, GY - 150, t, BOLT, 9);
    if (t > BOLT && t < BOLT + 1.3) { crater(sx, GY, (t - BOLT) / 1, .8); } if (t > BOLT && t < BOLT + .5) shock(sx, GY - 120, (t - BOLT) / .5, '200,220,255', 520); }
  if (t > BOLT - .05 && t < CLEAR + 1) charge(XS(WIN), GY - 110, (t - BOLT + .05) / 1.1, '255,220,140', 34);
  g.restore();
  // screen-space weather: light rain all along, heavy in the storm
  { const st = sm((t - STORM + .4) / .5) * (1 - sm((t - CLEAR) / .6)); const base = (1 - sm((t - CLEAR) / .6)) * .35; rain(t, Math.max(base, st), 60 + 100 * st, 'rgba(200,215,255,.45)'); if (st > 0) speedLines(t, .2 * st, -W * .2, H * .45, '200,215,255'); }
  [STORM - .05, JULT + .4].forEach(a => flash(t, a, .25, .5, '210,225,255')); flash(t, BOLT, .45, .85, '235,240,255'); flash(t, CROWN + .7, .5, .3, '255,220,160');
  [R1, R2, R3, R4, R5, STORM].forEach(a => zoomBlur(t, a - .05, .22, .1)); whip(t, TWO - .2, .2, 1);
  { const pg = g.createLinearGradient(0, 1500, 0, H); pg.addColorStop(0, 'rgba(0,0,0,0)'); pg.addColorStop(1, `rgba(0,0,0,${.7 + .15 * sm((t - CLEAR) / 1.5)})`); g.fillStyle = pg; g.fillRect(0, 1500, W, H - 1500); }
  // LEFT counter (bottom, above the slams)
  if (t > TWELVE - .3 && t < STRONG - .2) { const n = alive(t), lastE = DROPS.filter(e => e <= t).pop() || -9, pop = Math.max(0, 1 - (t - lastE) / .35); g.save(); g.globalAlpha = cl((t - TWELVE + .3) / .4) * (1 - sm((t - STRONG + .6) / .4)); g.translate(W / 2, 1545); g.scale(1 + pop * .35, 1 + pop * .35); g.font = '900 78px Mont'; g.textAlign = 'right'; g.textBaseline = 'middle'; g.fillStyle = n === 1 ? GOLDA : '#ff3b2f'; g.shadowColor = g.fillStyle; g.shadowBlur = 30; g.fillText(String(n), -10, 0); g.textAlign = 'left'; g.fillStyle = '#fff'; g.shadowColor = 'rgba(0,0,0,.8)'; g.fillText('LEFT', 10, 0); g.restore(); }
  // kinetic text (bottom)
  const sl = (w, red, at, o = {}) => slamL(w, red, t, at, { y: 1700, size: 120, ...o });
  if (t < TWELVE - .3) { sl(['FIND', 'YOUR', 'MONTH.'], 2, -.15, { size: 140, dur: DID - .3 + .15, out: .08 }); if (t > DID - .2) sl(['DID', 'YOU', 'SURVIVE?'], 2, DID - .2, { size: 130, dur: COMM1 - DID - .1, out: .08 }); if (t > COMM1 - .15) sl(['COMMENT', 'YOUR', 'MONTH', '👇'], 0, COMM1 - .15, { size: 100, dur: TWELVE - COMM1 - .3 }); }
  if (t > TWELVE - .1 && t < R1 - .3) sl(['12', 'MONTHS.', '1', 'STORM.'], [0, 3], TWELVE - .1, { size: 110, dur: R1 - TWELVE - .45 });
  const rs = [[['PHONE', 'AT', '3', 'AM'], [0, 2, 3], R1, MAYT + .9], [['5', 'MORE', 'MINUTES'], [0, 2], R2, TWICE + .6], [['START', 'MONDAY'], [1], R3, MONW - .2], [['WHAT', 'WILL', 'THEY', 'SAY?'], [3], R4, BLOW + .5], [["I'LL", 'DO', 'IT', 'LATER'], [3], R5, lend(7) + .5]];
  rs.forEach(([w, red, a, b], k) => { if (t > a - .15 && t < b) { const kk = t - a; if (kk < 1.0) sl(['ROUND', String(k + 1)], 1, a - .15, { size: 130, dur: .9, out: .1 }); else sl(w, red, a + .95, { size: w.join(' ').length > 12 ? 100 : 120, dur: b - a - 1.1 }); } });
  if (t > MONW - .1 && t < R4 - .2) sl(['"MONDAY."'], 0, MONW - .1, { size: 130, dur: R4 - MONW - .4 });
  if (t > TWO - .1 && t < STORM - .2) sl(['2', 'LEFT.'], 0, TWO - .1, { size: 150, dur: STORM - TWO - .3 });
  if (t > STORM - .1 && t < JULT + .9) sl(['THE', 'REAL', 'STORM.'], 2, STORM - .1, { size: 130, dur: JULT + .8 - STORM });
  if (t > JULT + .9 && t < SEPT - .2) sl(['"WHEN', 'IT', 'STOPS."'], 2, JULT + .9, { size: 110, dur: SEPT - JULT - 1.2 });
  if (t > SEPT - .15 && t < HOLDS - .3) sl(['SEPTEMBER', "DOESN'T", 'WAIT.'], [0], SEPT - .15, { size: 100, dur: HOLDS - SEPT - .2, rc: GOLDA, accent: GOLDA });
  if (t > HOLDS - .3 && t < STRONG - .3) sl(['HE', 'HOLDS', 'ON.'], [1, 2], HOLDS - .3, { size: 140, dur: STRONG - HOLDS - .1, rc: GOLDA, accent: GOLDA });
  if (t > STRONG - .3 && t < EXC - .3) sl(['THE', 'STORM', "WASN'T", 'STRONG.'], [2], STRONG - .3, { size: 110, dur: EXC - STRONG - .1 });
  if (t > EXC - .3 && t < WHAT2 - .2) sl(['THE', 'EXCUSES', 'WERE.'], [1], EXC - .3, { size: 140, dur: WHAT2 - EXC });
  if (t > WHAT2 - .2 && t < END + .2) { chips(t, WHAT2 - .2); sl(['COMMENT', 'YOUR', 'MONTH', '👇'], 0, COMM2 - .1, { size: 100, dur: END - COMM2 + .2 }); }
  bloomCheap(.2); film(t, { vig: .6, grain: .05, leak: t > CLEAR ? .3 * sm((t - CLEAR) / 1.5) : 0, leakCol: '255,180,110', bloom: 0 });
  if (t > END) { g.save(); g.globalAlpha = cl((t - END) / .35) * .66; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); cta(t, t - END); } else captions(t);
  const f = Math.min(1, cl((TOTAL - .1 - t) / .5)); if (f < 1) { g.globalAlpha = 1 - f; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } }
function bolt(x0, y0, x1, y1, t, at, seed) { const k = t - at; if (k < 0 || k > .4) return; g.save(); g.globalAlpha = 1 - k / .4; g.strokeStyle = '#eaf2ff'; g.shadowColor = '#9cc8ff'; g.shadowBlur = 40; g.lineWidth = 9; g.beginPath(); g.moveTo(x0, y0); const n = 12; for (let i = 1; i <= n; i++) { const f = i / n; g.lineTo(lerp(x0, x1, f) + (i < n ? (rnd(seed + i) - .5) * 130 : 0), lerp(y0, y1, f)); } g.stroke(); g.lineWidth = 3; g.shadowBlur = 0; g.stroke(); g.restore(); }
function chips(t, at) { M.forEach((m, i) => { const k = t - at - i * .05; if (k <= 0) return; const e = backOut(cl(k / .3)), col = i % 3, row = Math.floor(i / 3); const x = 210 + col * 330, y = 760 + row * 92; const win = i === WIN; g.save(); g.translate(x, y); g.scale(e, e); g.font = '900 44px Mont'; const w = 270; g.fillStyle = win ? 'rgba(60,40,10,.9)' : 'rgba(6,8,14,.82)'; g.strokeStyle = win ? GOLDA : m.col; g.shadowColor = g.strokeStyle; g.shadowBlur = 12; g.lineWidth = 3; rrect(-w / 2, -36, w, 72, 36); g.fill(); g.stroke(); g.shadowBlur = 0; g.fillStyle = win ? GOLDA : m.col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(win ? '👑 SEP' : m.n, 0, 2); g.restore(); }); }
window.KT = { FIND, DID, COMM1, TWELVE, PLAT, STORM1, R1, PHONEW, JANT, MAYT, R2, DECT, APRT, TWICE, R3, MART, NOVT, MONW, R4, JUNT, FEBT, BLOW, R5, AUGT, OCTT, TWO, STORM, JULT, STOPS, SEPT, HOLDS, BOLT, CLEAR, CROWN, STRONG, EXC, WHAT2, COMM2, END, DROPS };
