// ---------- text ----------
const EMO = /\p{Extended_Pictographic}/u;
function slamL(words, red, t, at, { x = W / 2, y = 1620, size = 130, dur = 1.2, rot = -.04, out = .2, col = '#fff', rc = '#ff3b2f', accent = '#ff3b2f', maxW = 940, line = 1 } = {}) {
  const k = t - at; if (k < 0 || k > dur + out) return; const e = backOut(k / .3), o = k > dur ? 1 - (k - dur) / out : 1;
  g.save(); g.translate(x, y); g.rotate(rot * (1 - cl(k / .3)) + rot * .4); g.font = `900 ${size}px Mont`; g.textBaseline = 'middle'; g.textAlign = 'left';
  const sp = g.measureText(' ').width * .9, ws = words.map(w => g.measureText(w).width), tot = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1); const fit = Math.min(1, maxW / tot), sc = lerp(2.2, 1, e) * (1 + Math.min(.05, Math.max(0, k - .4) * .02)) * fit;
  g.scale(sc, sc); const each = fn => { let xx = -tot / 2; words.forEach((w, i) => { fn(w, xx, i); xx += ws[i] + sp; }); };
  g.globalAlpha = o * cl(k / .07); const d = 6 * (1 - cl(k / .4)) + 1.5;
  g.globalCompositeOperation = 'lighter'; g.fillStyle = 'rgba(255,40,60,.7)'; each((w, xx) => { if (!EMO.test(w)) g.fillText(w, xx - d, 0); }); g.fillStyle = 'rgba(40,200,255,.7)'; each((w, xx) => { if (!EMO.test(w)) g.fillText(w, xx + d, 0); }); g.globalCompositeOperation = 'source-over';
  each((w, xx, i) => { const r = Array.isArray(red) ? red.includes(i) : i === red; g.fillStyle = r ? rc : col; g.shadowColor = r ? rc : 'rgba(0,0,0,.85)'; g.shadowBlur = r ? 36 : 30; g.fillText(w, xx, 0); });
  if (line) { g.shadowBlur = 0; g.fillStyle = accent; g.fillRect(-tot / 2, size * .52, tot * eout(cl((k - .12) / .3)), size * .07); } g.restore(); }
function hud(txt, x, y, col, size = 70, a = 1, pop = 1) { if (a <= 0) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.scale(pop, pop); g.font = `900 ${size}px Mont`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = 'rgba(0,0,0,.6)'; g.fillText(txt, 3, 4); g.fillStyle = col; g.shadowColor = col; g.shadowBlur = 26; g.fillText(txt, 0, 0); g.restore(); }
function coins(x, y, t0, t, n = 22) { const u = t - t0; if (u < 0 || u > 1.3) return; g.save(); for (let i = 0; i < n; i++) { const an = -Math.PI * (.12 + .76 * rnd(i * 3 + t0)), sp = 500 + rnd(i + t0) * 700; const px = x + Math.cos(an) * sp * u, py = y + Math.sin(an) * sp * u + 1250 * u * u; g.save(); g.globalAlpha = cl(1.3 - u) * 1.2 > 1 ? 1 : cl((1.3 - u) * 2); g.translate(px, py); g.rotate(i); g.scale(Math.cos(u * 12 + i), 1); g.fillStyle = '#ffc93a'; g.shadowColor = '#ffae20'; g.shadowBlur = 12; g.beginPath(); g.arc(0, 0, 15, 0, 7); g.fill(); g.fillStyle = '#a86f0c'; g.fillRect(-3, -8, 6, 16); g.restore(); } g.restore(); }

// ---------- hero schedules ----------
function seq(keys, t) { let n = keys[0][1]; for (const [a, n0, b, n1] of keys.slice(1)) { if (t >= b) n = n1; else if (t > a) return lerp(n0, n1, (t - a) / (b - a)); else break; } return n; }
// line 4: climbs 0->3, one step (4), falls back to 2, one more step (3), 4
const Q4 = [[0, 0], [ST[4] - .25, 0, ONEST - .75, 3], [ONEST - .42, 3, ONEST + .1, 4], [MOREST - .5, 2, MOREST + .1, 3], [MOREST + .2, 3, MOREST + .8, 4]];
function H4(t) { if (t < ONEST - .75) { return { n: seq(Q4, t), go: 1 }; } if (t < FALLT) { const n = seq(Q4, t); return { n, go: n > 3 && n < 4 ? 1 : 0 }; }
  if (t < MOREST - .5) return { n: 2, fall: t - FALLT }; const n = seq(Q4, t); return { n, go: (n % 1) > .001 ? 1 : 0 }; }
// line 5: heavy steady climb
const H5 = t => 9.5 + 2.05 * (t - ST[5] + .2) + .12 * Math.sin((t - ST[5]) * 2.05 * 6.283);
// from the silence on: one steady rhythm that never stops, then superhuman
const RATE = 2.35, TN = ARRW, NB = n => TN + (n - 46.2) / RATE;
function NF(t) { const base = 46.2 + RATE * (t - TN); const a = L60 - .55, na = 46.2 + RATE * (a - TN); if (t < a) return base; if (t < L60) { const u = (t - a) / .55; return na + (61 - na) * Math.pow(u, 1.15); } return 61; }
const N60 = 61;
const FOOT = []; for (let j = 39; j < 62; j++) { const T = j - .5; let lo = FEETW - 3, hi = L60; for (let q = 0; q < 30; q++) { const m = (lo + hi) / 2; if (NF(m) < T) lo = m; else hi = m; } FOOT.push([j, +hi.toFixed(3)]); }
const footT = {}; FOOT.forEach(([j, T]) => footT[j] = T);
// leaps 61 -> 80 -> 100
const JP1 = L60 + .22, LD1 = L80 + .05, JP2 = LD1 + .16, LD2 = L100;
function leap(t) { // {x,y,pose,air,n}
  const P1 = [SX(61), SY(61)], P2 = [SX(80), SY(80)], P3 = [SX(100), SY(100)];
  if (t < JP1) return { x: P1[0], y: P1[1], pose: track([[0, climb(61, .7).pose], [.1, K.crouch], [1, K.crouch]], t - L60), air: 0, n: 61 };
  const fly = (a, b, u, h) => ({ x: lerp(a[0], b[0], u), y: lerp(a[1], b[1], u) - Math.sin(Math.PI * u) * h, air: 1 });
  if (t < LD1) { const u = (t - JP1) / (LD1 - JP1); return { ...fly(P1, P2, u, 360), pose: track([[0, K.launch], [.25, K.launch], [.5, K.tuck], [.78, K.tuck], [1, K.heroLand]], u), n: lerp(61, 80, u) }; }
  if (t < JP2) return { x: P2[0], y: P2[1], pose: mix(K.heroLand, K.crouch, (t - LD1) / (JP2 - LD1)), air: 0, n: 80 };
  if (t < LD2) { const u = (t - JP2) / (LD2 - JP2); return { ...fly(P2, P3, u, 420), pose: track([[0, K.launch], [.2, K.launch], [.4, K.fly], [.75, K.fly], [.88, K.tuck], [1, K.heroLand]], u), n: lerp(80, 100, u) }; }
  const q = t - LD2; return { x: P3[0], y: P3[1], pose: track([[0, K.heroLand], [.3, K.heroLand], [.62, K.rise], [.95, K.victory], [9, K.victory]], q), air: 0, n: 100 }; }

// ---------- backgrounds ----------
function shaftwell(t, cx, cy, plates) { // stairwell wall with tall windows showing days racing by (screen space)
  vgrad([[0, '#070b17'], [.6, '#0f1629'], [1, '#05070d']]); const ox = -cx * .55, oy = -cy * .55;
  g.save(); for (let i = -2; i < 6; i++) { const x = ((ox + i * 520) % 3120 + 3120) % 3120 - 700; for (let r = -2; r < 4; r++) { const y = ((oy + r * 900) % 5400 + 5400 * 2) % 5400 - 1300; const d = (t * .55) % 1; // sun/moon sweep
        g.save(); rrect(x, y, 190, 520, 95); g.clip(); const night = .5 + .5 * Math.cos(t * 3.4); g.fillStyle = hexL('#c26a4a', '#0a1230', night); g.fillRect(x, y, 190, 520); const a2 = t * 3.4; glowDot(x + 95 + Math.sin(a2) * 110, y + 260 - Math.cos(a2 + Math.PI) * 170, 120, night > .5 ? '200,215,255' : '255,200,120', .8); g.fillStyle = night > .5 ? '#e6ecff' : '#ffe2a0'; g.beginPath(); g.arc(x + 95 + Math.sin(a2) * 110, y + 260 - Math.cos(a2 + Math.PI) * 170, 26, 0, 7); g.fill(); g.restore();
        g.strokeStyle = 'rgba(120,150,210,.4)'; g.lineWidth = 6; rrect(x, y, 190, 520, 95); g.stroke(); g.beginPath(); g.moveTo(x + 95, y); g.lineTo(x + 95, y + 520); g.stroke(); } }
  g.strokeStyle = 'rgba(120,150,210,.10)'; g.lineWidth = 2; for (let y = ((oy % 120) + 120) % 120; y < H; y += 120) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); } g.restore(); }
