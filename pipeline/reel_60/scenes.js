// reel_60 — "PICK YOUR JOB. WHO MAKES IT ACROSS?" 12 job stickmen cross one glass bridge over a night canyon; signs
// TOO TIRED / WHAT IF I FAIL? / EVERYONE QUIT / ONE MORE SCROLL / NOBODY SEES ME stop them one by one; the storm breaks the
// glass, the STUDENT slips and hangs; the NURSE (red scarf), almost across, turns around, runs back and pulls him up — they
// cross together. "It was never the job. It was who reached back." Interactive: comment your job.
// ---------- key times ----------
const PICK = wd(0, 0), WHO = wd(0, 3), COMM1 = wd(1, 0), TWELVE = wd(2, 0), GLASSW = wd(2, 3), NOWAY = wd(2, 5);
const G1 = wd(3, 2), CHEF = wd(3, 5), DRIVER = wd(3, 9), G2 = wd(4, 2), CRACK = wd(4, 7), ARTIST = wd(4, 10), SOLD = wd(4, 13);
const G3 = wd(5, 2), ENG = wd(5, 5), DOC = wd(5, 10), G4 = wd(6, 0), PROG = wd(6, 4), TEACH = wd(6, 7);
const G5 = wd(7, 0), BUILD = wd(7, 4), FARMR = wd(7, 10), TWO = wd(8, 0), STORM = wd(8, 4), BREAK = wd(8, 7), SLIP = wd(8, 11);
const NURSEW = wd(9, 1), ACROSS = wd(9, 4), TURN = wd(9, 6), WBACK = wd(9, 9), PULL = wd(10, 1), TOGETHER = wd(10, 10);
const NEVERJ = wd(11, 2), JOBW = wd(11, 4), REACHW = wd(12, 3), WHAT2 = wd(13, 1), COMM2 = wd(13, 4), END = lend(13) + .35;
const TW = ST[2] - .3;                 // they start walking
const V = 112;
function UC(t) { const d = t - TW; return d <= 0 ? 0 : d < .8 ? V * d * d / 1.6 : V * (d - .4); }
function P0(u) { return [u, 0]; }
// ---------- runners (front -> back) ----------
const R = [
  { n: 'SOLDIER', hair: 'spike', f: SOLD, ty: 'back' },
  { n: 'DOCTOR', hair: 'tuft', f: DOC, ty: 'sit' },
  { n: 'ENGINEER', hair: 'spike', f: ENG, ty: 'blame' },
  { n: 'CHEF', hair: 'tuft', f: CHEF, ty: 'sit' },
  { n: 'PROGRAMMER', hair: 'tuft', f: PROG, ty: 'phone' },
  { n: 'FARMER', hair: null, f: FARMR, ty: 'dark' },
  { n: 'DRIVER', hair: 'spike', f: DRIVER, ty: 'nap' },
  { n: 'TEACHER', hair: 'bun', f: TEACH, ty: 'phone' },
  { n: 'ARTIST', hair: 'long', f: ARTIST, ty: 'freeze' },
  { n: 'BUILDER', hair: 'spike', f: BUILD, ty: 'dark' },
  { n: 'NURSE', hair: 'long', f: 1e9, ty: 'win' },
  { n: 'STUDENT', hair: 'tuft', f: 1e9, ty: 'saved' },
];
const NR = R.length, FI = 10, SI = 11;
const EV = [...new Set(R.map(r => r.f).filter(f => f < 1e8))].sort((a, b) => a - b);
function spacing(n) { return n <= 1 ? 0 : Math.min(190, 1000 / (n - 1)); }
function cfgAt(tt) { const act = R.map((r, i) => i).filter(i => R[i].f > tt); const n = act.length, D = spacing(n), o = {}; act.forEach((i, j) => o[i] = ((n - 1) / 2 - j) * D); return o; }
const CFG0 = cfgAt(-1), CFGS = EV.map(e => cfgAt(e + .001));
function slotU(i, t) { let s = CFG0[i] ?? 0; EV.forEach((e, k) => { if (t > e && CFGS[k][i] !== undefined) s = lerp(s, CFGS[k][i], sm((t - e - .15) / 1.1)); }); return s; }
function alive(t) { return R.filter(r => r.f > t).length; }
// ---------- bridge geometry ----------
const PNW = 110, BR0 = -1400;
const uNat = UC(SLIP) + slotU(SI, SLIP);
const JG = Math.ceil((uNat - BR0) / PNW) - 1;            // gap panel (student falls into it)
const EDGE = BR0 + (JG + 1) * PNW;                         // front edge of the gap
const US0 = EDGE - 14;                                    // student hangs here
const UEND = Math.max(UC(NURSEW) + slotU(FI, NURSEW) + 60, EDGE + 380);  // far cliff starts here
const UN1 = Math.min(UC(TURN) + slotU(FI, TURN), UEND - 60);
const RB1 = PULL - .55;                                    // nurse arrives at the student
const WT0 = PULL + 1.05, SPD2 = 140;                       // walk together
const ARR = WT0 + (UEND + 150 - (US0 + 64)) / SPD2;
function fallT(j) { if (j === JG) return SLIP - .12; if (j >= JG - 3 && j < JG) return BREAK - .05 + (JG - 1 - j) * .09 + rnd(j) * .06; return 1e9; }
function crackK(j, t) { const u = BR0 + j * PNW; let k = 0; const c1 = UC(CRACK) + 40; if (Math.abs(u - c1) < 420) k = Math.max(k, cl((t - CRACK + .1 - Math.abs(u - c1) / 1800) / .35)); if (t > STORM - .2 && j >= JG - 7 && j <= JG + 3) k = Math.max(k, cl((t - STORM + .2) / 1.2)); return k; }
// ---------- extra poses ----------
Object.assign(PZ, {
  hang: { h: [0, -158], n: [0, -138], hip: [2, -76], le: [-16, -176], re: [14, -178], lh: [-12, -204], rh: [12, -205], lk: [-4, -38], rk: [12, -40], lf: [-8, 0], rf: [16, 2] },
  hang2: { h: [-6, -160], n: [-2, -138], hip: [6, -76], le: [-18, -178], re: [12, -176], lh: [-12, -204], rh: [12, -205], lk: [14, -40], rk: [-2, -36], lf: [6, -4], rf: [-4, 4] },
  pullK: { h: [26, -128], n: [18, -108], hip: [-8, -52], le: [34, -72], re: [40, -70], lh: [62, -6], rh: [66, -2], lk: [26, -42], rk: [-30, -8], lf: [28, 0], rf: [-60, 0] },
  pullUp: { h: [-12, -150], n: [-10, -130], hip: [-14, -66], le: [12, -102], re: [16, -98], lh: [40, -84], rh: [44, -80], lk: [6, -34], rk: [-30, -30], lf: [20, 0], rf: [-40, 0] },
  sitSad: { h: [16, -104], n: [6, -88], hip: [-8, -24], le: [16, -60], re: [20, -58], lh: [36, -44], rh: [40, -42], lk: [26, -50], rk: [32, -48], lf: [46, 0], rf: [52, 0] },
});
// runner state
function runner(i, t) { const r = R[i]; let u, walking = t > TW, fail = t > r.f, ft = t - r.f;
  if (!fail) u = UC(t) + slotU(i, t); else u = UC(r.f) + slotU(i, r.f);
  if (fail && r.ty === 'back') u -= Math.max(0, ft - .35) * 70;
  if (fail && r.ty === 'freeze') u -= sm((ft - 1.9) / 1.4) * 260;
  return { u, walking: walking && !fail, ft, fail }; }
