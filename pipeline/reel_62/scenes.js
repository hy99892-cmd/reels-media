// reel_62 — Birth Month League: 12 month stickmen on an ice floe in a frozen night sea. 5 excuse rounds
// (I'M TOO TIRED / ONE MORE EPISODE / WHAT IF I FAIL? / EVERYONE ELSE QUIT / NOT TODAY) sink them one by one;
// FEBRUARY (shortest month, red scarf) is one step from the shore when July slips into the water — he turns back and pulls him up.
// ---------- key times ----------
const FIND = wd(0, 0), DID = wd(0, 3), COMM1 = wd(1, 0), TWELVE = wd(2, 0), FLOE = wd(2, 2), NIGHT = wd(2, 5);
const R1 = wd(3, 0), JUNT = wd(3, 5), OCTT = wd(3, 8);
const R2 = wd(4, 0), JANT = wd(4, 5), AUGT = wd(4, 8);
const R3 = wd(5, 0), MAYT = wd(5, 6), NOVT = wd(5, 8);
const R4 = wd(6, 0), MART = wd(6, 5), SEPT = wd(6, 8);
const R5 = wd(7, 0), APRT = wd(7, 4), DECT = wd(7, 7), TWICE = wd(7, 10);
const TWO = wd(8, 0), FEBW = wd(8, 2), SHORTW = wd(8, 4), NOBODY = wd(8, 6);
const STORMT = wd(9, 0), BREAK = wd(9, 3), SLIP = wd(9, 4);
const FEB2 = wd(10, 0), STEPW = wd(10, 3), SHOREW = wd(10, 6), TURNS = wd(10, 8);
const PULLW = wd(11, 1), SHORT2 = wd(12, 1), FARW = wd(12, 5), ALONE = wd(13, 4), WHAT2 = wd(14, 1), COMM2 = wd(14, 4), END = lend(14) + .35;
const TURN = TURNS - .15, RB0 = TURNS + .25, RB1 = RB0 + .55, PULL = PULLW - .05, UP1 = PULL + .8, WALK0 = UP1 + .45, WALK1 = WALK0 + 2.1, CROWN = FARW - .25, DAWN = PULL + .4;
// ---------- months (slots left -> right) ----------
const SP = 88, S0 = .8, GOLDA = '#ffcf5a';
const M = [
  { n: 'FEB', full: 'FEBRUARY', col: '#ffc2dc', acc: 'bow', hair: 'tuft', ty: 'win', a: 1e9, d: 1e9 },
  { n: 'JUL', full: 'JULY', col: '#ffb36b', acc: 'sunhat', hair: null, ty: 'hang', a: 1e9, d: 1e9 },
  { n: 'JAN', col: '#9fd8ff', acc: 'beanie', hair: null, ty: 'phone', a: JANT, d: lend(4) - .05 },
  { n: 'MAR', col: '#9ff0a8', acc: 'cap', hair: null, ty: 'quit', a: MART, d: lend(6) - .05 },
  { n: 'APR', col: '#e3b8ff', acc: 'flower', hair: 'bun', ty: 'snooze', a: APRT, d: DECT + .3 },
  { n: 'MAY', col: '#b6ff7a', acc: 'shades', hair: 'tuft', ty: 'freeze', a: MAYT, d: NOVT + .25 },
  { n: 'JUN', col: '#ffe27a', acc: 'headband', hair: 'spike', ty: 'tired', a: JUNT, d: lend(3) - .05 },
  { n: 'AUG', col: '#ff8a6b', acc: 'headphones', hair: 'tuft', ty: 'phone', a: AUGT, d: lend(4) - .05 },
  { n: 'SEP', col: '#c8d0ff', acc: null, hair: 'spike', ty: 'wave', a: SEPT, d: lend(6) - .05 },
  { n: 'OCT', col: '#ff9d3b', acc: 'leaf', hair: 'tuft', ty: 'tired', a: OCTT, d: lend(3) - .05 },
  { n: 'NOV', col: '#d6b48a', acc: 'glasses', hair: 'spike', ty: 'freeze', a: NOVT, d: lend(5) - .05 },
  { n: 'DEC', col: '#cfe0ff', acc: 'pom', hair: null, ty: 'snooze', a: DECT, d: lend(7) - .1 },
];
const NM = 12, WIN = 0, HNG = 1, XS = i => (i - 5.5) * SP;
const PLL = -760, PR = XS(11) + SP / 2 + 60, XE = XS(0) + SP / 2;      // left piece end, right piece end, FEB's right edge
const SEGD = i => i === HNG ? BREAK : M[i].d;
const DROPS = [...new Set(M.map(m => m.d).filter(d => d < 1e8))].sort((a, b) => a - b);
function alive(t) { return M.filter(m => m.d > t).length; }
const rgbOf = h => { const v = parseInt(h.slice(1), 16); return `${v >> 16},${(v >> 8) & 255},${v & 255}`; };
const WL = GY + 34;   // water line
// ---------- poses ----------
const PZ = {
  sitG: { h: [8, -114], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [18, -60], lh: [34, -42], rh: [40, -40], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  sitPh: { h: [10, -110], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [26, -64], lh: [34, -42], rh: [30, -84], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  sitWave: { h: [6, -114], n: [2, -92], hip: [-8, -24], le: [14, -62], re: [24, -110], lh: [34, -42], rh: [36, -140], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
  lieG: { h: [-66, -22], n: [-44, -22], hip: [24, -18], le: [-16, -40], re: [-12, -6], lh: [-34, -46], rh: [18, -6], lk: [64, -24], rk: [64, -12], lf: [106, -20], rf: [108, -8] },
  slap: { h: [-66, -22], n: [-44, -22], hip: [24, -18], le: [-40, -60], re: [-12, -6], lh: [-30, -92], rh: [18, -6], lk: [64, -24], rk: [64, -12], lf: [106, -20], rf: [108, -8] },
  ear: { h: [6, -168], n: [2, -148], hip: [0, -82], le: [-20, -116], re: [26, -138], lh: [-24, -80], rh: [16, -172], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  hug: { h: [12, -96], n: [4, -76], hip: [-10, -22], le: [20, -58], re: [24, -56], lh: [36, -44], rh: [40, -42], lk: [30, -62], rk: [34, -60], lf: [30, 0], rf: [36, 0] },
  grip: { h: [26, -104], n: [16, -86], hip: [-12, -40], le: [30, -50], re: [36, -46], lh: [40, -6], rh: [48, -4], lk: [20, -34], rk: [-26, -8], lf: [22, 0], rf: [-52, 0] },
  lean: { h: [-22, -162], n: [-16, -142], hip: [0, -80], le: [-30, -118], re: [6, -112], lh: [-30, -150], rh: [10, -84], lk: [-12, -40], rk: [12, -40], lf: [-18, 0], rf: [18, 0] },
  flail: { h: [0, -172], n: [0, -150], hip: [0, -82], le: [-34, -170], re: [36, -168], lh: [-56, -196], rh: [60, -200], lk: [-20, -40], rk: [18, -50], lf: [-34, -6], rf: [26, -12] },
  hang: { h: [0, -158], n: [0, -138], hip: [2, -76], le: [-16, -176], re: [14, -178], lh: [-12, -204], rh: [12, -205], lk: [-4, -38], rk: [12, -40], lf: [-8, 0], rf: [16, 2] },
  hang2: { h: [-6, -160], n: [-2, -138], hip: [6, -76], le: [-18, -178], re: [12, -176], lh: [-12, -204], rh: [12, -205], lk: [14, -40], rk: [-2, -36], lf: [6, -4], rf: [-4, 4] },
  pullK: { h: [26, -128], n: [18, -108], hip: [-8, -52], le: [34, -72], re: [40, -70], lh: [62, -6], rh: [66, -2], lk: [26, -42], rk: [-30, -8], lf: [28, 0], rf: [-60, 0] },
  pullUp: { h: [-12, -150], n: [-10, -130], hip: [-14, -66], le: [12, -102], re: [16, -98], lh: [40, -84], rh: [44, -80], lk: [6, -34], rk: [-30, -30], lf: [20, 0], rf: [-40, 0] },
  look: { h: [-6, -170], n: [-2, -150], hip: [0, -82], le: [-22, -116], re: [20, -116], lh: [-26, -82], rh: [24, -82], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  armUp: { h: [0, -174], n: [0, -152], hip: [0, -84], le: [-24, -118], re: [26, -172], lh: [-26, -84], rh: [34, -212], lk: [-11, -42], rk: [11, -42], lf: [-17, 0], rf: [17, 0] },
};
// ---------- sinking ----------
function segOff(i, t) { const d = SEGD(i), k = t - d; if (k <= 0) return null; return { dy: 260 * k * k + 60 * k, rot: (rnd(i * 7) - .5) * 1.1 * k, dx: (rnd(i * 3) - .5) * 40 * k }; }
// ---------- FEB + JUL paths ----------
const XLD = PLL + 45, XP = XE - 66 * S0;
function febState(t) { let x = XS(0), face = 0, p = idle2(t + 3, 1), mood = 'neutral', extra = {};
  const W0 = NOBODY - .2, W1 = STEPW + .1;
  if (t < W0) { if (t > TWO - .2) { mood = 'determined'; face = -.2; } if (t < R1) mood = 'smile'; }
  else if (t < W1) { const u = (t - W0) / (W1 - W0); x = lerp(XS(0), XLD, u); face = -1; const ph = (XS(0) - x) / (S0 * 53) * 6.283; p = gait(ph, .2); if (t > STORMT) p = mix(p, PZ.lean, .45); mood = 'determined'; if (t > SLIP + .1) { mood = 'shock'; } }
  else if (t < TURN) { x = XLD; face = -1; p = mix(idle2(t), PZ.look, sm((t - W1) / .4)); mood = 'shock'; extra.look = [1.5, 0]; }
  else if (t < RB0) { x = XLD; const k = sm((t - TURN) / .35); face = k > .5 ? 1 : -1; p = mix(PZ.look, K.crouch, k); mood = 'determined'; }
  else if (t < RB1) { const k = (t - RB0) / (RB1 - RB0); const e = k * k * (3 - 2 * k); x = lerp(XLD, XP, e); face = 1; p = gait((t - RB0) * 16, .9); mood = 'determined'; }
  else if (t < WALK0) { x = XP; face = 1; const k1 = sm((t - RB1) / .25), k2 = sm((t - PULL - .1) / .6), k3 = sm((t - UP1) / .35);
    p = mix(mix(mix(gait(5, .85), PZ.pullK, k1), PZ.pullUp, k2), idle2(t), k3); mood = k3 > .3 ? 'smile' : 'determined'; if (k3 > .5) face = .3; }
  else { const u = cl((t - WALK0) / (WALK1 - WALK0)); x = lerp(XP, -905, u); const w = t < WALK1; face = w ? -1 : .2; p = w ? gait((t - WALK0) * 11, .25) : idle2(t); mood = 'smile';
    if (!w) { p = mix(gait((WALK1 - WALK0) * 11, .25), idle2(t), sm((t - WALK1) / .4)); if (t > ALONE - .5 && t < WHAT2 + .4) p = mix(p, PZ.armUp, sm((t - ALONE + .5) / .5) * (1 - sm((t - WHAT2) / .4))); } }
  return { x, face, p, mood, extra, dy: 0 }; }
function julState(t) { let x = XS(1), face = 0, p = idle2(t + 7, 1), mood = 'neutral', extra = {}, dy = 0;
  if (t < R1) mood = 'happy';
  if (t > TWO - .2) { mood = 'determined'; face = -.2; }
  if (t > STORMT && t < SLIP - .15) { p = tremble(mix(idle2(t), PZ.grip, sm((t - STORMT) / .4)), t, 2); mood = 'shock'; face = -1; }
  if (t >= SLIP - .15 && t < PULL) { const k = sm((t - SLIP + .15) / .3); x = lerp(XS(1), XE + 16, k); const dk = cl((t - SLIP) / .25); dy = 205 * S0 * dk * dk + (dk >= 1 ? Math.sin((t - SLIP) * 9) * 4 * Math.exp(-(t - SLIP) * 2) : 0);
    p = dk >= 1 ? mix(PZ.hang, PZ.hang2, .5 + .5 * Math.sin(t * 6)) : mix(PZ.flail, PZ.hang, dk); face = -1; mood = 'shock'; }
  else if (t >= PULL && t < WALK0) { const k = sm((t - PULL) / .8); x = lerp(XE + 16, XE - 18, sm((k - .4) / .6)); dy = 205 * S0 * (1 - k); p = mix(mix(PZ.hang, K.crouch, sm(k / .7)), idle2(t), sm((k - .7) / .3)); face = -1; mood = k > .8 ? 'smile' : 'shock'; if (t > UP1 + .3) face = -.3; }
  else if (t >= WALK0) { const u = cl((t - WALK0 - .15) / (WALK1 - WALK0)); x = lerp(XE - 18, -830, u); const w = t < WALK1 + .15; face = w ? -1 : -.2; p = w ? gait((t - WALK0) * 11 + 2.5, .25) : mix(gait((WALK1 - WALK0) * 11 + 2.5, .25), idle2(t + 3), sm((t - WALK1 - .15) / .4)); mood = 'smile';
    if (!w && t > ALONE - .5 && t < WHAT2 + .4) p = mix(p, PZ.armUp, sm((t - ALONE + .4) / .5) * (1 - sm((t - WHAT2) / .4))); }
  return { x, face, p, mood, extra, dy }; }
// ---------- background ----------
function bgSky(t) { const dawn = sm((t - DAWN) / 2.5), storm = sm((t - STORMT + .4) / .6) * (1 - sm((t - PULL) / 1.2));
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0); const old = GY5; GY5 = 1290; skyMix('night', 'dawn', dawn * .8); GY5 = old;
  if (storm > 0) { g.fillStyle = `rgba(6,8,16,${.55 * storm})`; g.fillRect(0, 0, W, H); }
  stars5(t, (1 - dawn) * (1 - storm) * .8, 140);
  // aurora ribbons
  const au = (1 - dawn * .85) * (1 - storm * .8); if (au > 0) { g.save(); g.globalCompositeOperation = 'lighter';
    for (let r = 0; r < 3; r++) { const base = 330 + r * 120, col = r === 1 ? '120,255,190' : r === 2 ? '160,120,255' : '90,230,210';
      for (let x = -40; x < W + 40; x += 6) { const xx = x - CAM.fx * .04 * (r + 1); const y = base + Math.sin(xx * .006 + t * .35 + r * 2) * 70 + Math.sin(xx * .017 - t * .5 + r) * 22; const hgt = 150 + 90 * Math.sin(xx * .01 + t * .6 + r * 3);
        const q = g.createLinearGradient(0, y - hgt, 0, y); q.addColorStop(0, `rgba(${col},0)`); q.addColorStop(.75, `rgba(${col},${.03 * au})`); q.addColorStop(1, `rgba(${col},${.07 * au})`); g.fillStyle = q; g.fillRect(x, y - hgt, 7, hgt); } }
    g.restore(); }
  if (dawn > 0) sun5(W * .8, 1290 - dawn * 420, 60, dawn, t); else moon(860, 560, 38, .85 * (1 - storm));
  // distant icebergs on the horizon (parallax)
  const hz = 1290; [[.05, 'rgba(150,175,215,', 90, 11], [.1, 'rgba(110,135,180,', 60, 23]].forEach(([par, col, amp, sd]) => { g.fillStyle = col + (dawn > .3 ? .5 : .35) + ')'; g.beginPath(); g.moveTo(-50, hz);
    for (let x = -50; x <= W + 60; x += 20) { const xx = x + CAM.fx * par; const q = Math.floor(xx / 160); const on = rnd(q + sd) > .5 ? 1 : 0; const f = (xx % 160 + 160) % 160 / 160; g.lineTo(x, hz - on * amp * (.5 + rnd(q + sd * 3) * .5) * Math.sin(f * Math.PI)); } g.lineTo(W + 60, hz); g.closePath(); g.fill(); });
  // storm clouds
  if (storm > 0) for (let i = 0; i < 12; i++) { const x = ((rnd(i) * 1600 + t * 60) % 1600) - 260, y = 220 + rnd(i + 4) * 380, r = 220 + rnd(i + 8) * 200; const q = g.createRadialGradient(x, y, 10, x, y, r); q.addColorStop(0, `rgba(60,66,96,${.45 * storm})`); q.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); }
  const lf = Math.floor(t * 2.3); if (storm > .3 && rnd(lf * 13) > .7 && (t * 2.3) % 1 < .18) glowDot(rnd(lf) * W, 300 + rnd(lf + 2) * 300, 420, '170,190,255', .35);
  g.restore(); }
// deep water behind everything (world)
function seaBack(t) { const dawn = sm((t - DAWN) / 2.5); const q = g.createLinearGradient(0, WL, 0, WL + 900); q.addColorStop(0, dawn > .3 ? '#3a3050' : '#0d1a30'); q.addColorStop(1, '#02050b'); g.fillStyle = q; g.fillRect(-4000, WL, 8000, 3000);
  // moving wave streaks
  g.save(); for (let i = 0; i < 70; i++) { const y = WL + 8 + Math.pow(rnd(i + 3), 1.6) * 600, x = ((rnd(i) * 3000 + t * (25 + rnd(i + 1) * 30)) % 3000) - 1500 + CAM.fx; const w = 40 + rnd(i + 5) * 120; g.globalAlpha = .25 * (1 - (y - WL) / 650); g.strokeStyle = dawn > .3 ? '#ffc890' : '#8fb8ff'; g.lineWidth = 2; g.beginPath(); g.moveTo(x, y); g.lineTo(x + w, y); g.stroke(); } g.restore();
  // moon / sun reflection column
  const rx = CAM.fx + ((dawn > 0 ? W * .8 : 860) - W / 2) / CAM.z; g.save(); g.globalCompositeOperation = 'lighter'; for (let k = 0; k < 18; k++) { const y = WL + 10 + k * 26, w = 30 + k * 8 + Math.sin(t * 2 + k) * 10; g.fillStyle = dawn > 0 ? `rgba(255,190,120,${.16 * (1 - k / 18)})` : `rgba(200,215,255,${.1 * (1 - k / 18)})`; g.fillRect(rx - w / 2 + Math.sin(t * 1.3 + k * 2) * 12, y, w, 4); } g.restore(); }
// translucent water in front (submerges what is below WL)
function seaFront(t) { const dawn = sm((t - DAWN) / 2.5); const q = g.createLinearGradient(0, WL, 0, WL + 380); q.addColorStop(0, `rgba(${dawn > .3 ? '40,34,60' : '10,24,46'},.42)`); q.addColorStop(.4, `rgba(${dawn > .3 ? '24,20,40' : '6,14,30'},.78)`); q.addColorStop(1, 'rgba(2,5,11,.95)'); g.fillStyle = q; g.fillRect(-4000, WL, 8000, 3000);
  g.save(); g.strokeStyle = dawn > .3 ? 'rgba(255,210,160,.55)' : 'rgba(170,205,255,.5)'; g.lineWidth = 2.5; g.shadowColor = g.strokeStyle; g.shadowBlur = 8; g.beginPath(); for (let x = CAM.fx - 1200; x <= CAM.fx + 1200; x += 12) { const y = WL + Math.sin(x * .03 + t * 2.4) * 3 + Math.sin(x * .011 - t * 1.3) * 3; x === CAM.fx - 1200 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke(); g.restore(); }
// ---------- ice ----------
function depthAt(x) { const u = (x + 90) / 700; return 110 + 300 * Math.pow(Math.max(0, 1 - u * u), .8) + (rnd(Math.floor((x + 1000) / 23)) - .5) * 30; }
function iceSeg(x0, x1, t, off, crack, gold, sh = 0) { g.save(); if (off) { const cx = (x0 + x1) / 2; g.translate(cx + off.dx, GY + off.dy); g.rotate(off.rot); g.translate(-cx, -GY); }
  g.beginPath(); g.moveTo(x0, GY); g.lineTo(x1, GY); for (let x = x1; x >= x0 - 1; x -= 22) g.lineTo(x, GY + (sh ? sh : depthAt(x))); g.closePath();
  const q = g.createLinearGradient(0, GY, 0, GY + 360); q.addColorStop(0, gold > .3 ? '#fff1dc' : '#e6f3ff'); q.addColorStop(.1, gold > .3 ? '#c9a8a0' : '#9cc6ea'); q.addColorStop(.35, '#3b6a96'); q.addColorStop(1, '#0c1d33'); g.fillStyle = q; g.fill();
  g.save(); g.clip(); g.strokeStyle = 'rgba(255,255,255,.35)'; g.lineWidth = 2; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(x0, GY + 14 + k * 9); g.lineTo(x1, GY + 14 + k * 9 + (rnd(x0 + k) - .5) * 10); g.stroke(); }
  if (crack > 0) { g.strokeStyle = `rgba(255,70,50,${crack})`; g.shadowColor = '#ff3b2f'; g.shadowBlur = 16; g.lineWidth = 4; [x0 + 2, x1 - 2].forEach(xx => { g.beginPath(); g.moveTo(xx, GY); for (let k = 1; k <= 6; k++) g.lineTo(xx + (rnd(xx + k * 3) - .5) * 18, GY + k * 55 * crack); g.stroke(); }); }
  g.restore();
  g.strokeStyle = gold > 0 ? `rgba(255,${lerp(235, 210, gold) | 0},${lerp(255, 150, gold) | 0},.95)` : 'rgba(225,242,255,.95)'; g.lineWidth = 4; g.shadowColor = gold > 0 ? 'rgba(255,190,90,.9)' : 'rgba(160,210,255,.9)'; g.shadowBlur = 16; g.beginPath(); g.moveTo(x0, GY); g.lineTo(x1, GY); g.stroke();
  // snow caps
  g.fillStyle = 'rgba(255,255,255,.85)'; g.shadowBlur = 0; for (let x = x0 + 8; x < x1 - 8; x += 26) { g.beginPath(); g.ellipse(x + rnd(x) * 10, GY - 2, 9 + rnd(x + 1) * 7, 3.5, 0, 0, 7); g.fill(); }
  g.restore(); }
function shoreX(t) { return lerp(-2300, PLL - 4, sm((t - TWO) / (FEB2 - TWO))); }
function shore(t) { const sx = shoreX(t), gold = sm((t - DAWN) / 2); if (sx < CAM.fx - 1400) return;
  g.save(); g.beginPath(); g.moveTo(sx - 2500, GY - 6); g.lineTo(sx - 40, GY - 6); g.quadraticCurveTo(sx, GY - 4, sx + 4, GY + 40); g.lineTo(sx - 10, GY + 520); g.lineTo(sx - 2500, GY + 520); g.closePath();
  const q = g.createLinearGradient(0, GY - 10, 0, GY + 400); q.addColorStop(0, gold > .3 ? '#fff0d8' : '#eaf6ff'); q.addColorStop(.12, gold > .3 ? '#d0aa98' : '#a8cdee'); q.addColorStop(1, '#0e2038'); g.fillStyle = q; g.fill();
  g.strokeStyle = gold > 0 ? 'rgba(255,220,160,.95)' : 'rgba(230,245,255,.95)'; g.lineWidth = 4; g.shadowColor = g.strokeStyle; g.shadowBlur = 14; g.beginPath(); g.moveTo(sx - 2500, GY - 6); g.lineTo(sx - 40, GY - 6); g.stroke(); g.restore();
  // hills of the shore behind + a warm lantern hut
  g.save(); g.fillStyle = gold > .3 ? '#7a5a6e' : '#1e3354'; g.beginPath(); g.moveTo(sx - 2500, GY - 6); g.quadraticCurveTo(sx - 900, GY - 300, sx - 300, GY - 6); g.closePath(); g.fill(); g.restore();
  const hx = sx - 330; g.save(); g.fillStyle = '#16202e'; g.strokeStyle = 'rgba(255,200,130,.8)'; g.lineWidth = 3; g.beginPath(); g.moveTo(hx - 70, GY - 6); g.lineTo(hx - 70, GY - 90); g.lineTo(hx, GY - 150); g.lineTo(hx + 70, GY - 90); g.lineTo(hx + 70, GY - 6); g.closePath(); g.fill(); g.stroke(); g.fillStyle = '#ffcf7a'; g.shadowColor = '#ffb050'; g.shadowBlur = 30; g.fillRect(hx - 18, GY - 70, 36, 30); g.restore();
  glowDot(hx, GY - 60, 260, '255,190,110', .4 + .05 * Math.sin(t * 5)); }
function floe(t) { const gold = sm((t - DAWN) / 1.5);
  glowDot(-90, GY + 60, 600, gold > .3 ? '255,190,110' : '120,180,255', .12);
  iceSeg(PLL, XS(0) - SP / 2, t, null, 0, gold);
  const rk = segOff(11, t); iceSeg(XS(11) + SP / 2, PR, t, rk, 0, gold);
  for (let i = 0; i < NM; i++) { const off = segOff(i, t); if (off && off.dy > 1800) continue; const d = SEGD(i); const cr = d < 1e8 ? cl((t - (d - .45)) / .4) : 0; iceSeg(XS(i) - SP / 2 - .5, XS(i) + SP / 2 + .5, t, off, t > d - .45 ? cr : 0, gold);
    if (off && off.dy < 60) splash(XS(i), WL, (t - d) / .8); } }
function splash(x, y, k) { if (k < 0 || k > 1) return; g.save(); g.fillStyle = 'rgba(210,235,255,.8)'; for (let i = 0; i < 12; i++) { const an = -Math.PI * (.15 + .7 * rnd(i + x)), v = 120 + rnd(i * 3 + x) * 160; const px = x + Math.cos(an) * v * k, py = y + Math.sin(an) * v * k + 300 * k * k; g.globalAlpha = (1 - k) * .8; g.beginPath(); g.arc(px, py, 3 + rnd(i) * 4, 0, 7); g.fill(); }
  g.globalAlpha = (1 - k) * .6; g.strokeStyle = '#cfe6ff'; g.lineWidth = 3; g.beginPath(); g.ellipse(x, y + 4, 40 + k * 110, 6 + k * 8, 0, 0, 7); g.stroke(); g.restore(); }
// ---------- one month ----------
function drawMonth(i, t) { const m = M[i]; let x = XS(i), y = GY, s = S0, p, face = 0, mood = 'neutral', extra = {}, rot = 0, a = 1; const k = t - m.a, fk = t - m.d, fail = t > m.d;
  let st = null; if (i === WIN) st = febState(t); if (i === HNG) st = julState(t);
  if (st) { x = st.x; face = st.face; p = st.p; mood = st.mood; extra = st.extra; y += st.dy; }
  else { p = idle2(t * (1 + rnd(i) * .3) + i * 1.3, 1); if (t < R1) { mood = i % 3 ? 'neutral' : 'smile'; extra.look = [Math.sin(t * .7 + i) * 1.5, 0]; } }
  const T = m.ty;
  if (!st && k > 0) {
    if (T === 'phone') { p = mix(p, PZ.sitPh, sm(k / .4)); extra.look = [1, 2]; face = .4; }
    else if (T === 'snooze') { const sl = (i === 11 && t > TWICE - .2 && t < TWICE + .6) || (t > m.a + .1 && t < m.a + .5); p = mix(p, sl ? PZ.slap : PZ.lieG, sm(k / .45)); mood = 'tired'; extra.blink = 1; }
    else if (T === 'quit') { p = mix(p, PZ.sitG, sm(k / .4)); mood = 'sad'; }
    else if (T === 'wave') { p = mix(p, k > .5 ? mix(PZ.sitG, PZ.sitWave, .5 + .5 * Math.sin(k * 7)) : PZ.sitG, sm(k / .4)); mood = 'calm'; }
    else if (T === 'freeze') { p = tremble(p, t, 1.6 * (1 - sm(k / 1.2))); mood = 'shock'; extra.look = [1.5, -1]; }
    else if (T === 'tired') { p = mix(p, PZ.lieG, sm((k - .15) / .45)); mood = 'tired'; extra.blink = k > .6 ? 1 : 0; }
  }
  let col = m.col, greyK = 0, iceK = 0;
  if (fail) { greyK = sm((fk - .4) / .8); const off = segOff(i, t); y += off.dy; x += off.dx; rot = off.rot * .8; if (T === 'freeze') { } else if (T === 'quit' || T === 'wave') p = mix(p, PZ.flail, sm(fk / .3)); if (fk > .2 && T !== 'freeze') { mood = 'shock'; extra.blink = 0; } a = 1 - sm((fk - 1.0) / .3); }
  if (T === 'freeze' && k > .3) iceK = sm((k - .3) / .7);
  if (greyK > 0 || iceK > 0) { const c0 = rgbOf(m.col).split(',').map(Number); const tg = iceK > 0 ? [150, 200, 255] : [120, 124, 140]; const kk = Math.max(greyK, iceK * .8); col = `rgb(${lerp(c0[0], tg[0], kk) | 0},${lerp(c0[1], tg[1], kk) | 0},${lerp(c0[2], tg[2], kk) | 0})`; }
  if (a <= 0) return null;
  g.save(); g.globalAlpha *= a; if (rot) { g.translate(x, y - 90 * s); g.rotate(rot); g.translate(-x, -(y - 90 * s)); }
  if (i === WIN && t > TURN && t < UP1 + 1.2) aura(x, y, s, t, sm((t - TURN) / .4) * (1 - sm((t - UP1) / 1.2)) * (t > PULL ? 1.3 : .8), '255,200,90');
  const wind = t > STORMT - .3 && t < PULL ? 1.3 : .3;
  fig3(x, y, s, p, { hair: m.hair, mood, face, t, color: col, glow: `rgba(${greyK > .5 ? '150,150,170' : iceK > .5 ? '160,210,255' : rgbOf(m.col)},.8)`, accent: i === WIN ? '#ff3b2f' : undefined, wind, ...extra });
  accessory(m, x, y, s, p, face, greyK > .5 ? '#9a9caa' : iceK > .5 ? '#bfe0ff' : undefined);
  if (iceK > 0) { g.save(); g.globalAlpha *= iceK * .55; g.fillStyle = 'rgba(190,225,255,.35)'; g.strokeStyle = 'rgba(220,240,255,.9)'; g.lineWidth = 2; g.beginPath(); g.moveTo(x - 34 * s, y); g.lineTo(x - 40 * s, y - 120 * s); g.lineTo(x - 20 * s, y - 205 * s); g.lineTo(x + 22 * s, y - 210 * s); g.lineTo(x + 40 * s, y - 110 * s); g.lineTo(x + 34 * s, y); g.closePath(); g.fill(); g.stroke(); g.restore(); }
  if (T === 'phone' && k > .25) { const fl = face < -.3 ? -1 : 1, hx = x + p.rh[0] * s * fl, hy = y + p.rh[1] * s; phone(hx + 3, hy - 8, .62, .15, { screen: 1, t }); glowDot(hx, hy - 12, 120, '140,180,255', .6);
    // "NEXT EPISODE" play badge
    if (!fail) { const bk = cl((k - .3) / .3); g.save(); g.globalAlpha *= bk; g.translate(hx + 6, hy - 70); g.fillStyle = 'rgba(10,14,24,.85)'; g.strokeStyle = '#9fd8ff'; g.lineWidth = 2; rrect(-30, -18, 60, 36, 10); g.fill(); g.stroke(); g.fillStyle = '#ff3b2f'; g.beginPath(); g.moveTo(-8, -10); g.lineTo(12, 0); g.lineTo(-8, 10); g.closePath(); g.fill(); g.restore(); } }
  if (T === 'tired' && k > .6 && !fail) { g.save(); g.font = '900 26px Mont'; g.fillStyle = '#cfe0ff'; for (let q = 0; q < 3; q++) { const u = ((t * .6 + q / 3) % 1); g.globalAlpha = (1 - u) * .8; g.fillText('z', x - 40 + u * 30 + q * 6, y - 60 - u * 90); } g.restore(); }
  if (i === WIN && t > CROWN - .2) { const [hx, hy] = [x + p.h[0] * s * (face < -.3 ? -1 : 1), y + p.h[1] * s]; const dk = sm((t - CROWN + .2) / .9); crownD(hx, lerp(hy - 420, hy - 18 * s, dk), .9, cl((t - CROWN + .2) / .3), t); if (dk >= 1 && t < CROWN + 1.6) shock(hx, hy - 20, (t - CROWN - .7) / .8, '255,220,150', 260); }
  g.restore();
  return [x, y, a]; }
// labels
function label(txt, x, y, s, a, { col = '#fff', out = 0, pop = 0, gold = 0, edge = '#fff' } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); const sc = (1 + .35 * pop) * s; g.scale(sc, sc); g.font = '900 30px Mont'; const w = g.measureText(txt).width + 24;
  g.fillStyle = gold ? 'rgba(60,40,10,.92)' : 'rgba(6,8,14,.88)'; g.strokeStyle = gold ? GOLDA : out ? 'rgba(150,150,160,.6)' : edge; g.lineWidth = 3; g.shadowColor = g.strokeStyle; g.shadowBlur = out ? 0 : 10; rrect(-w / 2, -22, w, 44, 22); g.fill(); g.stroke(); g.shadowBlur = 0;
  g.fillStyle = gold ? GOLDA : out ? '#7c8090' : col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(txt, 0, 2);
  if (out) { g.strokeStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 10; g.lineWidth = 4; g.beginPath(); g.moveTo(-w / 2 + 6, 2); g.lineTo(-w / 2 + 6 + (w - 12) * cl(out), 2); g.stroke(); } g.restore(); }
// ---------- camera ----------
let CAM = { fx: 0, fy: 1175, z: .95 };
const fo = l => l.reduce((s, i) => s + XS(i), 0) / l.length;
function camAt(t) {
  const keys = [[0, -25, .9], [COMM1, -25, .92], [TWELVE, -25, .9], [NIGHT, -40, .95],
    [R1 - .1, fo([6, 9]), 1.25], [JUNT, XS(6) + 40, 1.6], [OCTT - .2, XS(6) + 40, 1.55], [OCTT + .3, XS(9) + 40, 1.6], [lend(3) + .3, fo([6, 9]), 1.3],
    [R2 - .1, fo([2, 7]), 1.15], [JANT, XS(2), 1.65], [AUGT - .3, XS(2), 1.6], [AUGT + .2, XS(7), 1.65], [lend(4) + .3, fo([2, 7]), 1.25],
    [R3 - .1, fo([5, 10]), 1.2], [MAYT, XS(5), 1.6], [NOVT - .2, XS(5), 1.55], [NOVT + .3, XS(10), 1.6], [lend(5) + .3, fo([5, 10]), 1.2],
    [R4 - .1, fo([3, 8]), 1.15], [MART, XS(3), 1.6], [SEPT - .2, XS(3), 1.5], [SEPT + .3, XS(8), 1.6], [lend(6) + .3, fo([3, 8]), 1.15],
    [R5 - .1, fo([4, 11]), 1.05], [APRT, XS(4), 1.55], [DECT - .2, XS(4), 1.5], [DECT + .3, XS(11), 1.6], [lend(7) + .3, fo([4, 11]), 1.05],
    [TWO, fo([0, 1]), 1.55], [FEBW, XS(0), 1.85], [NOBODY + .3, XS(0) - 60, 1.6], [STORMT, (XS(1) + PLL) / 2, 1.35], [BREAK, XS(1) - 40, 1.55], [SLIP + .4, XE - 40, 1.75],
    [FEB2, PLL - 20, 1.45], [SHOREW + .2, PLL - 60, 1.55], [TURN, XLD + 40, 1.75], [RB1, (XP + XE) / 2, 2.0], [UP1, (XP + XE) / 2, 2.05], [WALK0 + .3, (XP + XE) / 2 - 80, 1.6],
    [WALK1, -870, 1.75], [FARW + .3, -870, 2.0], [ALONE, -870, 1.85], [WHAT2, -870, 1.1], [END, -620, .9]];
  let fx = keys[0][1], z = keys[0][2]; for (let i = 0; i < keys.length - 1; i++) { const [a, x0, z0] = keys[i], [b, x1, z1] = keys[i + 1]; if (t >= a && t <= b) { const u = sm((t - a) / (b - a)); fx = lerp(x0, x1, u); z = lerp(z0, z1, u); } } if (t > keys[keys.length - 1][0]) { fx = keys[keys.length - 1][1]; z = keys[keys.length - 1][2]; }
  return { fx, fy: GY - 290 / z, z }; }
// ---------- snow ----------
function snow(t, a, n, storm) { if (a <= 0) return; g.save(); g.fillStyle = '#eef4ff'; for (let i = 0; i < n; i++) { const sp = 60 + rnd(i + 2) * 90 + storm * 600, sx = -40 - storm * 900; const x = ((rnd(i) * 1300 + t * sx + Math.sin(t * .8 + i) * 30 - CAM.fx * .3) % 1300 + 1300) % 1300 - 110, y = ((rnd(i + 5) * 2100 + t * sp) % 2100) - 90; g.globalAlpha = a * (.4 + rnd(i + 9) * .6); const r = 1.5 + rnd(i + 3) * 3.5;
  if (storm > .3) { g.strokeStyle = '#eef4ff'; g.lineWidth = r * .8; g.beginPath(); g.moveTo(x, y); g.lineTo(x + storm * 26, y - storm * 14); g.stroke(); } else { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); } } g.restore(); }
// ---------- render ----------
function render(t) { SHAKE = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  [R1, R2, R3, R4, R5].forEach(a => impact(t, a - .05, 12, .35)); DROPS.forEach(d => impact(t, d, 9, .3)); impact(t, STORMT, 18, .5); impact(t, BREAK, 26, .5); impact(t, PULL + .6, 14, .4);
  CAM = camAt(t); bgSky(t);
  const storm = sm((t - STORMT + .4) / .5) * (1 - sm((t - PULL) / .8));
  cam5(t, { z: CAM.z, x: CAM.fx, y: CAM.fy, roll: storm * Math.sin(t * 1.4) * .02 });
  seaBack(t); shore(t); floe(t);
  // props behind
  if (t > R5 - .2 && t < lend(7) + .6) { [[11, DECT], [4, APRT]].forEach(([i, a0]) => { const k = t - (R5 + (i === 4 ? .25 : .5)); if (k > 0 && t < M[i].d + .2) { const off = segOff(i, t); alarmClock(XS(i) + (i === 11 ? -60 : 60), GY - 300 - Math.sin(t * 3 + i) * 6 + (off ? off.dy : 0), .85, t, t < a0 + .1 || (i === 11 && t > TWICE - .3 && t < TWICE + .2), cl(k / .25)); } }); }
  // figures
  const pos = []; for (let i = NM - 1; i >= 0; i--) pos[i] = drawMonth(i, t);
  // fear whispers (round 3) around MAY / NOV
  if (t > R3 + .2 && t < lend(5) + .3) { const W3 = ['WHAT IF...?', "YOU'LL FALL", 'TOO RISKY', 'NOT READY', 'THEY\'LL LAUGH', 'STAY STILL']; W3.forEach((w, q) => { const tgt = q % 2 ? 10 : 5, k0 = R3 + .3 + q * .28, k = t - k0; if (k <= 0) return; const bx = XS(tgt) + (q % 3 - 1) * 100 + Math.sin(t * 2 + q) * 8, by = GY - 262 - (q % 3) * 50 + Math.cos(t * 1.7 + q) * 8; const gone = sm((t - lend(5) + .2) / .4); bubble(w, bx, by, k, XS(tgt), GY - 170, { kind: 'angry', size: 25, maxW: 220, out: 1 - gone }); }); }
  // EVERYONE ELSE QUIT: ghost silhouettes walking away in the sea fog (round 4)
  if (false) { const a = sm((t - R4 - .2) / .4) * (1 - sm((t - lend(6)) / .5)); g.save(); g.globalAlpha = a * .35; for (let q = 0; q < 5; q++) { const gx = fo([3, 8]) - 250 + q * 120 + (t - R4) * 18, gy = GY - 330; fig3(gx, gy, .45, gait((t - R4) * 6 + q, .1), { color: '#8a8ea0', glow: 'rgba(140,140,160,.5)', face: 1, t }); } g.restore(); }
  // hands-grip glow / pull shock
  if (t > SLIP + .2 && t < PULL + .7) glowDot(XE + 6, GY, 46, '255,230,200', .5);
  if (t > PULL + .4 && t < PULL + 1.3) shock(XE - 10, GY - 80, (t - PULL - .4) / .9, '255,215,140', 380);
  // labels
  for (let i = 0; i < NM; i++) { const m = M[i], P_ = pos[i]; if (!P_) continue; let [x, y, a] = P_; const fail = t > m.d; const row = i % 2;
    if (fail) { x = XS(i); y = GY; }
    if ((i === WIN || i === HNG) && t > TWO - .3) continue;
    const ly = GY - (172 * S0 + 52 + row * 54); const pop = Math.max(0, 1 - Math.abs(t - (COMM1 + i * .09)) / .18) + Math.max(0, 1 - Math.abs(t - m.a) / .2);
    const outK = fail ? cl((t - m.d) / .3) : 0; const la = fail ? 1 - sm((t - m.d - .35) / .3) : 1;
    label(m.n, x, ly, Math.min(1.2, 1 / Math.max(.75, CAM.z)) * 1.08, la, { out: outK, pop: Math.min(1, pop), col: m.col, edge: m.col }); }
  // FEB / JUL full-name labels after TWO
  if (t > TWO - .3) { [[WIN, 0], [HNG, 1]].forEach(([i, r]) => { const P_ = pos[i]; if (!P_) return; let [x, y] = P_; const m = M[i]; const hang = i === HNG && t > SLIP - .1 && t < UP1 + .2; const ly = (hang ? GY - 70 : y - 172 * S0 - (i === WIN ? 105 : 52)) - (i === WIN && t > CROWN ? 40 : 0); const lx = hang ? x + 70 : x;
    const a = sm((t - TWO + .3) / .3) * (1 - sm((t - WHAT2 + .3) / .3)); const gold = i === WIN && t > CROWN + .3; label(m.full, lx, ly, 1 / CAM.z * 1.05, a, { col: m.col, edge: m.col, gold, pop: Math.max(0, 1 - Math.abs(t - (i === WIN ? FEBW : SLIP)) / .25) }); }); }
  // storm FX in world
  if (t > STORMT - .2 && t < PULL + .3) { bolt(XS(1) + 300, CAM.fy - 1300, XS(1) + 180, GY, t, STORMT - .05, 3); bolt(XS(1) - 60, CAM.fy - 1300, XS(1), GY, t, BREAK - .08, 9); bolt(XLD - 300, CAM.fy - 1300, XLD - 220, GY, t, TURNS - .1, 17); }
  if (t > TURN && t < RB1) charge(XLD, GY - 110, (t - TURN) / .9, '255,220,140', 30);
  seaFront(t);
  g.restore();
  // screen-space weather
  { const calm = 1 - sm((t - DAWN) / 1.5); snow(t, .55 * calm + .45 * storm, 70 + 110 * storm, storm); if (storm > 0) speedLines(t, .14 * storm, W * 1.2, H * .4, '220,230,255'); }
  [STORMT - .05, TURNS - .1].forEach(a => flash(t, a, .25, .45, '210,225,255')); flash(t, BREAK - .08, .4, .7, '235,240,255'); flash(t, CROWN + .7, .5, .3, '255,220,160');
  [R1, R2, R3, R4, R5, STORMT].forEach(a => zoomBlur(t, a - .05, .22, .1)); whip(t, TWO - .2, .2, -1);
  { const pg = g.createLinearGradient(0, 1440, 0, H); pg.addColorStop(0, 'rgba(0,0,0,0)'); pg.addColorStop(1, `rgba(0,0,0,${.72 + .18 * sm((t - DAWN) / 1.5)})`); g.fillStyle = pg; g.fillRect(0, 1440, W, H - 1440); }
  // LEFT counter
  if (t > TWELVE - .3 && t < SHORT2 - .3) { const n = alive(t), lastE = DROPS.filter(e => e <= t).pop() || -9, pop = Math.max(0, 1 - (t - lastE) / .35); g.save(); g.globalAlpha = cl((t - TWELVE + .3) / .4) * (1 - sm((t - SHORT2 + .7) / .4)); g.translate(W / 2, 1545); g.scale(1 + pop * .35, 1 + pop * .35); g.font = '900 78px Mont'; g.textAlign = 'right'; g.textBaseline = 'middle'; g.fillStyle = n <= 2 ? GOLDA : '#ff3b2f'; g.shadowColor = g.fillStyle; g.shadowBlur = 30; g.fillText(String(n), -10, 0); g.textAlign = 'left'; g.fillStyle = '#fff'; g.shadowColor = 'rgba(0,0,0,.8)'; g.fillText('LEFT', 10, 0); g.restore(); }
  // kinetic text
  const sl = (w, red, at, o = {}) => slamL(w, red, t, at, { y: 1700, size: 120, ...o });
  if (t < TWELVE - .3) { sl(['FIND', 'YOUR', 'MONTH.'], 2, -.15, { size: 140, dur: DID - .3 + .15, out: .08 }); if (t > DID - .2) sl(['DID', 'YOU', 'SURVIVE?'], 2, DID - .2, { size: 130, dur: COMM1 - DID - .1, out: .08 }); if (t > COMM1 - .15) sl(['COMMENT', 'YOUR', 'MONTH', '👇'], 0, COMM1 - .15, { size: 100, dur: TWELVE - COMM1 - .3 }); }
  if (t > TWELVE - .1 && t < R1 - .3) sl(['12', 'MONTHS.', '1', 'ICE', 'FLOE.'], [0, 4], TWELVE - .1, { size: 100, dur: R1 - TWELVE - .45 });
  const rs = [[["I'M", 'TOO', 'TIRED'], [2], R1, lend(3) + .5], [['ONE', 'MORE', 'EPISODE'], [2], R2, lend(4) + .5], [['WHAT', 'IF', 'I', 'FAIL?'], [3], R3, lend(5) + .5], [['EVERYONE', 'ELSE', 'QUIT'], [2], R4, lend(6) + .5], [['NOT', 'TODAY'], [1], R5, lend(7) + .5]];
  rs.forEach(([w, red, a, b], k) => { if (t > a - .15 && t < b) { const kk = t - a; if (kk < 1.0) sl(['ROUND', String(k + 1)], 1, a - .15, { size: 130, dur: .9, out: .1 }); else sl(w, red, a + .95, { size: w.join(' ').length > 12 ? 100 : 120, dur: b - a - 1.1 }); } });
  if (t > TWO - .1 && t < SHORTW - .3) sl(['2', 'LEFT.'], 0, TWO - .1, { size: 150, dur: SHORTW - TWO - .3 });
  if (t > SHORTW - .3 && t < STORMT - .2) sl(['THE', 'SHORTEST', 'MONTH.'], [1], SHORTW - .3, { size: 110, dur: STORMT - SHORTW, rc: GOLDA, accent: GOLDA });
  if (t > STORMT - .1 && t < FEB2 - .2) sl(t < SLIP - .1 ? ['THE', 'ICE', 'BREAKS.'] : ['JULY', 'SLIPS.'], t < SLIP - .1 ? [2] : [1], t < SLIP - .1 ? STORMT - .1 : SLIP - .1, { size: 130, dur: 3 });
  if (t > FEB2 - .2 && t < TURNS - .3) sl(['ONE', 'STEP', 'FROM', 'THE', 'SHORE.'], [4], FEB2 - .2, { size: 100, dur: TURNS - FEB2 - .1, rc: GOLDA, accent: GOLDA });
  if (t > TURNS - .3 && t < PULLW - .3) sl(['HE', 'TURNS', 'BACK.'], [1, 2], TURNS - .3, { size: 140, dur: PULLW - TURNS });
  if (t > PULLW - .3 && t < SHORT2 - .4) sl(['PULLS', 'JULY', 'UP.'], [0], PULLW - .3, { size: 140, dur: SHORT2 - PULLW, rc: GOLDA, accent: GOLDA });
  if (t > SHORT2 - .4 && t < ALONE - 1.2) sl(['SHORTEST', 'MONTH.', 'FARTHEST', 'WALK.'], [2, 3], SHORT2 - .4, { size: 100, dur: ALONE - SHORT2 - .8, rc: GOLDA, accent: GOLDA });
  if (t > ALONE - 1.2 && t < WHAT2 - .2) sl(['NOT', 'ALONE.'], [1], ALONE - 1.2, { size: 150, dur: WHAT2 - ALONE + 1 });
  if (t > WHAT2 - .2 && t < END + .2) { chips(t, WHAT2 - .2); sl(['COMMENT', 'YOUR', 'MONTH', '👇'], 0, COMM2 - .1, { size: 100, dur: END - COMM2 + .2 }); }
  bloomCheap(.2); film(t, { vig: .6, grain: .05, leak: t > DAWN ? .25 * sm((t - DAWN) / 1.5) : 0, leakCol: '255,180,110', bloom: 0 });
  if (t > END) { g.save(); g.globalAlpha = cl((t - END) / .35) * .66; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); cta(t, t - END); } else captions(t);
  const f = Math.min(1, cl((TOTAL - .1 - t) / .5)); if (f < 1) { g.globalAlpha = 1 - f; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } }
