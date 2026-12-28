// reel_62 kit (from reel_58) (copied from reel_52/56): slamL, hud, kf, glowDot, bloomCheap, bubble, phone, poses
CAPY = 300; GY5 = 1480;
const GY = 1480, GLD = '#ffcf5a', WARM = '255,190,110', COLD = '120,150,230';
const LW = TL.lw, wd = (li, k) => LW[li][Math.min(k, LW[li].length - 1)], lend = li => LW[li][LW[li].length - 1];
const SMB = document.createElement('canvas'); SMB.width = 135; SMB.height = 240; const sb = SMB.getContext('2d'); sb.imageSmoothingQuality = 'high';
function bloomCheap(a = .3) { sb.globalCompositeOperation = 'copy'; sb.drawImage(c, 0, 0, 135, 240); g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'screen'; g.globalAlpha = a; g.drawImage(SMB, 0, 0, W, H); g.restore(); }
function invertFrame(t, at, dur = .07) { const k = t - at; if (k < 0 || k > dur) return; g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'difference'; g.fillStyle = '#fff'; g.fillRect(0, 0, W, H); g.restore(); }
function glowDot(x, y, r, col, a = 1) { if (a <= 0) return; g.save(); g.globalCompositeOperation = 'lighter'; const q = g.createRadialGradient(x, y, 1, x, y, r); q.addColorStop(0, `rgba(${col},${a})`); q.addColorStop(1, `rgba(${col},0)`); g.fillStyle = q; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.restore(); }
function vgrad(stops, y0 = 0, y1 = H) { const q = g.createLinearGradient(0, y0, 0, y1); stops.forEach(([o, c2]) => q.addColorStop(o, c2)); g.fillStyle = q; g.fillRect(-W * 2, -H, W * 4, H * 3); }
const EMO = /\p{Extended_Pictographic}/u;
function slamL(words, red, t, at, { x = W / 2, y = 1680, size = 130, dur = 1.2, rot = -.04, out = .2, col = '#fff', rc = '#ff3b2f', accent = '#ff3b2f', maxW = 940, line = 1 } = {}) {
  const k = t - at; if (k < 0 || k > dur + out) return; const e = backOut(k / .3), o = k > dur ? 1 - (k - dur) / out : 1;
  g.save(); g.translate(x, y); g.rotate(rot * (1 - cl(k / .3)) + rot * .4); g.font = `900 ${size}px Mont`; g.textBaseline = 'middle'; g.textAlign = 'left';
  const sp = g.measureText(' ').width * .9, ws = words.map(w => g.measureText(w).width), tot = ws.reduce((a, b) => a + b, 0) + sp * (words.length - 1); const fit = Math.min(1, maxW / tot), sc = lerp(2.2, 1, e) * (1 + Math.min(.05, Math.max(0, k - .4) * .02)) * fit;
  g.scale(sc, sc); const each = fn => { let xx = -tot / 2; words.forEach((w, i) => { fn(w, xx, i); xx += ws[i] + sp; }); };
  g.globalAlpha = o * cl(k / .07); const d = 6 * (1 - cl(k / .4)) + 1.5;
  g.globalCompositeOperation = 'lighter'; g.fillStyle = 'rgba(255,40,60,.7)'; each((w, xx) => { if (!EMO.test(w)) g.fillText(w, xx - d, 0); }); g.fillStyle = 'rgba(40,200,255,.7)'; each((w, xx) => { if (!EMO.test(w)) g.fillText(w, xx + d, 0); }); g.globalCompositeOperation = 'source-over';
  each((w, xx, i) => { const r = Array.isArray(red) ? red.includes(i) : i === red; if (r && !EMO.test(w)) { g.save(); g.shadowBlur = 0; g.lineJoin = 'round'; g.strokeStyle = 'rgba(0,0,0,.9)'; g.lineWidth = size * .1; g.strokeText(w, xx, 0); g.restore(); } g.fillStyle = r ? rc : col; g.shadowColor = r ? rc : 'rgba(0,0,0,.85)'; g.shadowBlur = r ? 36 : 30; g.fillText(w, xx, 0); });
  if (line) { g.shadowBlur = 0; g.fillStyle = accent; g.fillRect(-tot / 2, size * .52, tot * eout(cl((k - .12) / .3)), size * .07); } g.restore(); }