// nurse + student custom paths
function nurse(t) { // returns {u, face, p, mood}
  let u, face = 1, p, mood = 'determined';
  const ph = (t - TW) * 10.5 + 17;
  if (t < TURN) { const nat = UC(t) + slotU(FI, t); u = Math.min(nat, UEND - 60); if (t < TW) p = idle2(t + 10, 1); else { const stopK = sm((nat - (UEND - 60) + 40) / 40); p = mix(gait(ph, .22), idle2(t), stopK); }
    if (t > SLIP && t < TURN) { mood = 'shock'; } }
  else if (t < WBACK) { u = UN1; const k = sm((t - TURN) / .35); face = k > .5 ? -1 : 1; p = idle2(t); mood = 'shock'; }
  else if (t < RB1) { const k = (t - WBACK) / (RB1 - WBACK); const e = k < .15 ? k * k / .3 : k; u = lerp(UN1, US0 + 64, Math.min(1, e / .925)); face = -1; p = gait((t - WBACK) * 15, .85); mood = 'determined'; }
  else if (t < WT0) { u = US0 + 64; face = -1; const k1 = sm((t - RB1) / .25), k2 = sm((t - PULL - .1) / .6), k3 = sm((t - PULL - .75) / .3);
    p = mix(mix(mix(gait(5, .85), PZ.pullK, k1), PZ.pullUp, k2), idle2(t), k3); if (k3 > .5) face = 1; mood = k3 > .3 ? 'smile' : 'determined'; }
  else { const d = Math.min(t - WT0, ARR - WT0); u = US0 + 64 + SPD2 * d; const w = t < ARR; p = w ? gait((t - WT0) * 12, .3) : idle2(t); mood = 'smile';
    if (!w) p = mix(gait((ARR - WT0) * 12, .3), idle2(t), sm((t - ARR) / .4)); }
  return { u, face, p, mood }; }