function tubeBehind(t, x, at) { // neon elevator tube in the background; car zips past at `at`
  g.save(); g.fillStyle = 'rgba(8,16,30,.85)'; g.fillRect(x - 90, 0, 180, H); g.strokeStyle = 'rgba(63,224,255,.55)'; g.lineWidth = 5; g.shadowColor = NEON; g.shadowBlur = 20; for (const d of [-90, 90]) { g.beginPath(); g.moveTo(x + d, 0); g.lineTo(x + d, H); g.stroke(); } g.shadowBlur = 0;
  const u = (t - at) / .5; if (u > 0 && u < 1.3) { const y = lerp(H + 200, -500, u); const lg = g.createLinearGradient(0, y, 0, y + 900); lg.addColorStop(0, 'rgba(120,235,255,.9)'); lg.addColorStop(1, 'rgba(120,235,255,0)'); g.fillStyle = lg; g.fillRect(x - 78, y, 156, 900); g.fillStyle = '#ffdf80'; g.shadowColor = '#ffb030'; g.shadowBlur = 40; rrect(x - 82, y - 60, 164, 250, 16); g.fill(); } g.restore(); }
const SKN = ['#03050f', '#0a1030', '#1a1f52', '#3a2c66', '#5a3a70'], SKD = ['#0a1034', '#33285e', '#8a4468', '#e07a50', '#ffc070'], SKG = ['#1c1244', '#5c2f6a', '#c65a56', '#ff9a4a', '#ffd48a'];
function sky(t, d, gd, cx, cy) { // d night->dawn, gd dawn->gold
  vgrad([0, .28, .52, .76, 1].map((o, i) => [o, gd > 0 ? hexL3(SKD[i], SKG[i], gd) : hexL(SKN[i], SKD[i], d)]), 0, H);
  const GYs = GY5; g.save(); g.translate(0, 100); stars5(t, .9 * (1 - d * .9), 150); g.restore(); if (d < 1) moon(850, 760, 60, 1 - d); }
const hexL3 = hexL;
function clouds(t, cx, cy, par, y0, n, sz, a, warm, seed) { g.save(); for (let q = 0; q < n; q++) { const span = 1080 + sz * 2, x = (((rnd(q * 5 + seed) * span + t * 12 - cx * par) % span) + span) % span - sz, y = y0 + rnd(q + seed + 9) * 200 - cy * par * .35; g.globalAlpha = a * (.65 + .35 * rnd(q)); g.drawImage(CL_N, x - sz / 2, y - sz / 4, sz, sz / 2); if (warm > 0) { g.globalAlpha *= warm; g.drawImage(CL_G, x - sz / 2, y - sz / 4, sz, sz / 2); } } g.restore(); }
function scr(z, cx, cy) { return (x, y) => [540 + (x - cx) * z, 960 + (y - cy) * z]; }

// ---------- lobby (hook + stair one) ----------
const LX = 590; // world shift so stair n=0 stands at LX
function lobbyBg(t, power, glowStairs) { vgrad([[0, '#060914'], [.6, '#101a34'], [1, '#05070e']], -200, 1500);
  g.save(); for (let i = 0; i < 9; i++) { const x = -260 + i * 200; const q = g.createLinearGradient(x, 0, x + 90, 0); q.addColorStop(0, '#0c1428'); q.addColorStop(.4, '#1b2848'); q.addColorStop(1, '#0a1020'); g.fillStyle = q; g.fillRect(x, -900, 84, 2250); } g.restore();
  if (power > 0) glowDot(270, 1000, 760, '50,190,255', .22 * power); if (glowStairs > 0) glowDot(1050, 700, 900, '255,180,80', .34 * glowStairs); }
function floorGloss() { const q = g.createLinearGradient(0, GY5, 0, GY5 + 420); q.addColorStop(0, '#18223c'); q.addColorStop(.25, '#0a0f1c'); q.addColorStop(1, '#020306'); g.fillStyle = q; g.fillRect(-900, GY5, 3000, 900); g.save(); g.strokeStyle = 'rgba(140,180,255,.16)'; g.lineWidth = 2; for (let i = -12; i <= 12; i++) { g.beginPath(); g.moveTo(540 + i * 110, GY5); g.lineTo(540 + i * 420, GY5 + 700); g.stroke(); } g.restore(); line5(-900, GY5, 2100, GY5, 'rgba(210,225,255,.6)', 4, 12); }
function inStairs(fn) { g.save(); g.translate(LX, GY5); fn(); g.restore(); }

function sHook(t) {
  const hw = HARDW - .12, wide = HARDW + .5; const e1 = sm(cl((t - hw) / .2)), e2 = sm(cl((t - wide) / .3));
  let z = lerp(2.7, 1.92, eout(cl((t + .05) / .5))), x = 270, y = 1098, roll = -.05; z = lerp(z, 2.0, e1); x = lerp(x, 800, e1); y = lerp(y, 1046, e1); roll = lerp(-.05 + .03 * cl(t), .04, e1);
  z = lerp(z, 1.12, e2); x = lerp(x, 512, e2); y = lerp(y, 1000, e2); roll = lerp(roll, 0, e2);
  const go = t - ROCKW; if (go > .35) { const u = sm(cl((go - .35) / 1.8)); z = lerp(z, 1.2, u); x = lerp(x, 625, u); }
  impact(t, .12, 26, .4); impact(t, HARDW, 26, .4); impact(t, ROCKW, 34, .7); impact(t, footH(2), 18, .35);
  cam5(t, { z, x, y, roll });
  lobbyBg(t, 1, 0);
  // shaft going up
  g.fillStyle = 'rgba(6,14,28,.9)'; g.fillRect(270 - 215, -1400, 430, 2750); g.save(); g.strokeStyle = 'rgba(63,224,255,.6)'; g.lineWidth = 6; g.shadowColor = NEON; g.shadowBlur = 24; for (const d of [-215, 215]) { g.beginPath(); g.moveTo(270 + d, -1400); g.lineTo(270 + d, GY5); g.stroke(); } g.restore();
  const carY = go < 0 ? GY5 : GY5 - (go < .16 ? -14 * Math.sin(go / .16 * Math.PI) : 5200 * Math.pow(go - .16, 2)); const cnt = go < 0 ? 1 : Math.min(50, 1 + Math.floor(eout(cl(go / 1.9)) * 49));
  if (carY > -1600) { if (go > .16) { const lg = g.createLinearGradient(0, carY, 0, carY + 1300); lg.addColorStop(0, 'rgba(110,235,255,.75)'); lg.addColorStop(1, 'rgba(110,235,255,0)'); g.save(); g.globalCompositeOperation = 'lighter'; g.fillStyle = lg; g.fillRect(270 - 190, carY, 380, 1300); g.restore(); }
    const sq = 1; car(270, carY, 370, 540, t, { open: go < -.2 ? backOut(cl((t + .07) / .26)) > .98 ? 1 : cl(backOut(cl((t + .07) / .26))) : 1 - sm(cl((go + .2) / .22)), disp: String(cnt), panelOn: t > HARDW ? 1 : 0 }, () => { const u = t * 1.1; const p = t < .5 ? track([[0, COOL], [.16, COOL], [.34, SHOW], [1, SHOW]], t) : mix(mix(LAUGH, SHOW, .5 + .5 * Math.sin(t * 9)), idle2(t), .15); shorty(270, carY - 4 + (t < 1.4 ? -Math.abs(Math.sin(t * 11)) * 8 : 0), 2.1, p, t, { mood: 'happy', face: t < HARDW ? 0 : .28, look: [t < HARDW ? 0 : 1.4, 0], blink: false, shadow: false }); }); }
  else {}
  if (go > .1) { shock(270, GY5 - 20, (go - .16) / .6, '120,235,255', 620); for (let i = 0; i < 2; i++) dustPuff(270 + (i ? 1 : -1) * 120, GY5, (go - .16) / .8, 4); }
  floorGloss();
  // rising floor counter left in the empty shaft
  if (go > .55) { const pop = 1 + .1 * Math.sin(go * 30); panel(270, 1010, 330, 190, String(cnt), NEON, { a: cl((go - .55) / .15), size: 150 }); }
  const hn = seq([[0, 1], [footH(2) - .42, 1, footH(2) + .1, 2], [footH(3) - .42, 2, footH(3) + .1, 3]], t), mv = (hn % 1) > .001; const C = climb(hn);
  inStairs(() => { stairs(1, 13, { lit: j => { const at = j === 1 ? HARDW : footH(j); return t < at ? 0 : .45 + .55 * Math.exp(-(t - at) * 3); }, num: j => j <= 9 ? String(j) : '' });
    const px = SX(hn), py = -C.B * RI; const gust = go > .1 && go < 1.3 ? 1 : .35; let pose = C.pose; if (!mv) pose = mix(idle2(t), LOOKUP, .6); hero(px, py, S, pose, t, { wind: gust, face: mv ? 1 : (go < 0 ? 0 : 1), look: go > 0 && !mv ? [0, -1.6] : [0, 0], mood: 'determined' }); });
  if (go > .1 && go < 1.4) { g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 26; i++) { const u = ((go - .1) * 1.6 + rnd(i)) % 1; g.globalAlpha = (1 - u) * .5 * cl(1.4 - go); g.strokeStyle = '#a8f0ff'; g.lineWidth = 3; const yy = GY5 - rnd(i + 3) * 900; g.beginPath(); g.moveTo(480 + u * 700, yy); g.lineTo(480 + u * 700 + 90, yy - 20); g.stroke(); } g.restore(); }
  bokeh5(t, .22, '120,220,255', 14, .8); g.restore();
  whip(t, hw + .1, .2, -1); zoomBlur(t, .1, .15, .08); zoomBlur(t, wide + .12, .22, .08); zoomBlur(t, ROCKW + .15, .3, .1);
  flash(t, .04, .22, .5, '190,245,255'); flash(t, ROCKW + .12, .25, .35, '160,240,255'); }