function hud(txt, x, y, col, size = 70, a = 1, pop = 1) { if (a <= 0) return; g.save(); g.globalAlpha = a; g.translate(x, y); g.scale(pop, pop); g.font = `900 ${size}px Mont`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = 'rgba(0,0,0,.6)'; g.fillText(txt, 3, 4); g.fillStyle = col; g.shadowColor = col; g.shadowBlur = 26; g.fillText(txt, 0, 0); g.restore(); }
// keyframed value with smoothstep
function kf(keys, t) { if (t <= keys[0][0]) return keys[0][1]; for (let i = 0; i < keys.length - 1; i++) { const [a, va] = keys[i], [b, vb] = keys[i + 1]; if (t <= b) return lerp(va, vb, sm((t - a) / (b - a))); } return keys[keys.length - 1][1]; }

// ---------- panels ----------
// draws two panels split at div; fnL/fnR draw in panel-local coords (x=0 = panel centre). cam: {z, fx, fy, sy}
let PANEL = 0, PX = 0, PW = 540;
function panelCam(t, cm) { const z = cm.z || 1, fx = cm.fx || 0, fy = cm.fy ?? 1100, sy = cm.sy ?? fy; const dx = Math.sin(t * .7 + PANEL) * 4, dy = Math.sin(t * .9 + 2 + PANEL) * 3; g.translate(dx, sy + dy); g.scale(z, z); g.translate(-fx, -fy); }
function panels(t, div, fnL, fnR, { camL = {}, camR = {}, dimL = 0, dimR = 0, line = 1 } = {}) {
  const sides = [[0, div, fnL, camL, dimL], [div, W, fnR, camR, dimR]];
  sides.forEach(([x0, x1, fn, cm, dm], s) => { if (x1 - x0 < 2) return; PANEL = s; PX = (x0 + x1) / 2; PW = x1 - x0; g.save(); g.beginPath(); g.rect(x0, 0, x1 - x0, H); g.clip(); g.translate(PX, 0); g.save(); panelCam(t, cm); fn(t); g.restore();
    if (dm > 0) { g.fillStyle = `rgba(0,0,0,${dm})`; g.fillRect(-W, 0, W * 2, H); } g.restore(); });
  if (line && div > 2 && div < W - 2) { g.save(); const q = g.createLinearGradient(0, 0, 0, H); q.addColorStop(0, 'rgba(255,255,255,0)'); q.addColorStop(.3, 'rgba(255,255,255,.85)'); q.addColorStop(.75, 'rgba(255,255,255,.85)'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.shadowColor = '#fff'; g.shadowBlur = 18; g.fillRect(div - 2, 0, 4, H); g.restore(); }
}

// ---------- room ----------
// tone: 0 cold .. 1 warm; red: angry red tint 0..1; night window
function room(t, { tone = .5, red = 0, lamp = 1, door = 1, win = 1, couch = 0, table = 0, bed = 0, dark = 0 } = {}) {
  const wc = tone > .5 ? [[0, '#1a1210'], [.6, '#2c1c14'], [1, '#3a2418']] : [[0, '#0b0e18'], [.6, '#141a2a'], [1, '#1a2032']];
  vgrad(wc, 300, GY); g.fillStyle = tone > .5 ? '#140c08' : '#070910'; g.fillRect(-900, GY, 1800, 700);
  // floor boards
  g.save(); g.strokeStyle = tone > .5 ? 'rgba(255,190,120,.12)' : 'rgba(150,170,255,.1)'; g.lineWidth = 2; for (let i = -12; i <= 12; i++) { g.beginPath(); g.moveTo(i * 70, GY); g.lineTo(i * 150, GY + 500); g.stroke(); } g.restore();
  line5(-900, GY, 900, GY, tone > .5 ? 'rgba(255,200,140,.55)' : 'rgba(170,190,255,.5)', 3, 10);
  // window with moon
  if (win) { const wx = -150, wy = 820; g.save(); g.fillStyle = '#060918'; g.fillRect(wx - 90, wy - 120, 180, 240); stars5(t, .6, 25); g.restore(); g.save(); g.beginPath(); g.rect(wx - 90, wy - 120, 180, 240); g.clip(); vgrad([[0, '#05081a'], [1, '#182046']], wy - 120, wy + 120); for (let i = 0; i < 14; i++) { g.fillStyle = 'rgba(255,255,255,.7)'; g.fillRect(wx - 85 + rnd(i) * 170, wy - 115 + rnd(i + 4) * 200, 2, 2); } g.fillStyle = '#e8ecff'; g.shadowColor = '#cfd8ff'; g.shadowBlur = 30; g.beginPath(); g.arc(wx + 40, wy - 60, 22, 0, 7); g.fill(); g.restore();
    g.save(); g.strokeStyle = tone > .5 ? '#6a4a34' : '#3a4460'; g.lineWidth = 8; g.strokeRect(wx - 90, wy - 120, 180, 240); g.lineWidth = 4; g.beginPath(); g.moveTo(wx, wy - 120); g.lineTo(wx, wy + 120); g.moveTo(wx - 90, wy); g.lineTo(wx + 90, wy); g.stroke(); g.restore(); }
  // door
  if (door) { const dx = 210; g.save(); g.fillStyle = tone > .5 ? '#22150e' : '#0e121e'; g.fillRect(dx - 85, GY - 420, 170, 420); g.strokeStyle = tone > .5 ? '#7a5638' : '#3a4462'; g.lineWidth = 7; g.strokeRect(dx - 85, GY - 420, 170, 420); g.fillStyle = GLD; g.beginPath(); g.arc(dx - 55, GY - 210, 7, 0, 7); g.fill(); g.restore(); }
  // picture frame
  g.save(); g.strokeStyle = tone > .5 ? 'rgba(255,200,140,.4)' : 'rgba(160,180,255,.35)'; g.lineWidth = 4; g.strokeRect(-40, 760, 110, 80); g.restore();
  if (table) tableD(table);
  if (couch) couchD(couch, tone);
  if (bed) bedD(bed, tone);
  // lamp
  if (lamp) { const lx = 0, ly = 640; line5(lx, 300, lx, ly - 20, '#333', 3); g.save(); g.fillStyle = tone > .5 ? '#5a3a20' : '#2a3048'; g.beginPath(); g.moveTo(lx - 50, ly + 20); g.lineTo(lx - 20, ly - 25); g.lineTo(lx + 20, ly - 25); g.lineTo(lx + 50, ly + 20); g.fill(); g.restore();
    const col = red > 0 ? `${lerp(tone > .5 ? 255 : 150, 255, red) | 0},${lerp(tone > .5 ? 190 : 170, 60, red) | 0},${lerp(tone > .5 ? 110 : 230, 50, red) | 0}` : (tone > .5 ? WARM : COLD);
    const fl = 1 + (red > .3 ? (rnd(Math.floor(t * 20)) - .5) * .25 * red : 0);
    beam(lx, ly + 18, 90, 560, GY - ly - 18, col, (.22 + .1 * tone) * lamp * fl); glowDot(lx, ly + 22, 90, col, .7 * lamp); glowDot(0, GY, 380, col, .16 * lamp * fl); }
  if (red > 0) { g.save(); g.globalCompositeOperation = 'soft-light'; g.fillStyle = `rgba(255,40,30,${.45 * red})`; g.fillRect(-900, 0, 1800, H); g.restore(); }
  if (dark > 0) { g.fillStyle = `rgba(0,0,0,${dark})`; g.fillRect(-900, 0, 1800, H); }
}
function tableD(x) { g.save(); g.fillStyle = '#1a1410'; g.strokeStyle = 'rgba(255,210,160,.5)'; g.lineWidth = 4; g.fillRect(x - 110, GY - 150, 220, 16); g.strokeRect(x - 110, GY - 150, 220, 16); g.fillRect(x - 100, GY - 134, 12, 134); g.fillRect(x + 88, GY - 134, 12, 134); g.restore(); }
function couchD(x, tone) { g.save(); g.fillStyle = tone > .5 ? '#4a2a1c' : '#1e2436'; g.strokeStyle = tone > .5 ? 'rgba(255,190,130,.6)' : 'rgba(160,180,255,.5)'; g.lineWidth = 4; rrect(x - 200, GY - 200, 400, 110, 26); g.fill(); g.stroke(); rrect(x - 210, GY - 100, 420, 70, 18); g.fill(); g.stroke(); g.fillRect(x - 190, GY - 30, 14, 30); g.fillRect(x + 176, GY - 30, 14, 30); g.restore(); }
function bedD(x, tone) { g.save(); g.fillStyle = tone > .5 ? '#3a2418' : '#161c2c'; g.strokeStyle = tone > .5 ? 'rgba(255,190,130,.6)' : 'rgba(160,180,255,.5)'; g.lineWidth = 4; rrect(x - 220, GY - 120, 440, 70, 14); g.fill(); g.stroke(); g.fillRect(x - 220, GY - 220, 18, 220); g.fillStyle = '#d8dcea'; rrect(x - 196, GY - 146, 90, 30, 12); g.fill(); g.restore(); }

// ---------- street in the rain ----------
function street(t, { tone = .5, gold = 0, dark = 0, pan = 0 } = {}) {
  vgrad(tone > .5 ? [[0, '#0b0c18'], [.6, '#1c1830'], [1, '#2c2236']] : [[0, '#05070e'], [.6, '#0c1220'], [1, '#121a2a']], 0, GY);
  g.save(); g.translate(-540, 0); city5(pan, { a: .9, lit: .6, tone: tone > .5 ? '#14101c' : '#0a0e18', seed: tone > .5 ? 7 : 3 }); g.restore();
  g.fillStyle = '#05060a'; g.fillRect(-900, GY, 1800, 700);
  // wet reflections
  g.save(); g.globalAlpha = .35; for (let i = 0; i < 9; i++) { const x = -400 + i * 100 + (pan * .5 % 100); g.fillStyle = i % 3 ? 'rgba(255,200,120,.25)' : 'rgba(140,170,255,.25)'; g.fillRect(x, GY + 10, 8, 200 + rnd(i) * 200); } g.restore();
  line5(-900, GY, 900, GY, 'rgba(180,190,230,.35)', 2, 8);
  // street lamp
  g.save(); g.translate(170, 0); lamp5(0, 1, 1, 640); g.restore(); glowDot(170, GY - 640, 160, gold > 0 ? '255,200,120' : '200,210,255', .35);
  if (gold > 0) { glowDot(0, 1150, 700, '255,190,100', .35 * gold); }
  if (dark > 0) { g.fillStyle = `rgba(0,0,0,${dark})`; g.fillRect(-900, 0, 1800, H); }
}
function rainL(t, a = 1, gold = 0, n = 70) { g.save(); g.globalAlpha = a; g.lineWidth = 2; for (let i = 0; i < n; i++) { const x = (rnd(i) * 1100 - 550 - t * 60 % 1100), y = ((rnd(i + 5) * 2000 + t * 1500 * (.8 + rnd(i + 9) * .4)) % 2000) - 100; const gd = gold > rnd(i + 3); g.strokeStyle = gd ? 'rgba(255,210,130,.75)' : 'rgba(190,205,255,.4)'; g.beginPath(); g.moveTo(((x % 1100) + 1650) % 1100 - 550, y); g.lineTo(((x % 1100) + 1650) % 1100 - 556, y + 40); g.stroke(); } g.restore(); }

// ---------- props ----------
function paper(x, y, sz, rot, { a = 1, mark = 1, crumple = 0, stamp = 0, letter = 0 } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); g.rotate(rot); const w = 120 * sz, h = 160 * sz;
  if (crumple > 0) { g.scale(1 - crumple * .55, 1 - crumple * .6); g.rotate(crumple * 1.3); }
  g.fillStyle = '#f4f1e8'; g.shadowColor = 'rgba(255,255,255,.6)'; g.shadowBlur = 14 * sz;
  if (crumple > .05) { g.beginPath(); for (let i = 0; i < 14; i++) { const an = i / 14 * 6.283, r = (Math.abs(Math.cos(an)) * w / 2 + Math.abs(Math.sin(an)) * h / 2) * .85 * (1 - crumple * .2 * rnd(i)); g.lineTo(Math.cos(an) * r, Math.sin(an) * r); } g.closePath(); g.fill(); }
  else { g.fillRect(-w / 2, -h / 2, w, h); }
  g.shadowBlur = 0; g.strokeStyle = 'rgba(40,50,80,.45)'; g.lineWidth = 2 * sz; for (let i = 0; i < (letter ? 7 : 5); i++) { g.beginPath(); g.moveTo(-w * .38, -h * .32 + i * h * .1 + (letter ? 0 : h * .28)); g.lineTo(w * (.38 - (i % 3) * .08), -h * .32 + i * h * .1 + (letter ? 0 : h * .28)); g.stroke(); }
  if (mark && crumple < .3) { g.save(); g.translate(0, -h * .2); g.rotate(-.12); g.fillStyle = '#e0231a'; g.font = `900 ${34 * sz}px Mont`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('62/100', 0, 0); g.strokeStyle = '#e0231a'; g.lineWidth = 3.5 * sz; g.beginPath(); g.ellipse(0, 0, 66 * sz, 30 * sz, 0, -.3, 5.9); g.stroke(); g.restore(); }
  if (stamp > 0) { const k = backOut(stamp / .25); g.save(); g.translate(0, h * .05); g.rotate(-.25); g.scale(lerp(2.2, 1, k), lerp(2.2, 1, k)); g.globalAlpha *= cl(stamp / .08); g.strokeStyle = '#e0231a'; g.lineWidth = 4 * sz; g.strokeRect(-56 * sz, -18 * sz, 112 * sz, 36 * sz); g.fillStyle = '#e0231a'; g.font = `900 ${24 * sz}px Mont`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('REJECTED', 0, 1); g.restore(); }
  g.restore(); }