function student(t) {
  let u, face = 1, p, mood = 'determined', dy = 0; const ph = (t - TW) * 10.5 + 29;
  if (t < SLIP - .2) { u = UC(t) + slotU(SI, t); p = t < TW ? idle2(t + 11, 1) : gait(ph, .22); if (t > STORM) mood = 'shock'; }
  else if (t < PULL - .05) { const k = sm((t - SLIP + .2) / .3); u = lerp(UC(SLIP - .2) + slotU(SI, SLIP - .2), US0, k); const dk = cl((t - SLIP + .05) / .22);
    dy = 205 * S0 * (dk * dk) + (dk >= 1 ? Math.sin((t - SLIP) * 9) * 4 * Math.exp(-(t - SLIP) * 2) : 0); p = mix(gait(ph, .22), Math.sin(t * 5) > 0 ? PZ.hang : PZ.hang2, Math.min(1, k * 1.5)); if (dk >= 1) p = mix(PZ.hang, PZ.hang2, .5 + .5 * Math.sin(t * 6)); mood = 'shock'; }
  else if (t < WT0) { u = US0; const k = sm((t - PULL + .05) / .75); dy = 205 * S0 * (1 - k); p = mix(mix(PZ.hang, K.crouch, sm(k / .7)), idle2(t), sm((k - .7) / .3)); mood = k > .8 ? 'smile' : 'shock'; }
  else { const d = Math.min(t - WT0, ARR - WT0); u = US0 + SPD2 * d; const w = t < ARR; p = w ? gait((t - WT0) * 12 + 2.5, .3) : mix(gait((ARR - WT0) * 12 + 2.5, .3), idle2(t + 3), sm((t - ARR) / .4)); mood = 'smile'; }
  return { u, face, p, mood, dy }; }
// ---------- world ----------
function bgSky(t, C) { const dawn = sm((t - ARR - .2) / 2.5); const storm = sm((t - STORM + .6) / .8) * (1 - sm((t - PULL) / 1.5));
  g.save(); g.setTransform(1, 0, 0, 1, 0, 0);
  const old = GY5; GY5 = 1500; skyMix('night', 'dawn', dawn); GY5 = old;
  if (storm > 0) { g.fillStyle = `rgba(8,10,18,${.6 * storm})`; g.fillRect(0, 0, W, H); }
  stars5(t, (1 - dawn) * (1 - storm) * .9, 150);
  const mA = (1 - dawn) * (1 - storm); if (mA > 0) moon(905, 600, 40, mA * .8);
  const pan = C.fx, deckY = H / 2 + (0 - C.fy) * C.z;
  // far canyon walls (mesas), parallax
  [[.06, '#0d1124', deckY - 330, 260, 11], [.12, '#0a0d1c', deckY - 190, 200, 23], [.2, '#080a16', deckY - 60, 150, 37]].forEach(([par, col, base, amp, sd]) => { g.fillStyle = col; g.beginPath(); g.moveTo(-50, H); for (let x = -50; x <= W + 60; x += 30) { const xx = x + pan * par; const q = Math.floor(xx / 140); const mesa = rnd(q + sd) > .45 ? 1 : .35; const hgt = amp * mesa * (.7 + .3 * rnd(q + sd * 3)) + 14 * Math.sin(xx * .05); g.lineTo(x, base - hgt); } g.lineTo(W + 60, H); g.closePath(); g.fill();
    g.strokeStyle = 'rgba(140,160,230,.12)'; g.lineWidth = 2; for (let k = 1; k < 4; k++) { g.beginPath(); g.moveTo(0, base + k * 50); g.lineTo(W, base + k * 50 - 20); g.stroke(); } });
  // the far side glow (destination) to the right
  const dist = UEND - C.fx; const gx = W / 2 + Math.min(900, Math.max(380, dist * .12)) ; glowDot(gx, deckY - 120, 520, '255,200,110', .22 + .5 * dawn);
  if (dawn > 0) sun5(W * .72, deckY - 80 - dawn * 260, 70, dawn, t);
  // abyss below the deck
  const q = g.createLinearGradient(0, deckY, 0, H); q.addColorStop(0, 'rgba(10,14,28,.0)'); q.addColorStop(.25, 'rgba(6,8,18,.85)'); q.addColorStop(1, 'rgba(0,0,2,1)'); g.fillStyle = q; g.fillRect(0, deckY, W, H - deckY);
  // mist band + tiny river far below
  g.save(); g.globalCompositeOperation = 'lighter'; for (let i = 0; i < 6; i++) { const yy = deckY + 230 + i * 18, xx = ((-pan * .35 + i * 260 + t * 14) % 1600 + 1600) % 1600 - 260; const m = g.createRadialGradient(xx, yy, 10, xx, yy, 380); m.addColorStop(0, `rgba(120,140,210,${.08 + .05 * dawn})`); m.addColorStop(1, 'rgba(120,140,210,0)'); g.fillStyle = m; g.save(); g.translate(xx, yy); g.scale(1, .25); g.translate(-xx, -yy); g.fillRect(xx - 380, yy - 380, 760, 760); g.restore(); } g.restore();
  g.strokeStyle = 'rgba(120,180,255,.35)'; g.shadowColor = 'rgba(120,180,255,.9)'; g.shadowBlur = 14; g.lineWidth = 3; g.beginPath(); for (let x = 0; x <= W; x += 20) { const yy = deckY + 560 + 18 * Math.sin((x + pan * .3) * .006); x ? g.lineTo(x, yy) : g.moveTo(x, yy); } g.stroke(); g.shadowBlur = 0;
  g.restore(); }