const footH = j => j === 2 ? ROCKW + 1.0 : ROCKW + 1.75;

function sRide1(t) { // 10. 20. 30.
  const F = t < F10 ? lerp(3, 10, sm(cl((t - ST[2]) / (F10 - ST[2])))) : t < F20 ? lerp(10, 20, (t - F10) / (F20 - F10)) : t < F30 ? lerp(20, 30, (t - F20) / (F30 - F20)) : 30 + (t - F30) * 9;
  const idx = t < F10 ? 0 : t < F20 ? 1 : t < F30 ? 2 : 3, at = [ST[2], F10, F20, F30][idx], u = t - at, pk = Math.exp(-u * 6);
  [F10 - 1.0, F10, F20, F30].forEach(a => impact(t, a, 22, .35)); SHAKE = Math.max(SHAKE, 3);
  const Z = [1.05, 1.17, 1.05, 1.2][idx], RO = [.0, .05, -.055, .03][idx], Y = [985, 990, 1000, 985][idx], XX = [540, 520, 560, 540][idx];
  cam5(t, { z: Z + .04 * u + .06 * pk + (idx === 0 ? .1 * sm(cl((t - F10 + 1.05) / .15)) : 0), x: XX, y: Y, roll: RO * (1 - .3 * u) });
  ride(t, { F, sp: 1, disp: String(Math.min(39, Math.floor(F))), dcol: NEON });
  const b = Math.sin(t * 10), LA = F10 - 1.0, la = t > LA && t < F10; const p = idx === 0 ? (la ? mix(LAUGH, SHOW, .3 + .3 * Math.sin(t * 13)) : track([[0, K.crouch], [.18, SHOW], [.5, SHOW], [.68, COOL], [2, COOL]], u)) : idx === 1 ? mix(LAUGH, SHOW, .5 + .5 * b) : idx === 2 ? mix(COOL, idle2(t), .3) : mix(K.victory, SHOW, .5 + .5 * b);
  shorty(540, 1470 - (idx === 1 || idx === 3 ? Math.abs(b) * 14 : la ? Math.abs(Math.sin(t * 13)) * 12 : 0), 2.6, p, t, { mood: idx === 2 ? 'smile' : 'happy', face: idx === 2 ? .35 : 0, look: idx === 2 ? [1, 1] : [0, 0], cy: -Math.abs(b) * 5 });
  if (la) for (let i = 0; i < 6; i++) { const v = (u * 1.1 + i * .17) % 1; hud('HA', [250, 830, 190, 890, 300, 780][i], 1060 - v * 190 + i * 14, '#fff0c0', 60, Math.sin(Math.PI * v) * cl((t - LA) * 5)); }
  if (idx) coins(540, 1300, at, t, 24);
  g.restore(); }

function sCrowd(t) { const u = t - ST[3] + .12, e = eout(cl(u / 1.35)); SHAKE = Math.max(SHAKE, 4); impact(t, CHEERW, 16, .5);
  cam5(t, { z: 1.04 + u * .06, x: 540, y: 975, roll: .025 * Math.sin(u * 3) }); vgrad([[0, '#070a1a'], [.6, '#1a2350'], [1, '#080a14']]);
  for (let i = 0; i < 7; i++) beam(540 + (i - 3) * 190, 300, 20, 330, 1200, i % 2 ? '90,220,255' : '255,205,110', .16, Math.sin(t * 2 + i) * .25);
  g.save(); g.strokeStyle = 'rgba(63,224,255,.65)'; g.lineWidth = 6; g.shadowColor = NEON; g.shadowBlur = 24; for (const d of [-225, 225]) { g.beginPath(); g.moveTo(540 + d, -400); g.lineTo(540 + d, 1500); g.stroke(); } g.restore();
  const cy = lerp(1750, 1120, e) - (u > 1.0 ? 900 * Math.pow(u - 1.0, 2) * 3 : 0); g.save(); g.globalCompositeOperation = 'lighter'; const lg = g.createLinearGradient(0, cy, 0, cy + 700); lg.addColorStop(0, 'rgba(110,235,255,.6)'); lg.addColorStop(1, 'rgba(110,235,255,0)'); g.fillStyle = lg; g.fillRect(340, cy, 400, 700); g.restore();
  car(540, cy, 390, 420, t, { disp: String(Math.min(45, 36 + Math.floor(u * 6))) }, () => { const b = Math.sin(t * 11); shorty(540, cy - 4, 1.62, mix(K.victory, SHOW, .5 + .5 * b), t, { mood: 'happy', shadow: false }); });
  const g2 = g.createLinearGradient(0, 1430, 0, 1700); g2.addColorStop(0, '#141d3a'); g2.addColorStop(1, '#04050a'); g.fillStyle = g2; g.fillRect(-300, 1440, 1700, 800); line5(-300, 1440, 1400, 1440, 'rgba(190,210,255,.5)', 4, 10);
  [[70, 1470, 1.75], [235, 1510, 1.9], [845, 1510, 1.9], [1010, 1470, 1.75], [395, 1560, 1.75], [690, 1560, 1.75]].forEach(([x, y, s2], i) => { person(x, y, s2, t, i, { jump: 1, face: x < 540 ? .28 : -.28 }); if (i % 2 === 0) { const fk = (t * 3 + i * .37) % 1; if (fk < .16) glowDot(x + 60, y - 330, 150, '255,255,255', .9 * (1 - fk / .16)); } });
  g.save(); for (let i = 0; i < 46; i++) { const v = (u * .7 + rnd(i)) % 1, x = rnd(i + 5) * 1080, y = 300 + v * 1300; g.save(); g.globalAlpha = .9 * (1 - v * .6); g.translate(x + Math.sin(t * 4 + i) * 20, y); g.rotate(t * 5 + i); g.scale(Math.cos(t * 8 + i), 1); g.fillStyle = ['#ffcf5a', '#3fe0ff', '#ffffff'][i % 3]; g.fillRect(-7, -11, 14, 22); g.restore(); } g.restore();
  g.restore(); }