function phone(x, y, sz, rot, { a = 1, screen = 0, ring = 0, call = 0, t = 0 } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); g.rotate(rot); const w = 44 * sz, h = 86 * sz;
  g.fillStyle = '#0c0d12'; g.strokeStyle = '#cfd4e6'; g.lineWidth = 2.5 * sz; rrect(-w / 2, -h / 2, w, h, 7 * sz); g.fill(); g.stroke();
  if (screen > 0) { g.save(); g.globalAlpha *= screen; const q = g.createLinearGradient(0, -h / 2, 0, h / 2); q.addColorStop(0, '#1a2a4a'); q.addColorStop(1, '#0d1426'); g.fillStyle = q; rrect(-w / 2 + 3 * sz, -h / 2 + 4 * sz, w - 6 * sz, h - 8 * sz, 5 * sz); g.fill(); glowDot(0, 0, 60 * sz, '150,190,255', .35);
    g.fillStyle = '#fff'; g.font = `900 ${13 * sz}px Mont`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('SAM', 0, -h * .18); g.strokeStyle = '#fff'; g.lineWidth = 1.6 * sz; g.beginPath(); g.arc(0, -h * .36, 7 * sz, 0, 7); g.stroke();
    const pul = call > 0 ? 1 + .15 * Math.sin(t * 12) : 1; g.fillStyle = call > 0 ? '#3ce07a' : '#2fbf66'; g.shadowColor = '#3ce07a'; g.shadowBlur = 10 * sz; g.beginPath(); g.arc(0, h * .28, 8 * sz * pul, 0, 7); g.fill(); g.restore(); }
  g.restore(); }