function panelState(j, t) { const ft = fallT(j); if (t < ft) return { dy: 0, rot: 0, a: 1 }; const k = t - ft; return { dy: 900 * k * k, rot: (rnd(j) - .5) * 2.4 * k, a: 1 - cl((k - .5) / .5) }; }
function bridge(t, C) { const x0 = C.fx - 1300 / C.z, x1 = C.fx + 1300 / C.z; const j0 = Math.max(0, Math.floor((x0 - BR0) / PNW)), j1 = Math.min(Math.ceil((UEND - BR0) / PNW) - 1, Math.ceil((x1 - BR0) / PNW));
  const goldAt = x => t > ARR ? sm((t - ARR - .25 - (UEND - x) / 2200) / .5) : 0;
  // rail posts + rail (behind runners)
  g.save(); g.strokeStyle = 'rgba(170,200,255,.28)'; g.lineWidth = 3; for (let j = j0; j <= j1; j += 2) { const ps = panelState(j, t); if (ps.dy > 2) continue; const x = BR0 + j * PNW; g.beginPath(); g.moveTo(x, 0); g.lineTo(x, -118); g.stroke(); }
  g.beginPath(); let on = false; for (let j = j0; j <= j1 + 1; j++) { const x = BR0 + j * PNW; const br = panelState(Math.min(j, j1), t).dy > 2 || (j > j0 && panelState(j - 1, t).dy > 2); if (br) { on = false; continue; } on ? g.lineTo(x, -118) : g.moveTo(x, -118); on = true; } g.stroke(); g.restore();
  // panels
  for (let j = j0; j <= j1; j++) { const ps = panelState(j, t); if (ps.a <= 0) continue; const x = BR0 + j * PNW, gk = goldAt(x + PNW / 2), ck = crackK(j, t);
    g.save(); g.globalAlpha = ps.a; g.translate(x + PNW / 2, ps.dy); g.rotate(ps.rot);
    g.fillStyle = gk > 0 ? `rgba(255,200,110,${.15 + .25 * gk})` : 'rgba(150,200,255,.13)'; g.fillRect(-PNW / 2 + 2, 0, PNW - 4, 16);
    const ec = gk > 0 ? `rgba(255,${lerp(225, 205, gk) | 0},${lerp(255, 130, gk) | 0},.95)` : 'rgba(185,225,255,.85)';
    g.strokeStyle = ec; g.shadowColor = ec; g.shadowBlur = 14 + 10 * gk; g.lineWidth = 3; g.beginPath(); g.moveTo(-PNW / 2 + 2, 0); g.lineTo(PNW / 2 - 2, 0); g.stroke(); g.shadowBlur = 0; g.lineWidth = 1.5; g.strokeStyle = 'rgba(185,225,255,.4)'; g.strokeRect(-PNW / 2 + 2, 0, PNW - 4, 16);
    // underside truss
    g.strokeStyle = 'rgba(150,180,240,.16)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-PNW / 2, 16); g.lineTo(0, 46); g.lineTo(PNW / 2, 16); g.moveTo(-PNW / 2, 46); g.lineTo(PNW / 2, 46); g.stroke();
    if (ck > 0) { g.strokeStyle = `rgba(230,245,255,${.85 * ps.a})`; g.shadowColor = 'rgba(160,210,255,1)'; g.shadowBlur = 8; g.lineWidth = 2; const cx = (rnd(j * 3) - .5) * PNW * .5; for (let r2 = 0; r2 < 5; r2++) { const an = rnd(j * 7 + r2) * 3.14 + .1, L = (20 + rnd(j + r2 * 5) * 50) * ck; g.beginPath(); g.moveTo(cx, 3); g.lineTo(cx + Math.cos(an) * L * .5, 3 + Math.abs(Math.sin(an)) * 6); g.lineTo(cx + Math.cos(an) * L, 4 + Math.abs(Math.sin(an)) * 11); g.stroke(); } }
    g.restore();
    // shatter burst when it starts falling
    const ft = fallT(j); if (t > ft && t < ft + .6) { shards(x + PNW / 2, 6, ft, t, 14, '#cfe8ff'); } }
  // far cliff
  if (UEND < x1 + 200) { g.save(); g.fillStyle = '#0a0b14'; g.beginPath(); g.moveTo(UEND, 0); for (let x = UEND; x < UEND + 2600; x += 60) g.lineTo(x, -6 - 10 * rnd(x)); g.lineTo(UEND + 2600, 3000); g.lineTo(UEND - 60, 3000); for (let y = 2400; y > 0; y -= 80) g.lineTo(UEND - 20 * rnd(y), y); g.closePath(); g.fill();
    const da = .4 + .6 * sm((t - ARR) / 1.5); g.strokeStyle = `rgba(255,205,130,${.55 * da})`; g.shadowColor = 'rgba(255,190,100,1)'; g.shadowBlur = 18; g.lineWidth = 4; g.beginPath(); g.moveTo(UEND, 2); g.lineTo(UEND + 2600, 2); g.stroke(); g.restore();
    glowDot(UEND + 420, -60, 520, '255,200,110', .25 + .35 * sm((t - ARR) / 1.5)); }
  // near-side void under the hole: nothing else
}
function arch(u, txt, t, at, col = '#ff3b2f') { const k = t - at; if (k < 0) return; const e = backOut(cl(k / .45)); g.save(); g.font = '900 40px Mont'; const tw = g.measureText(txt).width + 54, hgt = 330 * e; const a = [u - tw / 2 + 24, 0], b = [u + tw / 2 - 24, 0];
  g.globalAlpha *= cl(k / .2);
  [a, b].forEach(p => { g.fillStyle = '#121626'; g.strokeStyle = 'rgba(200,210,255,.6)'; g.lineWidth = 4; g.fillRect(p[0] - 12, p[1] - hgt, 24, hgt); g.strokeRect(p[0] - 12, p[1] - hgt, 24, hgt); });
  const fl = 1 - (rnd(Math.floor(t * 24) + Math.floor(u)) > .93 ? .5 : 0);
  g.save(); g.translate(u, -hgt - 10); g.fillStyle = 'rgba(8,8,14,.92)'; g.strokeStyle = col; g.shadowColor = col; g.shadowBlur = 30 * fl; g.lineWidth = 5; rrect(-tw / 2, -40, tw, 80, 14); g.fill(); g.stroke();
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = col; g.globalAlpha *= fl; g.fillText(txt, 0, 2); g.restore();
  glowDot(u, -hgt, 260, '255,60,50', .22 * (1 - cl((k - 1.5) / 2) * .5)); g.restore(); }