function sFall(t) { // hard work takes the stairs. one step. one fall. one more step.
  const s = H4(t), fk = s.fall; const n = s.n; let cxn = t < FALLT ? n : fk !== undefined ? lerp(4, 2.4, sm(cl(fk / .5))) : lerp(2.4, n, sm(cl((t - MOREST + .5) / .7)));
  const close = sm(cl((t - ONEST + .5) / .45)); const z = lerp(1.3, 1.5, close) + (fk !== undefined ? .06 : 0), cx = SX(cxn) + 40 - (t > FALLT && t < MOREST ? 50 * Math.sin(Math.PI * cl((t - FALLT) / .8)) : 0), cy = SY(cxn) - lerp(300, 250, close);
  impact(t, ONEST, 16, .35); impact(t, LANDT, 40, .55); impact(t, MOREST, 20, .4); for (let q = 1; q < 4; q++) impact(t, ST[4] - .25 + (q - .5) * (ONEST - .5 - ST[4]) / 3, 7, .25);
  shaftwell(t, cx, cy); tubeBehind(t, 180 - cx * .3, ST[4] + .45);
  cam5(t, { z, x: cx, y: cy, roll: t > FALLT && t < MOREST - .4 ? lerp(-.09, 0, sm(cl(fk / .9 || 1))) : 0 });
  stairs(-6, 16, { lit: j => { let v = 0; if (j === 4 && t > ONEST) v = .3 + .7 * Math.exp(-(t - ONEST) * 3); if (j === 3 && t > MOREST) v = 1.1 * (.45 + .55 * Math.exp(-(t - MOREST) * 1.6)); return v; }, num: j => j >= 0 ? String(j + 1) : '' });
  if (fk !== undefined && fk < 1.4) { // slip backwards and land sitting two steps below
    const u = cl(fk / (LANDT - FALLT)); const x = lerp(SX(4), SX(2) + 8, u), y = lerp(SY(4), SY(2), u * u) - Math.sin(Math.PI * u) * 46; let pose = u < 1 ? track([[0, CALMP], [.25, FLYBACK], [.8, FLYBACK], [1, SITB]], u) : SITB; const q = t - LANDT; if (q > .28) pose = mix(SITB, K.rise, sm(cl((q - .28) / .3))); const rot = u < 1 ? -Math.sin(Math.PI * Math.min(1, u * 1.15)) * .55 : 0; const bn = q > 0 ? -Math.abs(Math.sin(q * 16)) * 22 * Math.exp(-q * 7) : 0;
    g.save(); g.translate(x, y + bn - 90 * S); g.rotate(rot); hero(0, 90 * S, S, pose, t, { mood: q > .3 ? 'angry' : 'shock', wind: 1, blink: q > 0 && q < .22, face: 1 }); g.restore();
    if (q > 0) { shock(x, y - 10, q / .5, '255,255,255', 260); for (let i = 0; i < 2; i++) dustPuff(x + (i ? 60 : -60), y, q / .7, 3); for (let i = 0; i < 5; i++) { const a = q * 5 + i * 1.256; if (q < .6) hud('✦', x - 6 + Math.cos(a) * 90, y - 300 + Math.sin(a) * 24, '#ffe28a', 34, cl((.6 - q) * 4)); } } }
  else { const C = climb(n); hero(SX(n), -C.B * RI, S, s.go ? C.pose : mix(idle2(t), CALMP, .5), t, { mood: 'determined', wind: .5, sweat: t > FALLT ? .9 : 0 }); if (t > MOREST) { const q = t - MOREST; shock(SX(3), SY(3), q / .6, '255,200,110', 330); } }
  bokeh5(t, .14, '170,200,255', 10, .5); g.restore(); }

function sLaugh(t) { const n = H5(t), z = lerp(1.18, 1.3, sm(cl((t - KEEPW) / .7))), cx = SX(n) + lerp(110, 40, sm(cl((t - KEEPW) / .6))), cy = SY(n) - 330; for (let j = 9; j < 19; j++) impact(t, ST[5] - .2 + (j - .5 - 9.5) / 2.05, 7, .22);
  shaftwell(t + .6, cx, cy); tubeBehind(t, 190 - (cx - SX(10)) * .3, CARBY);
  cam5(t, { z, x: cx, y: cy });
  for (const [j, num] of [[11.0, 3], [14.3, 4]]) { const px = SX(j) - 20, py = SY(j) - 500; g.save(); g.globalAlpha = num === 4 ? cl((t - vt(5, .85)) / .15) : 1; rrect(px - 95, py - 75, 190, 150, 18); g.fillStyle = 'rgba(8,12,24,.92)'; g.fill(); g.strokeStyle = 'rgba(200,215,255,.7)'; g.lineWidth = 5; g.stroke(); g.restore(); }
  stairs(3, 27, { lit: j => { const T = ST[5] - .2 + (j - .5 - 9.5) / 2.05; return t > T ? .22 + .6 * Math.exp(-(t - T) * 2.5) : 0; } });
  // floor plates
  for (const [j, num, at] of [[11.0, 3, ST[5]], [14.3, 4, vt(5, 1.1)]]) { const px = SX(j) - 20, py = SY(j) - 500, k = t - at; hud(String(num), px, py + 4, k > 0 ? '#ffd27a' : '#8fa0c8', 112, num === 4 ? cl((k + .25) / .15) : 1, 1 + .5 * Math.exp(-Math.max(0, k) * 7) * (k > 0 ? 1 : 0)); }
  // laughing balcony
  const k = t - LAUGHW + .25; if (k > 0) { const e = backOut(cl(k / .3)), bx3 = cx + 225, by = cy + 85 + (1 - e) * 380; g.save(); g.fillStyle = '#141b30'; rrect(bx3 - 230, by, 480, 34, 8); g.fill(); [[bx3 - 130, 0], [bx3 + 25, 1], [bx3 + 170, 2]].forEach(([x, i]) => { const b = Math.sin(t * 13 + i * 2); person(x, by, 1.28, t, i, { mood: 'happy', face: -.35, pose: mix(PTDOWN, LAUGH, .5 + .5 * b), jump: .6 }); });
    line5(bx3 - 230, by, bx3 + 250, by, 'rgba(210,225,255,.8)', 5, 12); g.strokeStyle = 'rgba(190,205,240,.55)'; g.lineWidth = 5; g.beginPath(); g.moveTo(bx3 - 230, by - 95); g.lineTo(bx3 + 250, by - 95); for (let i = 0; i <= 8; i++) { g.moveTo(bx3 - 230 + i * 60, by); g.lineTo(bx3 - 230 + i * 60, by - 95); } g.stroke(); g.restore();
    for (let i = 0; i < 4; i++) { const v = ((k * .9 + i * .25) % 1); hud('HA', bx3 - 190 + i * 110 - v * 60, by - 285 - v * 60, '#cfd6ea', 44, Math.sin(Math.PI * v) * cl(k * 3)); } }
  const C = climb(n); hero(SX(n), -C.B * RI, S, C.pose, t, { mood: t > KEEPW ? 'determined' : 'tired', sweat: 1, wind: .35, blink: false });
  g.restore(); }

function crownFall(t) { const q = t - DINGW; if (q < 0) return { cy: 0, crot: 0, on: 1 }; return { cy: -Math.sin(Math.min(1, q / .4) * Math.PI) * 60, crot: .3 * Math.sin(q * 20) * Math.exp(-q * 5), on: 1 }; }
function sDing(t) { const F = t < DINGW ? 50 - 4 * Math.pow(1 - cl((t - ST[6] + .3) / (DINGW - ST[6] + .3)), 1.6) - (t < DINGW - .15 ? .05 : 0) : 50, q = t - DINGW; impact(t, DINGW, 60, .7); impact(t, DOORW + .1, 24, .5);
  const br = t > DOORW ? eout(cl((t - DOORW) / .4)) : 0, fl = t > FLIPW - .16 && t < FLIPW + .16 ? Math.abs(Math.cos((t - FLIPW + .16) / .32 * Math.PI)) : 1, last = t > FLIPW; const flick = t > DOORW + .3 ? (rnd(Math.floor(t * 18)) > .3 ? 1 : .35) : 1;
  const e = sm(cl((t - FLIPW + .1) / .3)); cam5(t, { z: lerp(1.05, 1.18, e), x: 540, y: lerp(985, 965, e), roll: q > 0 ? .06 * Math.sin(q * 22) * Math.exp(-q * 5) : 0 });
  ride(t, { F: Math.max(1, F), sp: q < 0 ? cl((DINGW - t) * 1.4) * .9 : 0, power: flick, brick: br, disp: last ? 'LAST FLOOR' : String(Math.floor(F + .02)), dcol: last ? '#ff4a3a' : NEON, flip: fl });
  const cf = crownFall(t); const jy = q > 0 && q < .4 ? -Math.sin(Math.PI * q / .4) * 70 : 0; let p, mood, face = 0, look = [0, 0];
  if (q < 0) { p = mix(COOL, idle2(t), .3); mood = 'smile'; } else if (q < .4) { p = K.tuck; mood = 'shock'; } else if (t < DOORW + .15) { p = track([[0, K.crouch], [.2, mix(idle2(t), CALMP, .5)], [1, mix(idle2(t), CALMP, .5)]], q - .4); mood = 'shock'; look = [0, -1.8]; } else { p = mix(PANIC, idle2(t), .2); mood = 'shock'; look = [0, 0]; }
  shorty(540, 1470 + jy, 2.6, p, t, { mood, face, look, cy: cf.cy, crot: cf.crot, blink: false });
  if (q > 0 && q < .5) shock(540, 714, q / .5, '255,220,130', 520);
  g.restore(); zoomBlur(t, DINGW + .05, .22, .12); }