// speech bubble (kind 'angry' red spiky / 'warm' gold round), anchored with a tail to (tx,ty)
function bubble(txt, x, y, k, tx, ty, { kind = 'warm', size = 44, maxW = 420, out = 1 } = {}) { if (k <= 0) return; const e = backOut(cl(k / .28)); g.save(); g.globalAlpha *= cl(k / .1) * out; g.font = `900 ${size}px Mont`; const lines = wrapWords(txt.split(' '), `900 ${size}px Mont`, maxW).map(l => l.join(' ')); const tw = Math.max(...lines.map(l => g.measureText(l).width)), lh = size * 1.15, bw = tw + size * 1.2, bh = lines.length * lh + size * .9;
  g.translate(x, y); const jit = kind === 'angry' ? (rnd(Math.floor(k * 30)) - .5) * 6 : 0; g.translate(jit, jit * .5); g.scale(e, e);
  const fill = kind === 'angry' ? '#e8261c' : '#fff4dc', strokeC = kind === 'angry' ? '#ff8a70' : GLD; g.fillStyle = fill; g.shadowColor = kind === 'angry' ? '#ff2a1a' : '#ffbe5a'; g.shadowBlur = 30;
  g.beginPath(); g.moveTo((tx - x) / e * .55, (ty - y) / e * .55); g.lineTo(-bw * .12, bh * .3); g.lineTo(bw * .12, bh * .3); g.closePath(); g.fill();
  if (kind === 'angry') { g.beginPath(); const n = 18; for (let i = 0; i <= n * 2; i++) { const an = i / (n * 2) * 6.283, r = i % 2 ? 1 : 1.17; g.lineTo(Math.cos(an) * bw * .58 * r, Math.sin(an) * bh * .62 * r); } g.closePath(); g.fill(); }
  else { rrect(-bw / 2, -bh / 2, bw, bh, bh * .45); g.fill(); }
  g.shadowBlur = 0; g.lineWidth = 3; g.strokeStyle = strokeC; if (kind !== 'angry') { rrect(-bw / 2, -bh / 2, bw, bh, bh * .45); g.stroke(); }
  g.fillStyle = kind === 'angry' ? '#fff' : '#3a2410'; g.textAlign = 'center'; g.textBaseline = 'middle'; lines.forEach((l, i) => g.fillText(l, 0, (i - (lines.length - 1) / 2) * lh + 2)); g.restore(); }