// ---------- draw one runner ----------
const S0 = 1.0;
function drawRunner(i, t, z) { const r = R[i]; let st = runner(i, t), ft = st.ft; let x, y = 0;
  let p, face = 1, mood = 'determined', col, sx = S0, extra = {}, phase = (t - TW) * 10.5 + i * 1.7, dy = 0;
  const greyK = st.fail ? sm((ft - 1.1) / .8) : 0; const aside = st.fail ? sm(ft / .5) : 0;
  if (i === FI) { const n = nurse(t); x = n.u; p = n.p; face = n.face; mood = n.mood; }
  else if (i === SI) { const s = student(t); x = s.u; p = s.p; face = s.face; mood = s.mood; dy = s.dy; }
  else { x = st.u;
    if (!st.fail) { p = t < TW ? idle2(t + i, 1) : gait(phase, .22); if (t < TW) mood = 'neutral'; }
    else { const ty = r.ty, tr = sm(ft / .35);
      if (ty === 'sit') { p = mix(gait(phase, .22), PZ.sitG, tr); mood = 'tired'; }
      else if (ty === 'nap') { p = mix(gait(phase, .22), PZ.lieG, tr); mood = 'calm'; extra.blink = 1; }
      else if (ty === 'freeze') { p = ft < 1.9 ? tremble(PZ.look, t, 3) : mix(PZ.look, K.crouch, sm((ft - 1.9) / .3)); mood = 'shock'; extra.look = [1, 2]; }
      else if (ty === 'back') { if (ft < .35) p = mix(gait(phase, .22), idle2(t), tr); else { p = gait((t - r.f) * 9, .18); face = -1; } mood = 'sad'; }
      else if (ty === 'blame') { p = mix(gait(phase, .22), PZ.blame, tr); face = ft > .2 ? -1 : 1; mood = 'angry'; extra.talk = ft < 1.6 ? t : 0; }
      else if (ty === 'phone') { p = mix(gait(phase, .22), PZ.sitPh, tr); mood = 'neutral'; extra.look = [1, -1.5]; }
      else if (ty === 'dark') { p = mix(gait(phase, .22), PZ.sitSad, tr); mood = 'sad'; }
    } }
  y = dy; if (i !== FI && i !== SI) { y += aside * 0; sx *= 1 - aside * .06; }
  if (greyK > 0) col = `rgb(${lerp(251, 120, greyK) | 0},${lerp(250, 124, greyK) | 0},${lerp(246, 140, greyK) | 0})`;
  if (i === FI && t > WBACK - .1 && t < PULL + .9) { const a = sm((t - WBACK + .1) / .3) * (1 - sm((t - PULL - .5) / .4)); aura(x, y, sx, t, a * .8, '255,200,90'); }
  if (i === FI && t > WBACK && t < RB1) speedLines(t, .25, x + 200, y - 100);
  fig3(x, y, sx, p, { hair: r.hair, mood, face, t, color: col, accent: i === FI ? '#ff3b2f' : undefined, wind: (t > STORM && t < ARR) ? 1 : .3, ...extra });
  accessory(r.n, x, y, sx, p, face, t, greyK > .5 ? '#9a9caa' : undefined);
  if (st.fail) { const ty = r.ty;
    if (ty === 'phone') { const fl = face < -.3 ? -1 : 1; const h = [x + p.rh[0] * sx * fl, y + p.rh[1] * sx]; phone(h[0] + 4, h[1] - 6, .9, .15, { screen: 1, t }); glowDot(h[0], h[1] - 10, 140, '140,180,255', .55); }
    if (ty === 'nap') for (let q = 0; q < 3; q++) { const kk = ((ft * .5) + q / 3) % 1; g.save(); g.globalAlpha = Math.sin(Math.PI * kk) * .8; g.fillStyle = '#cfd8ff'; g.font = '900 34px Mont'; g.fillText('z', x - 100 + kk * 40 + q * 8, y - 60 - kk * 110); g.restore(); }
    if (ty === 'freeze' && ft > 1.9 && ft < 3.4) { dustPuff(x + 30, y, (ft - 1.9) / 1.2, 1.4); }
  }
  // label
  const n = alive(t), D = spacing(Math.max(2, n)); const row = (2 - i % 3) * (1 - sm((D - 120) / 60));
  const low = st.fail && r.ty === 'nap' ? 90 : st.fail && /sit|phone|dark/.test(r.ty) ? 150 : 215;
  let ly = y - low * sx - row * 52; if (i === SI && dy > 20) ly = -130; if (i === FI && t > PULL) { const d = Math.abs(nurse(t).u - student(t).u); ly -= 56 * (1 - sm((d - 150) / 60)); }
  const pop = Math.max(0, 1 - Math.abs(t - (COMM1 + i * .09)) / .18) + Math.max(0, 1 - Math.abs(t - r.f) / .2) + (i === FI ? Math.max(0, 1 - Math.abs(t - NURSEW) / .25) : 0) + (i === SI ? Math.max(0, 1 - Math.abs(t - SLIP) / .25) : 0);
  const outK = st.fail ? cl((ft - .2) / .5) : 0;
  const la = (t > NEVERJ) ? 1 - sm((t - NEVERJ) / .5) : st.fail ? 1 - sm((ft - 2.6) / .8) * .55 : 1;
  if (row > .02) line5(x, y - 200 * sx + 6, x, ly + 22, 'rgba(220,230,255,.25)', 2, 0);
  label(r.n, x, ly, Math.min(1.25, 1 / Math.max(.7, z)) * (n > 8 ? .88 : 1) * ((i === FI || i === SI) && t > TWO ? 1.15 : 1), la, { out: outK, pop: Math.min(1, pop), gold: i === FI && t > NURSEW - .1 });
  return [x, y]; }