function chips(t, at) { const ord = [2, 0, 3, 4, 5, 6, 1, 7, 8, 9, 10, 11]; ord.forEach((mi, i) => { const m = M[mi], k = t - at - i * .05; if (k <= 0) return; const e = backOut(cl(k / .3)), col = i % 3, row = Math.floor(i / 3); const x = 210 + col * 330, y = 700 + row * 92; const win = mi === WIN; g.save(); g.translate(x, y); g.scale(e, e); g.font = '900 44px Mont'; const w = 270; g.fillStyle = win ? 'rgba(60,40,10,.92)' : 'rgba(6,8,14,.85)'; g.strokeStyle = win ? GOLDA : m.col; g.shadowColor = g.strokeStyle; g.shadowBlur = 12; g.lineWidth = 3; rrect(-w / 2, -36, w, 72, 36); g.fill(); g.stroke(); g.shadowBlur = 0; g.fillStyle = win ? GOLDA : m.col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(win ? '👑 FEB' : m.n, 0, 2); g.restore(); }); }
window.KT = { FIND, DID, COMM1, TWELVE, FLOE, NIGHT, R1, JUNT, OCTT, R2, JANT, AUGT, R3, MAYT, NOVT, R4, MART, SEPT, R5, APRT, DECT, TWICE, TWO, FEBW, SHORTW, NOBODY, STORMT, BREAK, SLIP, FEB2, STEPW, SHOREW, TURNS, TURN, RB0, RB1, PULL, UP1, WALK0, WALK1, CROWN, DAWN, SHORT2, FARW, ALONE, WHAT2, COMM2, END, DROPS };