// ---------- people ----------
const S_DAD = 2.05, S_KID = 1.35, S_MAN = 2.0;
// world position of a pose joint
function jp(x, y, s, p, j, face = 0) { const fl = face < -.3 ? -1 : 1; return [x + p[j][0] * s * fl, y + p[j][1] * s]; }
function dad(x, s, p, o = {}) { fig3(x, GY - (o.lift || 0), s, p, { hair: 'spike', ...o }); const [hx, hy] = jp(x, GY - (o.lift || 0), s, p, 'h', o.face); const fl = (o.face ?? 0) < -.3 ? -1 : 1; // mustache
  g.save(); g.translate(hx + (o.face ?? 0) * 5 * s * fl * fl, hy); g.scale(s, s); g.strokeStyle = '#0b0b10'; g.lineWidth = 2.6; g.lineCap = 'round'; g.beginPath(); g.moveTo(-6, 4.5); g.quadraticCurveTo(0, 2, 6, 4.5); g.stroke(); g.restore(); }
function kid(x, s, p, o = {}) { fig3(x, GY - (o.lift || 0), s, p, { hair: 'tuft', ...o }); }
const PS = {
  holdUp: { h: [0, -172], n: [0, -150], hip: [0, -82], le: [-28, -128], re: [28, -128], lh: [-16, -146], rh: [16, -146], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  show: { h: [0, -172], n: [0, -150], hip: [0, -82], le: [-20, -116], re: [28, -136], lh: [-22, -82], rh: [40, -168], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  holdOne: { h: [2, -172], n: [0, -150], hip: [0, -82], le: [-20, -116], re: [26, -126], lh: [-22, -82], rh: [46, -132], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  readD: { h: [10, -168], n: [4, -148], hip: [0, -82], le: [18, -120], re: [26, -118], lh: [44, -132], rh: [50, -128], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  shout: { h: [30, -160], n: [18, -142], hip: [0, -82], le: [44, -150], re: [-12, -118], lh: [82, -176], rh: [-22, -90], lk: [14, -42], rk: [-12, -40], lf: [30, 0], rf: [-24, 0] },
  shrink: { h: [-6, -146], n: [-6, -126], hip: [-2, -74], le: [-4, -104], re: [8, -102], lh: [8, -116], rh: [18, -112], lk: [-9, -38], rk: [9, -38], lf: [-15, 0], rf: [15, 0] },
  putDown: { h: [24, -146], n: [16, -128], hip: [0, -78], le: [34, -100], re: [40, -98], lh: [58, -80], rh: [64, -78], lk: [-10, -40], rk: [12, -40], lf: [-17, 0], rf: [17, 0] },
  sitD: { h: [4, -128], n: [0, -106], hip: [-6, -50], le: [-30, -80], re: [16, -74], lh: [-52, -96], rh: [32, -54], lk: [28, -52], rk: [34, -50], lf: [30, 0], rf: [40, 0] },
  sitK: { h: [-2, -128], n: [-2, -106], hip: [-6, -50], le: [14, -78], re: [18, -76], lh: [34, -66], rh: [38, -64], lk: [28, -52], rk: [34, -50], lf: [30, 0], rf: [40, 0] },
  sitBed: { h: [2, -126], n: [0, -104], hip: [-6, -52], le: [8, -76], re: [12, -74], lh: [24, -58], rh: [28, -56], lk: [26, -50], rk: [30, -48], lf: [26, 0], rf: [34, 0] },
  hide: { h: [34, -112], n: [20, -96], hip: [-4, -50], le: [44, -76], re: [46, -70], lh: [74, -48], rh: [76, -42], lk: [20, -30], rk: [10, -26], lf: [-6, 0], rf: [12, 0] },
  look: { h: [24, -112], n: [20, -96], hip: [-4, -50], le: [44, -76], re: [46, -70], lh: [74, -48], rh: [76, -42], lk: [20, -30], rk: [10, -26], lf: [-6, 0], rf: [12, 0] },
  kneel: { h: [14, -126], n: [8, -104], hip: [-6, -60], le: [28, -96], re: [30, -112], lh: [46, -104], rh: [52, -138], lk: [22, -38], rk: [-28, -8], lf: [24, 0], rf: [-54, 0] },
  high5: { h: [6, -174], n: [2, -150], hip: [0, -82], le: [-20, -116], re: [22, -166], lh: [-24, -82], rh: [38, -198], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  phoneLook: { h: [8, -164], n: [2, -148], hip: [0, -82], le: [-20, -116], re: [24, -112], lh: [-24, -80], rh: [30, -126], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  letterRead: { h: [6, -166], n: [2, -148], hip: [0, -82], le: [-14, -118], re: [22, -116], lh: [4, -138], rh: [30, -136], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  pocket: { h: [4, -160], n: [2, -146], hip: [0, -82], le: [-20, -116], re: [18, -112], lh: [-24, -80], rh: [14, -84], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  ear: { h: [4, -170], n: [2, -150], hip: [0, -82], le: [-20, -116], re: [24, -134], lh: [-24, -80], rh: [12, -172], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
};
function breatheP(p, t, a = 1) { return breathe(p, t, a); }