// ---------- camera ----------
function victimsAt(t) { const gates = [[G1 - .3, [3, 6]], [G2 - .3, [8, 0]], [G3 - .3, [2, 1]], [G4 - .3, [4, 7]], [G5 - .3, [9, 5]]]; let v = gates[0][1]; gates.forEach(([a, l]) => { if (t >= a) v = l; }); return v; }
function camAt(t) { let gx = UC(t);
  const vs = victimsAt(t); let vx = 0; vs.forEach(i => { vx += runner(i, t).u / vs.length; });
  const W1 = kf([[0, 0], [G1 - .2, 0], [G1 + .4, .85], [DRIVER + 1.4, .85], [G2 - .3, .5], [G2 + .3, .85], [SOLD + 1.2, .85], [G3 - .3, .5], [G3 + .3, .85], [DOC + 1.2, .85], [G4 - .3, .5], [G4 + .3, .85], [TEACH + 1.2, .85], [G5 - .3, .5], [G5 + .3, .85], [FARMR + 1.0, .85], [TWO - .1, 0]], t);
  let fx = lerp(gx, vx, W1), fy = 0;
  // finale: follow the pair
  const pk = sm((t - TWO + .3) / .8); if (pk > 0) { const a = nurse(t).u, b = student(t).u; fx = lerp(fx, (a + b) / 2, pk); }
  if (t > ARR - .5) fx = lerp(fx, UEND + 60, sm((t - ARR + .5) / 2));
  const z = kf([[0, .98], [WHO, 1.03], [ST[2] - .2, 1.0], [NOWAY, .95], [G1, 1.25], [DRIVER + 1, 1.35], [G2, 1.3], [SOLD + 1, 1.4], [G3, 1.35], [DOC + 1, 1.45], [G4, 1.4], [TEACH + 1, 1.55], [G5, 1.5], [FARMR + 1, 1.55], [TWO, 1.35], [STORM, 1.25], [BREAK, 1.2], [SLIP, 1.55], [SLIP + 1, 1.75], [NURSEW, 1.4], [TURN, 1.5], [WBACK, 1.3], [PULL, 1.75], [PULL + 1.2, 1.55], [TOGETHER, 1.25], [ARR + .5, 1.2], [NEVERJ, 1.15], [END, .95]], t);
  const yo = kf([[0, -250], [SLIP, -250], [SLIP + .5, -150], [PULL + .9, -150], [PULL + 1.6, -250], [NEVERJ, -270], [END, -280]], t);
  return { fx, fy: fy + yo, z }; }