function sButton(t) { const u = t - ST[7], z = 1.04 + .05 * u; impact(t, B51W, 26, .4); [.15, .5, .8].forEach(d => impact(t, BTNW + d, 7, .2)); const flick = rnd(Math.floor(t * 16)) > .22 ? 1 : .45;
  cam5(t, { z, x: 540, y: 965, roll: -.02 + .012 * u }); vgrad([[0, '#0a0f1c'], [.6, '#16223c'], [1, '#070a12']]); g.save(); g.strokeStyle = 'rgba(255,207,90,.35)'; g.lineWidth = 6; for (const x of [90, 420]) { g.beginPath(); g.moveTo(x, -200); g.lineTo(x, 2100); g.stroke(); } g.restore(); glowDot(300, 700, 700, '70,210,255', .2 * flick);
  // button plate
  const X = 765, B0 = 1430, G = 158; g.save(); const mg = g.createLinearGradient(X - 170, 0, X + 170, 0); mg.addColorStop(0, '#2a3148'); mg.addColorStop(.5, '#56607e'); mg.addColorStop(1, '#222940'); g.fillStyle = mg; g.shadowColor = '#000'; g.shadowBlur = 40; rrect(X - 165, 800, 330, 800, 34); g.fill(); g.shadowBlur = 0; g.strokeStyle = '#ffd87a'; g.lineWidth = 8; g.stroke(); for (const [a, b] of [[-135, 832], [135, 832], [-135, 1568], [135, 1568]]) { g.fillStyle = '#ffdf90'; g.beginPath(); g.arc(X + a, b, 8, 0, 7); g.fill(); } g.restore();
  const tap = [.15, .5, .8].map(d => BTNW + d).reduce((m, a) => Math.max(m, Math.exp(-Math.pow((t - a) / .07, 2))), 0);
  [48, 49, 50].forEach((n, i) => { const y = 1480 - i * 172, hot = n === 50, pr = hot ? tap : 0; g.save(); g.translate(X, y); g.scale(1 - pr * .08, 1 - pr * .08); g.beginPath(); g.arc(0, 0, 64, 0, 7); g.fillStyle = hot ? hexL('#4a3208', '#ffb930', .55 + .45 * pr) : '#10162a'; g.shadowColor = hot ? '#ffb030' : NEON; g.shadowBlur = hot ? 40 + 40 * pr : 12; g.fill(); g.strokeStyle = hot ? '#fff0c0' : 'rgba(120,220,255,.75)'; g.lineWidth = 6; g.stroke(); g.shadowBlur = 0; g.font = '900 58px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = '#fff'; g.fillText(n, 0, 3); g.restore(); });
  { const y = 1480 - 3 * 172 - 8, k = t - B51W + .1; g.save(); g.translate(X, y); g.setLineDash([16, 13]); g.lineDashOffset = -t * 40; g.strokeStyle = `rgba(255,80,60,${.55 + .45 * Math.sin(t * 12)})`; g.lineWidth = 6; g.shadowColor = '#ff3b2f'; g.shadowBlur = 24; g.beginPath(); g.arc(0, 0, 64, 0, 7); g.stroke(); g.setLineDash([]); g.restore(); hud(k > 0 ? '51' : '?', X, y + 3, '#ff5a48', 58, k > 0 ? (rnd(Math.floor(t * 20)) > .25 ? 1 : .3) : .6);
    if (k > 0) { g.save(); g.translate(X, y); const e = backOut(cl(k / .25)); g.scale(e, e); g.strokeStyle = '#ff3b2f'; g.lineWidth = 15; g.lineCap = 'round'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 26; g.beginPath(); g.moveTo(-72, -72); g.lineTo(72, 72); g.moveTo(72, -72); g.lineTo(-72, 72); g.stroke(); g.restore(); } }
  // big face + tapping hand
  const s2 = 4.3, fx = 265, fy = 1760; const reach = mix2([94, -142], [99, -145], tap); const hy = t > B51W - .15 ? lerp(-144, -172, sm(cl((t - B51W + .15) / .3))) : reach[1]; const p = { ...CALMP, h: [6, -176], n: [0, -152], re: [44, -126], rh: [t > B51W - .15 ? 90 : lerp(84, 99, tap), hy] };
  shorty(fx, fy, s2, p, t, { mood: 'shock', face: .8, look: [1.8, t > B51W - .1 ? -1.6 : .6], blink: false, shadow: false, crot: .28 });
  g.save(); g.fillStyle = '#8fd4ff'; for (let i = 0; i < 4; i++) { const v = (t * 1.1 + i * .25) % 1; g.globalAlpha = 1 - v; g.beginPath(); g.ellipse(fx - 80 - i * 12, 950 + v * 170, 7, 12, .2, 0, 7); g.fill(); } g.restore();
  g.restore(); }

function sDark(t) { // silence: lights die, and somebody is still walking
  const u = t - DARKW, on = u < .25 ? (rnd(Math.floor(t * 30)) > .5 ? .7 : .1) : (rnd(Math.floor(t * 9)) > .8 ? .4 : .12);
  const ls = FOOT.filter(([j, T]) => T <= t).pop(), pulse = ls ? Math.exp(-(t - ls[1]) * 5) : 0; SHAKE = Math.max(SHAKE, 9 * pulse);
  cam5(t, { z: 1.12 + u * .09, x: 540, y: 1010 }); ride(t, { F: 50, sp: 0, power: on, brick: 1, disp: 'OUT OF ORDER', dcol: '#ff4a3a' });
  const turn = u > .5; shorty(540, 1470, 2.6, mix(SLUMP, idle2(t), turn ? .55 : .15), t, { mood: turn ? 'shock' : 'sad', face: turn ? .8 : 0, look: turn ? [2, 0] : [0, 1.6], blink: u > .25 && u < .4, crot: .22, pale: .45 });
  // sound rings coming through the wall from the right
  FOOT.forEach(([j, T]) => { const q = (t - T) / .8; if (q > 0 && q < 1) { g.save(); g.globalCompositeOperation = 'lighter'; g.strokeStyle = `rgba(255,120,90,${.75 * (1 - q)})`; g.lineWidth = 9 * (1 - q) + 2; g.shadowColor = '#ff5a40'; g.shadowBlur = 20; for (const o of [0, .18]) { if (q < o) continue; g.beginPath(); g.arc(1010, 1080, 60 + (q - o) * 520, Math.PI * .72, Math.PI * 1.28); g.stroke(); } g.restore(); g.save(); g.fillStyle = '#b9a79a'; for (let i = 0; i < 9; i++) { g.globalAlpha = .6 * (1 - q); g.fillRect(180 + rnd(i + j) * 720, 660 + q * q * 420 + rnd(i * 3 + j) * 60, 5, 5); } g.restore(); } });
  g.restore(); g.save(); g.fillStyle = `rgba(0,0,0,${.3 - .2 * on})`; g.fillRect(0, 0, W, H); g.restore(); }

function sFeet(t) { const n = NF(t), C = climb(n), z = 5.2, cx = SX(n) + 14, cy = SY(n) - 175; FOOT.forEach(([j, T]) => impact(t, T, 15, .25));
  shaftwell(t, cx, cy); cam5(t, { z, x: cx, y: cy + 71, roll: .03 });
  stairs(34, 60, { lit: j => footT[j] && t > footT[j] ? .3 + .7 * Math.exp(-(t - footT[j]) * 2.5) : 0, num: j => String(j) });
  FOOT.forEach(([j, T]) => { const q = (t - T); if (q > 0 && q < .7) { g.save(); g.translate(SX(j), SY(j)); g.scale(1, .3); shock(0, 0, q / .55, '255,190,110', 150); g.restore(); dustPuff(SX(j), SY(j), q / .6, .9); } });
  hero(SX(n), -C.B * RI, S, C.pose, t, { mood: 'determined', wind: .5, blink: false }); g.restore(); }

// roof: floor 50 -> 51 ... the shaft is capped, the stairs are not
function roofBuilding(t, flick, sfn) { const y = SY(50), x = SX(50) - 262; g.save(); const bgg = g.createLinearGradient(0, y - 700, 0, y + 900); bgg.addColorStop(0, '#0d1428'); bgg.addColorStop(1, '#060912'); g.fillStyle = bgg; g.fillRect(x - 700, y - 546, 960, 2200); g.fillStyle = '#0a1020'; g.fillRect(x - 700, y, 1130, 1800);
  g.fillStyle = '#2b3350'; g.fillRect(x - 720, y - 604, 1000, 64); g.strokeStyle = 'rgba(210,225,255,.6)'; g.lineWidth = 4; g.strokeRect(x - 720, y - 604, 1000, 64); g.fillStyle = 'rgba(255,190,60,.8)'; for (let i = 0; i < 22; i++) { g.beginPath(); g.moveTo(x - 715 + i * 46, y - 546); g.lineTo(x - 692 + i * 46, y - 546); g.lineTo(x - 672 + i * 46, y - 576); g.lineTo(x - 695 + i * 46, y - 576); g.fill(); }
  line5(x - 700, y, x + 430, y, 'rgba(210,225,255,.75)', 5, 12); g.restore(); car(x, y, 330, 428, t, { disp: 'LAST FLOOR', dcol: '#ff4a3a', power: flick }, sfn); }
function skyAt(t) { const d = sm(cl((t - ST[9]) / 5.2)), gd = sm(cl((t - L60) / 1.6)); return [d, gd]; }
function sRoof(t) { const n = NF(t), C = climb(n), cx = lerp(SX(48.6), SX(n) - 10, sm(cl((t - PASTW - .3) / 1.3))), cy = lerp(SY(50), SY(n), sm(cl((t - PASTW - .3) / 1.4))) - 300, z = 1.16; const [d, gd] = skyAt(t);
  FOOT.forEach(([j, T]) => impact(t, T, 7, .22)); sky(t, d, gd, cx, cy); clouds(t, cx, cy - SY(50), .25, 1000, 7, 620, .8, d * .7, 1); clouds(t, cx, cy - SY(50), .5, 1350, 7, 760, .95, d * .6, 4);
  cam5(t, { z, x: cx, y: cy }); const flick = rnd(Math.floor(t * 14)) > .25 ? .8 : .25;
  const hx = SX(n), px = SX(50) - 262, dir = cl((hx - px) / 260 * .5 + .5) * 2 - 1;
  roofBuilding(t, flick, () => shorty(px, SY(50) - 4, 1.88, mix(PANIC, idle2(t), t > PASTW ? .75 : .3), t, { mood: 'shock', face: dir * .9, look: [Math.sign(dir) * 1.8, dir > 0 ? -.6 : .4], blink: false, shadow: false, pale: .3, crot: .2 }));
  stairs(36, 51, { lit: j => footT[j] && t > footT[j] ? .3 + .7 * Math.exp(-(t - footT[j]) * 2.5) : 0, num: j => j > 42 ? String(j) : '' });
  slabsFor(t, n, 51); const gl = t > PASTW - .55 && t < PASTW + .25; hero(hx, -C.B * RI, S, C.pose, t, { mood: gl ? 'smile' : 'determined', face: gl ? .1 : 1, wind: .8, blink: false }); bokeh5(t, .25, '255,210,150', 14, .7); g.restore(); }
function slabsFor(t, n, from) { for (let j = Math.max(from, Math.floor(n) - 8); j < n + 3; j++) { const T = footT[j]; if (!T) continue; const k = cl((t - (T - .62)) / .5); slab(j, k, String(j), t > T ? Math.exp(-(t - T) * 3) : 0); if (t > T && t < T + .6) { g.save(); g.translate(SX(j), SY(j)); g.scale(1, .28); shock(0, 0, (t - T) / .5, '255,215,140', 210); g.restore(); } } }
function sBuild(t) { const n = NF(t), C = climb(n, cl((n - 56) / 5) * .8), [d, gd] = skyAt(t); const u = t - ST[10], sd = sm(cl((t - BUILDW + .1) / .4)); const z = lerp(1.1, 1.36, sd) , cx = SX(n) + lerp(110, 70, sd), cy = SY(n) - lerp(300, 235, sd); FOOT.forEach(([j, T]) => impact(t, T, 11, .22));
  sky(t, d, gd, cx, cy); sunO(820, 1500 - d * 260, 90, d * .9, t); clouds(t * 3, cx, cy - SY(52), .25, 1050, 7, 640, .8, d * .85, 1); clouds(t * 3, cx, cy - SY(52), .55, 1420, 8, 820, .95, d * .8, 4);
  cam5(t, { z, x: cx, y: cy, roll: lerp(-.03, .03, cl(u / 3)) }); slabsFor(t, n, 51); if (n < 57) { stairs(44, 51, {}); }
  hero(SX(n), -C.B * RI, S, C.pose, t, { mood: 'determined', wind: 1, blink: false }); aura(SX(n), -C.B * RI, S, t, .35 * cl(u / 2), '255,190,90'); bokeh5(t, .4 * d, '255,210,140', 18, 1.2); g.restore(); if (n > 57) speedLines(t, .35 * cl((n - 57) / 3), 540, 1000, '255,235,200'); }
function sLeap(t) { const Lp = leap(t), [d, gd] = skyAt(t); const ld = t > LD2, q = t - LD2; const e = ld ? sm(cl(q / .7)) : 0; const cx = Lp.x + lerp(30, 0, e), cy = Lp.y - lerp(230, 300, e), z = Lp.air ? 1.0 : ld ? lerp(1.32, 1.12, e) : 1.25; impact(t, JP1, 20, .3); impact(t, LD1, 34, .4); impact(t, JP2, 16, .3); impact(t, LD2, 60, .9);
  sky(t, d, gd, cx, cy); sunO(lerp(800, 540, e), lerp(1180, 1020, e), lerp(120, 250, e), 1, t); clouds(t * 3, cx * .5, (cy - SY(70)) * .4, .3, 1250, 8, 760, .9, .9, 1); clouds(t * 4, cx * .5, (cy - SY(70)) * .4, .5, 1520, 8, 900, .95, .9, 4);
  cam5(t, { z, x: cx, y: cy, roll: Lp.air ? .06 : 0 }); const nn = Lp.n; const front = nn + (Lp.air ? 4 : 1);
  for (let j = Math.max(56, Math.floor(nn) - 13); j <= Math.min(100, front); j++) slab(j, cl((front - j) / 3.5 + .05 + (j <= 61 || j === 80 ? 1 : 0)), j % 5 === 0 || nn > 95 ? String(j) : '', (j === 80 && t > LD1 ? Math.exp(-(t - LD1) * 3) : 0) + (j === 100 && ld ? Math.exp(-q * 1.5) : 0));
  if (Lp.air) afterimages((tt, a) => { const s2 = leap(tt); fig3(s2.x, s2.y, S, s2.pose, { color: '#ffd9a0', glow: 'rgba(255,180,80,.5)', face: 1, alpha: a * .9, dim: true, shadow: false }); }, t, 6, .032);
  if (t > JP1 && t < JP1 + .7) crater(SX(61), SY(61), (t - JP1) / .7, .6); if (t > LD1 && t < LD1 + .8) crater(SX(80), SY(80), (t - LD1) / .7, .9); if (ld) { crater(SX(100), SY(100), q / 1.0, 1.2); shock(SX(100), SY(100) - 100, q / .8, '255,240,200', 900); if (q > .5) aura(SX(100), SY(100), S, t, .5 * cl((q - .5) * 2), '255,220,140'); }
  hero(Lp.x, Lp.y, S, Lp.pose, t, { mood: ld && q > .6 ? 'happy' : 'determined', face: ld && q > .6 ? 0 : 1, wind: 1, blink: false }); bokeh5(t, .5, '255,225,160', 20, 1.4); g.restore(); if (Lp.air) speedLines(t, .6, 540, 960, '255,240,210'); flash(t, LD2, .4, .6, '255,240,210'); flash(t, LD1, .25, .35, '255,240,210'); zoomBlur(t, LD2, .3, .12); }

// down again: SHORTCUT walks the 50 floors down and starts at stair one
function sStart(t) { const u = t - ST[12] + .1, down = t < STARTW - .25; const DN = ST[12] - .3; let nd = Math.max(0, 5.2 - (t - DN) * 2.75);
  const k1 = sm(cl((t - STARTW + .35) / .5)); let z = lerp(1.2, 1.17, k1), x = lerp(LX + 250, 505, sm(cl(u / 1.9))), y = lerp(960, 1000, sm(cl(u / 1.8))); impact(t, STEP1W, 26, .5);
  cam5(t, { z, x, y }); const lit = sm(cl((t - STEP1W) / .5)); lobbyBg(t, .12, .35 + .65 * lit);
  car(270, GY5, 370, 540, t, { open: 0, disp: 'OUT OF ORDER', dcol: '#ff4a3a', power: .1 }); floorGloss();
  inStairs(() => { stairs(1, 15, { lit: j => { if (j === 1) return t > STEP1W ? .7 + .6 * Math.exp(-(t - STEP1W) * 2) : 0; const T = STEP1W + .12 + (j - 1) * .055; return t > T ? .55 + .4 * Math.exp(-(t - T) * 3) : 0; }, num: j => String(j) });
    if (nd > 0) { const C = climb(5.2 - nd, 0, -1), nn = nd; const B = 5.2 - C.B; // walking down, facing left
      const Cd = climb(Math.max(0, 6 - nd), 0, -1); shorty(SX(nd), -(6 - Cd.B) * RI, S, mix(Cd.pose, { ...Cd.pose, h: [Cd.pose.h[0] + 8, Cd.pose.h[1] + 10] }, .8), t, { mood: 'sad', face: -.6, look: [-1, 1.5], pale: .9, crown: 0, shadow: false }); }
    else { const tl2 = STARTW - .15; const n1 = cl((t - STEP1W + .5) / .6); const C = climb(n1); const up = t > tl2 - .25; const idl = mix(idle2(t), up ? LOOKUP : SLUMP, up ? .5 : .7); const sc = t > STEP1W ? 1 : 0; shorty(SX(n1), -(n1 > 0 && n1 < 1 ? C.B : n1) * RI, S, n1 > 0 && n1 < 1 ? C.pose : idl, t, { mood: t > STEP1W ? 'happy' : up ? 'calm' : 'sad', face: up ? .8 : -.2, look: up ? [1, -1.6] : [0, 1.5], pale: t > STEP1W ? .9 * (1 - lit) : .9, crown: 0, scarf: sc, nobow: sc, shadow: false, wind: .4 + .6 * lit });
      if (t > STEP1W) { const q = t - STEP1W; shock(SX(1), -RI, q / .7, '255,210,120', 420); aura(SX(1), -RI, S, t, .4 * cl(1.4 - q), '255,190,90'); } } });
  bokeh5(t, .2 + .4 * lit, '255,200,120', 16, .7); g.restore(); flash(t, STEP1W, .35, .3, '255,225,170'); }

// wide tower: the shaft is capped at 50, the golden stairs keep going
function sTower(t) { const e = sm(cl((t - DONTW + .35) / 1.5)); const camY = lerp(850, -900, e), z = lerp(1.06, .98, e); const u = t - ST[13]; const dn = e;
  vgrad([[0, hexL('#050814', '#2a1a52', dn)], [.45, hexL('#0f1638', '#b8566a', dn)], [.8, hexL('#2a2550', '#ff9e58', dn)], [1, hexL('#141026', '#ffd08a', dn)]]); stars5(t, .8 * (1 - dn * .6), 150); sunO(300, 1040, 130, dn * .95, t); clouds(t * 2, 0, camY * 1.2, .3, 1150, 7, 620, .7, .3 + .6 * dn, 2);
  impact(t, LASTW, 26, .5); impact(t, DONTW, 24, .5); cam5(t, { z, x: 540, y: camY });
  const tx = 270, top = 720; g.save(); const bg3 = g.createLinearGradient(60, 0, 480, 0); bg3.addColorStop(0, '#0a1022'); bg3.addColorStop(.6, '#1c2a50'); bg3.addColorStop(1, '#0a1020'); g.fillStyle = bg3; g.fillRect(60, top, 420, 1900); for (let r = 0; r < 26; r++) for (const q of [0, 1, 6, 7]) if (rnd(r * 9 + q) > .35) { g.fillStyle = rnd(r + q * 5) > .6 ? 'rgba(255,205,120,.75)' : 'rgba(120,160,230,.35)'; g.fillRect(78 + q * 50, top + 40 + r * 62, 28, 34); }
  g.fillStyle = '#050a16'; g.fillRect(tx - 85, top, 170, 1900); g.strokeStyle = NEON; g.shadowColor = NEON; g.shadowBlur = 26; g.lineWidth = 6; for (const d of [-85, 85]) { g.beginPath(); g.moveTo(tx + d, top); g.lineTo(tx + d, 2600); g.stroke(); } g.shadowBlur = 0; g.fillStyle = '#3a4468'; g.fillRect(40, top - 64, 460, 72); g.strokeStyle = 'rgba(230,238,255,.8)'; g.lineWidth = 4; g.strokeRect(40, top - 64, 460, 72); g.restore();
  // stuck car bumps against the cap
  const bump = Math.abs(Math.sin(u * 7)) * 26 * cl(1 - (t - DONTW)); const cy = top + 220 + bump; g.save(); g.fillStyle = '#0d3348'; g.shadowColor = NEON; g.shadowBlur = 30; rrect(tx - 70, cy - 190, 140, 190, 12); g.fill(); g.strokeStyle = '#ffd87a'; g.lineWidth = 7; g.stroke(); g.restore();
  panel(tx, top - 128, 400, 96, 'LAST FLOOR', '#ff4a3a', { a: 1 }); hud('50', tx, cy + 70, NEON, 76);
  // golden switchback stairs, converging upward forever
  const FL = 15; let y = 1900, w = 420, x0 = 760; const P = [];
  for (let f = 0; f < 30; f++) { const hgt = 230 * Math.pow(.945, f), wd = w * Math.pow(.945, f), cxx = lerp(x0, 700, 1 - Math.pow(.945, f)), d = f % 2 ? 1 : -1; P.push({ y, h: hgt, w: wd, cx: cxx, d }); y -= hgt; }
  g.save(); g.lineJoin = 'round'; g.shadowColor = '#ffa830'; P.forEach((f, i) => { const grow = cl((t - ST[13] + .3) * 9 - i * .45 + 4); if (grow <= 0) return; g.beginPath(); for (let s2 = 0; s2 <= 9; s2++) { if (s2 / 9 > grow) break; const xx = f.cx + f.d * (-f.w / 2 + f.w * s2 / 9), yy = f.y - f.h * s2 / 9; if (s2) g.lineTo(xx, yy + f.h / 9); else g.moveTo(xx, yy); g.lineTo(xx, yy); if (s2 < 9) g.lineTo(xx + f.d * f.w / 9, yy); } g.strokeStyle = `rgba(255,${214 - i},${150 - i * 2},.95)`; g.lineWidth = Math.max(3, 11 * Math.pow(.96, i)); g.shadowBlur = 24; g.stroke(); }); g.restore();
  // two climbers: the hero far above, SHORTCUT low on the same stairs
  const on = (f, u2) => { const q = P[f]; const s2 = Math.min(8.99, u2 * 9), i2 = Math.floor(s2); return [q.cx + q.d * (-q.w / 2 + q.w * (i2 + .5 + .0) / 9), q.y - q.h * i2 / 9, q.d]; };
  { const a = on(3, cl(.25 + u * .13)); const C = climb(u * 2.4 + 1); shorty(a[0], a[1], .62, C.pose, t, { crown: 0, scarf: 1, nobow: 1, mood: 'smile', face: a[2], shadow: false }); const ty = camY + lerp(150, -10, sm(cl(u / 2.2))) , fp = Math.min(29, Math.log(1 - (1900 - ty) / 4181.8) / Math.log(.945)), hf = Math.floor(fp), b = on(hf, fp % 1); const C2 = climb(fp * 9, .7); g.save(); glowDot(b[0], b[1] - 50, 170, '255,230,170', .55); hero(b[0], b[1], .95, C2.pose, t, { face: b[2], wind: 1 }); g.restore(); }
  bokeh5(t, .3 + .4 * dn, '255,215,150', 18, 1); g.restore(); const tg = g.createLinearGradient(0, 0, 0, 640); tg.addColorStop(0, 'rgba(4,4,18,.72)'); tg.addColorStop(.75, 'rgba(4,4,18,.55)'); tg.addColorStop(1, 'rgba(4,4,18,0)'); g.fillStyle = tg; g.fillRect(0, 0, W, 640); }

// final: which stair are you on?
const NUMS = [1, 5, 10, 25, 50, 75, 100];
function sEnd(t) { const u = t - ST[14]; cam5(t, { z: 1 + .02 * u, x: 540, y: 960, drift: .7 }); vgrad([[0, '#140d34'], [.3, '#46275c'], [.58, '#a84d5c'], [.8, '#ee8a4a'], [1, '#5a2c3a']]); stars5(t, .35, 90); sunO(540, 1240, 130, .8, t); clouds(t, 0, 0, .3, 1330, 8, 700, .85, .9, 2);
  const hop = Math.floor(cl(u / 2.6) * 11 + .001), mk = t < COMM2 + .5 ? (hop * 3 + 1) % 7 : 3 + 0 * t; const X = i => 100 + i * 147, Y = i => 1480 - i * 58;
  NUMS.forEach((n, i) => { const x = X(i), y = Y(i), hot = i === mk; g.save(); const q = g.createLinearGradient(0, y, 0, y + 330); q.addColorStop(0, hot ? '#7a3a1a' : '#3a2230'); q.addColorStop(1, 'rgba(20,10,22,.0)'); g.fillStyle = q; g.fillRect(x - 73, y, 147, 330); g.strokeStyle = hot ? '#fff6dc' : '#ffcf7a'; g.lineWidth = hot ? 9 : 6; g.shadowColor = '#ffa830'; g.shadowBlur = hot ? 40 : 18; g.beginPath(); g.moveTo(x - 73, y + (i ? 58 : 330)); g.lineTo(x - 73, y); g.lineTo(x + 74, y); g.stroke(); g.restore(); hud(String(n), x, y + 62, hot ? '#ffffff' : '#ffd890', n === 100 ? 56 : 62, 1, hot ? 1.2 : 1); });
  const b = Math.sin(t * 6); shorty(X(0) + 10, Y(0), 1.8, mix(idle2(t), SHOW, .25 + .1 * b), t, { crown: 0, scarf: 1, nobow: 1, mood: 'smile', face: .35, shadow: false });
  const pt = mix(idle2(t), { ...CALMP, re: [-34, -128], rh: [-58, -104], le: [-26, -120], lh: [-20, -88] }, .85); hero(X(6) - 6, Y(6), 1.8, pt, t, { mood: 'happy', face: -.25, wind: .7 });
  { const x = X(mk), y = Y(mk), bo = Math.abs(Math.sin(t * 9)) * 18; if (mk > 0 && mk < 6) { hud('YOU?', x, y - 108 - bo, '#fff', 46); g.save(); g.fillStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 24; g.beginPath(); g.moveTo(x - 24, y - 72 - bo); g.lineTo(x + 24, y - 72 - bo); g.lineTo(x, y - 34 - bo); g.fill(); g.restore(); } }
  bokeh5(t, .5, '255,220,160', 20, .8); g.restore(); }

// ---------- main ----------
const CUT = [ST[2] - .12, ST[3] - .12, ST[4] - .15, ST[5] - .12, ST[6] - .22, ST[7] - .12, DARKW, FEETW, ARRW, ST[10] - .12, L60 - .02, DOWNW - .05, ST[13] - .12, ST[14] - .1];
const SCN = [sHook, sRide1, sCrowd, sFall, sLaugh, sDing, sButton, sDark, sFeet, sRoof, sBuild, sLeap, sStart, sTower, sEnd];
function render(t) { SHAKE = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  let i = 0; while (i < CUT.length && t >= CUT[i]) i++; SCN[i](t);
  [[0, 1], [2, -1], [3, 1], [5, -1], [8, 1], [11, -1], [13, 1]].forEach(([c2, d]) => whip(t, CUT[c2], .16, d)); [1, 4, 9, 12].forEach(c2 => zoomBlur(t, CUT[c2], .2, .12));
  { const pg = g.createLinearGradient(0, 1440, 0, H); pg.addColorStop(0, 'rgba(0,0,0,0)'); pg.addColorStop(1, 'rgba(0,0,0,.6)'); g.fillStyle = pg; g.fillRect(0, 1440, W, H - 1440); }
  // kinetic text
  if (i === 0) { const X = ROCKW - .1; slamL(['SHORTCUT'], -1, t, .14, { y: 1500, size: 150, dur: X - .14, col: GLD, accent: GLD, line: 0 }); slamL(['VS', 'HARD', 'WORK.'], [1, 2], t, HARDW - .22, { y: 1660, size: 150, dur: X - HARDW + .22, rc: RED });
    strip5('WHICH FLOOR ARE YOU ON?', t, ROCKW + .25, { y: 1560, col: '#ff3b2f', size: 54, dur: COMM1 - ROCKW - .6 }); if (t > COMM1) slamL(['COMMENT', 'THE', 'NUMBER', '👇'], 2, t, COMM1, { y: 1600, size: 110, dur: CUT[0] - COMM1, rot: -.03 }); }
  if (i === 1) { [[F10, '10'], [F20, '20'], [F30, '30']].forEach(([a, s2], q) => slamL([s2], -1, t, a, { y: 1690, size: 220, dur: ([F20, F30, CUT[1]][q] - a) - .1, out: .08, col: GLD, accent: NEON })); strip5('GOING UP ▲', t, ST[2] + .1, { y: 1690, col: '#0f7f9c', size: 62, dur: F10 - ST[2] - .35 }); }
  if (i === 2) slamL(['WOOOW!'], -1, t, CHEERW, { y: 1690, size: 150, dur: .9, col: GLD, accent: NEON });
  if (i === 3) { slamL(['ONE', 'STEP.'], 1, t, ONEST - .05, { y: 1640, size: 140, dur: FALLT - ONEST - .1, out: .08 }); slamL(['ONE', 'FALL.'], -1, t, LANDT - .08, { y: 1640, size: 140, dur: MOREST - LANDT - .55, out: .1, accent: '#8a93b0' }); slamL(['ONE', 'MORE', 'STEP.'], 1, t, MOREST - .3, { y: 1640, size: 120, dur: 1.1 }); }
  if (i === 4) slamL(['KEEPS', 'CLIMBING.'], 1, t, KEEPW + .15, { y: 1690, size: 120, dur: 1.4 });
  if (i === 5) { slamL(['DING.'], -1, t, DINGW, { y: 1690, size: 170, dur: .36, out: .06, col: GLD, accent: GLD }); slamL(['LAST', 'FLOOR.'], 0, t, FLIPW + .02, { y: 1690, size: 150, dur: 1.6 }); }
  if (i === 6) slamL(['NO', '51.'], 1, t, B51W, { y: 1745, size: 150, dur: 1.2 });
  if (i === 7) { FOOT.forEach(([j, T], q) => { if (t > T && t < T + .42) hud('step…', [820, 800, 830][q % 3], 1640, '#ff8a70', 70, cl((T + .42 - t) * 4), 1 + .2 * Math.exp(-(t - T) * 9)); }); }
  if (i === 9) { slamL(['51.'], 0, t, footT[51] || PASTW, { y: 1690, size: 200, dur: 1 }); }
  if (i === 10) slamL(['EVERY', 'STEP', 'BUILDS.'], 2, t, BUILDW - .1, { y: 1690, size: 120, dur: L60 - BUILDW - .2 });
  if (i === 11) { slamL(['60'], -1, t, L60, { y: 1690, size: 210, dur: L80 - L60 - .12, out: .08, col: '#ffe9b0' }); slamL(['80'], -1, t, L80, { y: 1690, size: 230, dur: L100 - L80 - .14, out: .08, col: '#ffe9b0' }); slamL(['100.'], 0, t, L100, { y: 1670, size: 270, dur: 1.5 }); }
  if (i === 12) slamL(['STAIR', 'ONE.'], 1, t, STEP1W - .1, { y: 1690, size: 160, dur: 1.2 });
  if (i === 13) { slamL(['LAST', 'FLOOR.'], 0, t, LASTW, { y: 1690, size: 140, dur: DONTW - LASTW - .2 }); slamL(['STAIRS', "DON'T."], 1, t, DONTW - .05, { y: 1690, size: 150, dur: 1.6 }); }
  if (i === 14 && t < END + .2) slamL(['COMMENT', 'YOUR', 'FLOOR', '👇'], 2, t, COMM2 - .1, { y: 1700, size: 110, dur: END - COMM2 + .1 });
  invertFrame(t, DINGW, .07); invertFrame(t, LANDT, .05); invertFrame(t, LD2, .07); flash(t, DINGW, .3, .5, '255,225,150');
  bloomCheap(i >= 10 && i !== 12 ? .2 : .28); film(t, { vig: .55, grain: .05, leak: i >= 10 && i !== 12 ? .25 : 0, leakCol: '255,170,110', warm: i === 10 || i === 11 || i === 14 ? .08 : 0, bloom: 0 });
  if (t > END) { g.save(); g.globalAlpha = cl((t - END) / .35) * .66; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); cta(t, t - END); } else captions(t);
  const f = Math.min(cl((t + .05) / .06), cl((TOTAL - .1 - t) / .5)); if (f < 1) { g.globalAlpha = 1 - f; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } }
window.KT = { HARDW, ROCKW, COMM1, F10, F20, F30, CHEERW, ONEST, FALLT, LANDT, MOREST, LAUGHW, KEEPW, CARBY, DINGW, FLIPW, DOORW, BTNW, B51W, DARKW, FEETW, ARRW, PASTW, BUILDW, L60, JP1, LD1, JP2, LD2, STARTW, STEP1W, LASTW, DONTW, WHICH2, COMM2, END, CUT, FOOT, HOOKF: [footH(2), footH(3)], F4: [1, 2, 3].map(q => ST[4] - .25 + (q - .5) * (ONEST - .5 - ST[4]) / 3), F5: [10, 11, 12, 13, 14, 15, 16, 17].map(j => ST[5] - .2 + (j - .5 - 9.5) / 2.05) };