// ---------- render ----------
function render(t) { SHAKE = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  [G1, G2, G3, G4, G5].forEach(a => impact(t, a - .05, 14, .35)); impact(t, STORM, 22, .5); impact(t, BREAK - .05, 18, .45); impact(t, SLIP - .12, 16, .4); impact(t, PULL + .4, 8, .3);
  const C = camAt(t);
  bgSky(t, C);
  cam5(t, { z: C.z, x: C.fx, y: C.fy, roll: (t > STORM && t < PULL) ? Math.sin(t * 1.3) * .012 : 0 });
  // gates
  const gates = [['TOO TIRED', [3, 6], G1], ['WHAT IF I FAIL?', [8, 0], G2], ['EVERYONE QUIT', [2, 1], G3], ['ONE MORE SCROLL', [4, 7], G4], ['NOBODY SEES ME', [9, 5], G5]];
  gates.forEach(([txt, vs, at], gi) => { const nx = gi < 4 ? gates[gi + 1][2] - .3 : TWO + .5; const fa = 1 - sm((t - nx) / .5); if (fa <= 0) return; g.save(); g.globalAlpha = fa; const u = vs.reduce((s, i) => s + UC(R[i].f) + slotU(i, R[i].f), 0) / vs.length + 60; if (t > at - .3 && Math.abs(UC(t) - u) < 2400) arch(u, txt, t, at - .3); g.restore(); });
  bridge(t, C);
  // runners: student behind deck? no — draw all after deck
  const ord = [...Array(NR).keys()].filter(i => i !== FI && i !== SI).reverse();
  ord.forEach(i => { const st = runner(i, t); if (Math.abs(st.u - C.fx) < 1500) drawRunner(i, t, C.z); });
  const sp = drawRunner(SI, t, C.z); const np = drawRunner(FI, t, C.z);
  // hands-grip glow when hanging / pull
  if (t > SLIP && t < PULL + .6) { glowDot(US0, 2, 50, '255,230,200', .5); }
  if (t > PULL - .1 && t < PULL + .9) shock(US0 + 30, -60, (t - PULL + .1) / .8, '255,215,140', 360);
  // storm FX in world
  if (t > STORM - .2 && t < PULL + .3) { const fx = np[0]; bolt(fx + 260, -1500, fx + 160, 0, t, STORM - .05, 3); bolt(US0 - 180, -1500, US0 - 220, 0, t, BREAK - .1, 9); bolt(fx - 300, -1500, fx - 200, 0, t, TURN - .1, 17); }
  if (t > ARR + .1 && t < ARR + 1.4) shock(UEND + 80, -10, (t - ARR - .1) / 1.2, '255,215,150', 520);
  g.restore();
  // screen-space weather
  if (t > STORM - .4 && t < PULL + .8) { const a = sm((t - STORM + .4) / .5) * (1 - sm((t - PULL - .2) / .6)); rain(t, a, 150, 'rgba(200,215,255,.45)'); speedLines(t, .14 * a, W * 1.2, H * .4); }
  [STORM - .05, BREAK - .1, TURN - .1].forEach(a => flash(t, a, .25, .5, '210,225,255'));
  flash(t, ARR + .1, .5, .35, '255,220,160'); flash(t, PULL + .2, .3, .25, '255,220,160');
  [G1, G2, G3, G4, G5, STORM].forEach(a => zoomBlur(t, a - .05, .22, .1)); whip(t, WBACK - .1, .2, -1);
  { const pg = g.createLinearGradient(0, 1480, 0, H); pg.addColorStop(0, 'rgba(0,0,0,0)'); pg.addColorStop(1, 'rgba(0,0,0,.7)'); g.fillStyle = pg; g.fillRect(0, 1480, W, H - 1480); }
  // LEFT counter
  const cHide = sm((t - SLIP + .3) / .3) * (1 - sm((t - PULL - .6) / .4)); if (t > TW - .5 && t < NEVERJ && cHide < 1) { const n = alive(t), lastE = EV.filter(e => e <= t).pop() || -9, pop = Math.max(0, 1 - (t - lastE) / .35); g.save(); g.globalAlpha = cl((t - TW + .5) / .4) * (1 - sm((t - NEVERJ + .5) / .5)) * (1 - cHide); g.translate(W / 2, 1535); g.scale(1 + pop * .35, 1 + pop * .35); g.font = '900 78px Mont'; g.textAlign = 'right'; g.textBaseline = 'middle'; g.fillStyle = n <= 2 ? GOLDA : '#ff3b2f'; g.shadowColor = g.fillStyle; g.shadowBlur = 30; g.fillText(String(n), -10, 0); g.textAlign = 'left'; g.fillStyle = '#fff'; g.shadowColor = 'rgba(0,0,0,.8)'; g.fillText('LEFT', 10, 0); g.restore(); }
  // kinetic text
  const sl = (w, red, at, o = {}) => slamL(w, red, t, at, { y: 1700, size: 120, ...o });
  if (t < TWELVE - .3) { sl(['PICK', 'YOUR', 'JOB.'], 2, -.15, { size: 150, dur: WHO - .3 + .15, out: .08 }); if (t > WHO - .2) sl(['WHO', 'MAKES', 'IT', 'ACROSS?'], [3], WHO - .2, { size: 110, dur: COMM1 - WHO - .1, out: .08 }); if (t > COMM1 - .15) sl(['COMMENT', 'YOUR', 'JOB', '👇'], 0, COMM1 - .15, { size: 110, dur: TWELVE - COMM1 - .3 }); }
  if (t > TWELVE - .1 && t < G1 - .3) sl(['12', 'JOBS.', '1', 'GLASS', 'BRIDGE.'], [0, 3], TWELVE - .1, { size: 110, dur: G1 - TWELVE - .45 });
  const gs = [[['TOO', 'TIRED.'], G1], [['WHAT', 'IF', 'I', 'FAIL?'], G2], [['EVERYONE', 'QUIT.'], G3], [['ONE', 'MORE', 'SCROLL.'], G4], [['NOBODY', 'SEES', 'ME.'], G5]];
  gs.forEach(([w, a]) => { if (t > a - .15 && t < a + 1.6) sl(w, w.length - 1, a - .15, { size: 120, dur: 1.4 }); });
  if (t > TWO - .1 && t < STORM - .3) sl(['2', 'LEFT.'], 0, TWO - .1, { size: 150, dur: STORM - TWO - .4, rc: GOLDA });
  if (t > STORM - .1 && t < SLIP - .3) sl(['THE', 'STORM.'], 1, STORM - .1, { size: 140, dur: SLIP - STORM - .4 });
  if (t > TURN - .2 && t < PULL - .3) sl(['SHE', 'WALKED', 'BACK.'], [1, 2], TURN - .2, { size: 125, dur: PULL - TURN - .2, rc: GOLDA, accent: GOLDA });
  if (t > TOGETHER - .9 && t < NEVERJ - .3) sl(['TOGETHER.'], 0, TOGETHER - .9, { size: 140, dur: NEVERJ - TOGETHER + .4, rc: GOLDA, accent: GOLDA });
  if (t > NEVERJ - .2 && t < REACHW - .5) sl(['NEVER', 'THE', 'JOB.'], [0], NEVERJ - .2, { size: 140, dur: REACHW - NEVERJ - .4 });
  if (t > REACHW - .45 && t < WHAT2 - .2) sl(['WHO', 'REACHED', 'BACK.'], [1, 2], REACHW - .45, { size: 125, dur: WHAT2 - REACHW, rc: GOLDA, accent: GOLDA });
  if (t > WHAT2 - .2 && t < END + .2) { chips(t, WHAT2 - .2); sl(['COMMENT', 'YOUR', 'JOB', '👇'], 0, COMM2 - .1, { size: 110, dur: END - COMM2 + .2 }); }
  bloomCheap(.2); film(t, { vig: .6, grain: .05, leak: t > ARR ? .3 * sm((t - ARR) / 1.5) : 0, leakCol: '255,180,110', bloom: 0 });
  if (t > END) { g.save(); g.globalAlpha = cl((t - END) / .35) * .66; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); cta(t, t - END); } else captions(t);
  const f = Math.min(1, cl((TOTAL - .1 - t) / .5)); if (f < 1) { g.globalAlpha = 1 - f; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } }
function chips(t, at) { const names = R.map(r => r.n); names.forEach((nm, i) => { const k = t - at - i * .06; if (k <= 0) return; const e = backOut(cl(k / .3)), col = i % 2, row = Math.floor(i / 2); const x = col ? W - 200 : 200, y = 830 + row * 84; g.save(); g.translate(x, y); g.scale(e, e); g.font = '900 38px Mont'; const w = 330; const gd = nm === 'NURSE'; g.fillStyle = 'rgba(6,8,14,.82)'; g.strokeStyle = gd ? GOLDA : 'rgba(220,230,255,.7)'; g.lineWidth = 3; rrect(-w / 2, -32, w, 64, 32); g.fill(); g.stroke(); g.fillStyle = gd ? GOLDA : '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(nm, 0, 2); g.restore(); }); }
window.KT = { PICK, WHO, COMM1, TWELVE, G1, CHEF, DRIVER, G2, CRACK, ARTIST, SOLD, G3, ENG, DOC, G4, PROG, TEACH, G5, BUILD, FARMR, TWO, STORM, BREAK, SLIP, NURSEW, TURN, WBACK, RB1, PULL, WT0, ARR, TOGETHER, NEVERJ, JOBW, REACHW, WHAT2, COMM2, END, TW, UEND, US0, UN1 };
