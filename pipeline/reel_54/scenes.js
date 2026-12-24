// reel_54 — "I'M FINE." Same two words at 2:14 AM to two friends. LEFT sends a thumbs-up and sleeps; RIGHT reads it, stops, puts his shoes on and arrives with tea.
// ---------- key times ----------
const IMF = wd(0, 0), TWOW = wd(0, 2), FRIW = wd(0, 5), WHICH1 = wd(1, 0), COMM1 = wd(1, 4), LEFT1 = wd(1, 5);
const TIME = wd(2, 0), SLEEP = wd(2, 5), TYPES = wd(2, 9), IMF2 = wd(2, 10);
const READS3 = wd(3, 5), THUMB = wd(3, 10), READS4 = wd(4, 5), STOPS = wd(4, 8);
const NEVER = wd(5, 1), NOTW = wd(5, 5), TWOAM = wd(5, 7), SHOES = wd(6, 4), KNOCK = wd(7, 4);
const TEA = wd(8, 0), TALK = wd(8, 4), SITW = wd(8, 10), SUN = wd(8, 13);
const REMEM = wd(9, 5), THUMB9 = wd(9, 7), CHAIR = wd(10, 5), WARMW = wd(10, 9), WORDS = wd(11, 4), YOU = wd(12, 3);
const WHICH2 = wd(13, 1), LEFT2 = wd(13, 5), END = lend(13) + .35;
const CUT = [ST[2] - .2, TYPES - .15, ST[3] - .12, ST[4] - .12, ST[5] - .15, ST[6] - .12, SHOES + .45, ST[7] - .15, ST[8] - .15, ST[9] - .15, ST[10] - .12, ST[11] - .15, ST[13] - .15];
const isL = () => PANEL === 0;
const S_M = 1.95;
const BLUE = '#5aa8ff';
function man(x, s, p, o = {}) { fig3(x, GY - (o.lift || 0), s, p, o); }
const SAM = { hair: 'tuft' }, LF = { hair: 'bun' }, RF = { hair: 'spike', accent: '#ff3b2f' };
Object.assign(PS, {
  sitPhone: { h: [4, -124], n: [0, -104], hip: [-6, -52], le: [10, -80], re: [16, -78], lh: [28, -106], rh: [32, -104], lk: [26, -50], rk: [30, -48], lf: [26, 0], rf: [34, 0] },
  sitThumb: { h: [4, -124], n: [0, -104], hip: [-6, -52], le: [10, -80], re: [26, -118], lh: [28, -106], rh: [40, -150], lk: [26, -50], rk: [30, -48], lf: [26, 0], rf: [34, 0] },
  sitHunch: { h: [16, -110], n: [8, -96], hip: [-6, -52], le: [18, -76], re: [22, -74], lh: [32, -92], rh: [36, -90], lk: [26, -50], rk: [30, -48], lf: [26, 0], rf: [34, 0] },
  sitUp: { h: [2, -130], n: [0, -108], hip: [-6, -52], le: [6, -82], re: [14, -80], lh: [24, -100], rh: [28, -98], lk: [26, -50], rk: [30, -48], lf: [26, 0], rf: [34, 0] },
  tie: { h: [30, -104], n: [20, -90], hip: [-6, -56], le: [40, -64], re: [44, -60], lh: [56, -20], rh: [60, -16], lk: [34, -40], rk: [-26, -10], lf: [40, 0], rf: [-50, 0] },
  carry: { h: [2, -172], n: [0, -150], hip: [0, -82], le: [-22, -118], re: [22, -118], lh: [-32, -128], rh: [32, -128], lk: [-11, -41], rk: [11, -41], lf: [-17, 0], rf: [17, 0] },
  sitCup: { h: [4, -128], n: [0, -106], hip: [-6, -50], le: [12, -80], re: [16, -78], lh: [30, -92], rh: [34, -90], lk: [28, -52], rk: [34, -50], lf: [30, 0], rf: [40, 0] },
  sitSleep: { h: [-14, -120], n: [-6, -102], hip: [-6, -50], le: [8, -78], re: [14, -76], lh: [28, -62], rh: [32, -60], lk: [28, -52], rk: [34, -50], lf: [30, 0], rf: [40, 0] },
});
// ---------- props ----------
function chatCard(x, y, sc, k, { from = 'SAM', time = '2:14 AM', reply = 0, seen = 0, out = 1 } = {}) { if (k <= 0) return; const e = backOut(cl(k / .3)); g.save(); g.globalAlpha *= cl(k / .1) * out; g.translate(x, y); g.scale(e * sc, e * sc);
  g.fillStyle = 'rgba(10,12,20,.82)'; g.strokeStyle = 'rgba(160,180,255,.5)'; g.lineWidth = 3; rrect(-200, -110, 400, reply ? 260 : 200, 30); g.fill(); g.stroke();
  g.font = '900 30px Mont'; g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillStyle = '#c8d0ea'; g.fillText(from, -170, -72); g.textAlign = 'right'; g.fillStyle = '#ff5a4a'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 12; g.fillText(time, 170, -72); g.shadowBlur = 0;
  g.fillStyle = '#2a3048'; rrect(-170, -40, 250, 80, 34); g.fill(); g.fillStyle = '#fff'; g.font = '900 40px Mont'; g.textAlign = 'center'; g.fillText("I'm fine.", -45, 2);
  if (reply) { const r = backOut(cl(reply / .3)); g.save(); g.translate(120, 102); g.scale(r, r); g.fillStyle = BLUE; rrect(-50, -38, 100, 76, 32); g.fill(); g.font = '52px sans-serif'; g.fillText('👍', 0, 4); g.restore(); }
  g.restore(); }
function phoneBig(x, y, sc, { a = 1, t = 0, msgs = [], typing = '', sent = 0, header = 'TWO FRIENDS', scroll = 0 } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(sc, sc);
  g.fillStyle = '#07080d'; g.strokeStyle = '#d6dbee'; g.lineWidth = 6; g.shadowColor = 'rgba(150,180,255,.6)'; g.shadowBlur = 40; rrect(-260, -470, 520, 940, 60); g.fill(); g.stroke(); g.shadowBlur = 0;
  g.save(); rrect(-240, -450, 480, 900, 46); g.clip(); const q = g.createLinearGradient(0, -450, 0, 450); q.addColorStop(0, '#0f1526'); q.addColorStop(1, '#070a14'); g.fillStyle = q; g.fillRect(-240, -450, 480, 900);
  g.fillStyle = '#151c30'; g.fillRect(-240, -450, 480, 110); g.fillStyle = '#e8ecff'; g.font = '900 32px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(header, 0, -385);
  // messages from the bottom up
  let yy = 300 + scroll; for (let i = msgs.length - 1; i >= 0; i--) { const m = msgs[i]; if (m.a <= 0) { continue; } g.save(); g.globalAlpha *= cl(m.a); g.font = `900 ${m.size || 38}px Mont`; const w = g.measureText(m.txt).width + 60, bx = m.me ? 200 - w : -200;
      g.fillStyle = m.me ? (m.col || BLUE) : '#2a3048'; if (m.glow) { g.shadowColor = m.glow; g.shadowBlur = 26; } rrect(bx, yy - 40, w, 80, 34); g.fill(); g.shadowBlur = 0; g.fillStyle = '#fff'; g.textAlign = 'left'; g.fillText(m.txt, bx + 30, yy + 2);
      if (m.tick) { g.font = '900 22px Mont'; g.fillStyle = '#9ec8ff'; g.textAlign = 'right'; g.fillText('✓✓ ' + m.tick, 200, yy + 58); }
      g.restore(); yy -= m.tick ? 135 : 110; }
  // typing field
  g.fillStyle = '#151c30'; g.fillRect(-240, 360, 480, 90); g.fillStyle = '#232b44'; rrect(-210, 375, 330, 60, 30); g.fill(); g.fillStyle = '#fff'; g.font = '900 34px Mont'; g.textAlign = 'left'; g.fillText(typing + ((t * 2 % 1 < .5 && !sent) ? '|' : ''), -185, 407);
  g.fillStyle = sent ? '#ff3b2f' : BLUE; g.beginPath(); g.arc(170, 405, 30, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(158, 392); g.lineTo(186, 405); g.lineTo(158, 418); g.fill();
  g.restore(); g.restore(); }
function clockD(x, y, t, s = 1, a = 1) { g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(s, s); g.fillStyle = '#0c0d12'; g.strokeStyle = '#3a3f52'; g.lineWidth = 3; rrect(-60, -30, 120, 60, 10); g.fill(); g.stroke(); g.fillStyle = '#ff3b2f'; g.shadowColor = '#ff3b2f'; g.shadowBlur = 18; g.font = '900 34px Mont'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(t % 1 < .5 ? '2:14' : '2 14', 0, 2); g.restore(); glowDot(x, y, 80 * s, '255,60,50', .25 * a); }
function nightstand(x) { g.save(); g.fillStyle = '#11141e'; g.strokeStyle = 'rgba(160,180,255,.35)'; g.lineWidth = 3; g.fillRect(x - 55, GY - 140, 110, 140); g.strokeRect(x - 55, GY - 140, 110, 140); g.restore(); }
function cup(x, y, s, t, { steam = 1, a = 1, col = '#f4efe4' } = {}) { if (a <= 0) return; g.save(); g.globalAlpha *= a; g.translate(x, y); g.scale(s, s); g.fillStyle = col; g.shadowColor = 'rgba(255,220,170,.8)'; g.shadowBlur = 14; g.beginPath(); g.moveTo(-14, -18); g.lineTo(14, -18); g.lineTo(11, 14); g.lineTo(-11, 14); g.closePath(); g.fill(); g.strokeStyle = col; g.lineWidth = 3.5; g.beginPath(); g.arc(16, -2, 7, -1.4, 1.4); g.stroke(); g.shadowBlur = 0;
  if (steam > 0) { g.strokeStyle = `rgba(255,240,220,${.55 * steam})`; g.lineWidth = 2.5; for (let i = 0; i < 3; i++) { g.beginPath(); for (let k = 0; k < 14; k++) { const yy = -24 - k * 4, xx = (i - 1) * 7 + Math.sin(t * 3 + k * .5 + i * 2) * 4; k ? g.lineTo(xx, yy) : g.moveTo(xx, yy); } g.stroke(); } } g.restore(); }
function doorL(x, open, glow, tone = 0) { g.save(); g.fillStyle = '#0a0c14'; g.fillRect(x - 85, GY - 420, 170, 420); if (glow > 0) { const q = g.createLinearGradient(0, GY - 420, 0, GY); q.addColorStop(0, `rgba(255,200,130,${.5 * glow})`); q.addColorStop(1, `rgba(255,170,100,${.8 * glow})`); g.fillStyle = q; g.fillRect(x - 85, GY - 420, 170 * open, 420); }
  g.fillStyle = tone ? '#22150e' : '#121828'; g.strokeStyle = tone ? '#7a5638' : '#3a4462'; g.lineWidth = 7; const w = 170 * (1 - open * .85); g.fillRect(x + 85 - w, GY - 420, w, 420); g.strokeRect(x - 85, GY - 420, 170, 420); g.fillStyle = GLD; g.beginPath(); g.arc(x + 85 - w + 22, GY - 210, 7, 0, 7); g.fill(); g.restore(); }
function windowSky(x, y, w, h, k, t) { // k 0 night -> 1 sunrise
  g.save(); g.beginPath(); g.rect(x - w / 2, y - h / 2, w, h); g.clip(); const top = k < .5 ? '#05081a' : '#2a2a5a', bot = k < .5 ? '#182046' : '#ff9a5a';
  const q = g.createLinearGradient(0, y - h / 2, 0, y + h / 2); q.addColorStop(0, `rgb(${lerp(5, 70, k) | 0},${lerp(8, 70, k) | 0},${lerp(26, 130, k) | 0})`); q.addColorStop(1, `rgb(${lerp(24, 255, k) | 0},${lerp(32, 160, k) | 0},${lerp(70, 90, k) | 0})`); g.fillStyle = q; g.fillRect(x - w / 2, y - h / 2, w, h);
  for (let i = 0; i < 20; i++) { g.fillStyle = `rgba(255,255,255,${.7 * (1 - k)})`; g.fillRect(x - w / 2 + rnd(i) * w, y - h / 2 + rnd(i + 4) * h * .7, 2, 2); }
  if (k > .3) { const sy = lerp(y + h / 2 + 40, y + 20, sm((k - .3) / .7)); g.fillStyle = '#ffd27a'; g.shadowColor = '#ffb050'; g.shadowBlur = 60; g.beginPath(); g.arc(x + w * .15, sy, 36, 0, 7); g.fill(); g.shadowBlur = 0; }
  // city silhouette
  g.fillStyle = '#05060a'; for (let i = 0; i < 9; i++) { const bw = w / 9, bh = 30 + rnd(i + 30) * 70; g.fillRect(x - w / 2 + i * bw, y + h / 2 - bh, bw - 4, bh); }
  g.restore(); g.save(); g.strokeStyle = '#3a4460'; g.lineWidth = 9; g.strokeRect(x - w / 2, y - h / 2, w, h); g.lineWidth = 5; g.beginPath(); g.moveTo(x, y - h / 2); g.lineTo(x, y + h / 2); g.stroke(); g.restore();
  if (k > .3) glowDot(x, y + h, 700, '255,170,90', .3 * sm((k - .3) / .7)); }
function lying(x, s, o = {}) { // asleep on the bed, head left
  g.save(); g.translate(x + 160, GY - 128); g.rotate(-Math.PI / 2); fig3(0, 0, s, { ...PS.sitBed, h: [0, -172], n: [0, -150], hip: [0, -82], le: [-14, -118], re: [14, -116], lh: [-10, -90], rh: [12, -92], lk: [-6, -41], rk: [6, -41], lf: [-6, 0], rf: [6, 0] }, { ...LF, mood: 'calm', blink: 1, shadow: false, ...o }); g.restore();
  g.save(); g.fillStyle = '#1a2032'; g.strokeStyle = 'rgba(160,180,255,.4)'; g.lineWidth = 4; rrect(x - 90, GY - 150, 300, 60, 22); g.fill(); g.stroke(); g.restore(); }
function friendBed(t, L, { mood = 'neutral', pose = PS.sitPhone, glowP = 1, lamp = .25, x = 30, look = [1, -1], extra = {} } = {}) {
  room(t, { tone: 0, lamp, door: 0, dark: .2, win: 1 }); bedD(60, 0); nightstand(-260); clockD(-260, GY - 170, t, .8);
  const o = L ? LF : RF; const fc = L ? 1 : 1; man(x, S_M * .95, pose, { ...o, lift: 52, face: fc, mood, look, t, ...extra });
  const h = jp(x, GY - 52, S_M * .95, pose, 'rh', fc); phone(h[0] + 2, h[1] - 2, 1.05, .2, { screen: 1, t }); if (glowP) glowDot(h[0], h[1] - 30, 230, '150,190,255', .35 * glowP); return h; }

// ---------- 0 hook: the same two words reach two phones ----------
function sHook(t) { const z = kf([[0, 1.85], [FRIW, 1.7], [CUT[0], 1.55]], t); panels(t, 540, hookP, hookP, { camL: { z, fx: 40, fy: GY - 190, sy: 1180 }, camR: { z, fx: 40, fy: GY - 190, sy: 1180 } }); }
function hookP(t) { const L = isL(); friendBed(t, L, { mood: 'neutral', look: [1, -1.5] }); }

// ---------- 1 the sender at 2:14 ----------
function sSender(t) { const u = t - CUT[0], z = kf([[CUT[0], 1.15], [SLEEP, 1.3], [CUT[1], 1.45]], t); panels(t, W, senderP, senderP, { camL: { z, fx: -30, fy: GY - 230, sy: 1140 } }); }
function senderP(t) { room(t, { tone: 0, lamp: .4, door: 0, dark: .05 }); bedD(60, 0); nightstand(-260); clockD(-260, GY - 170, t, 1);
  const p = breathe(t < SLEEP ? PS.sitHunch : mix(PS.sitHunch, PS.sitPhone, sm((t - SLEEP) / .6)), t, .7); man(30, S_M, p, { ...SAM, lift: 52, face: 1, mood: 'tired', t, look: [1, 1] });
  const h = jp(30, GY - 52, S_M, p, 'rh', 1); phone(h[0] + 2, h[1] - 2, 1.1, .2, { screen: sm((t - SLEEP) / .4), t }); glowDot(h[0], h[1] - 30, 260, '150,190,255', .4 * sm((t - SLEEP) / .4)); }
// ---------- 2 insert: typing I'm fine. -> sent to two ----------
function sType(t) { const u = t - CUT[1]; vgrad([[0, '#04050a'], [1, '#0c1020']]); glowDot(W / 2, 1000, 700, '120,150,230', .22);
  const n = Math.floor(cl((t - IMF2 + .35) / .55) * 9), txt = "I'm fine.".slice(0, n), sent = t > IMF2 + .55;
  phoneBig(W / 2, 1110 + Math.sin(t * 1.2) * 6, 1.08 + u * .03, { t, header: 'MAX  ·  LEO', typing: sent ? '' : txt, sent, msgs: [{ txt: 'gg bro 😂', me: 1, a: 1, col: '#3a4f7a' }, { txt: "I'm fine.", me: 1, a: sent ? cl((t - IMF2 - .55) / .15) : 0, glow: '#5aa8ff', tick: 'SENT TO 2' }] }); }

// ---------- 3 LEFT reads it, sends a thumbs-up, back to sleep ----------
const DIVK = [[0, 540], [CUT[2], 540], [CUT[2] + .4, 720], [CUT[3] - .15, 720], [CUT[3] + .25, 360], [CUT[4], 360]];
function sLeftR(t) { const z = kf([[CUT[2], 1.55], [THUMB, 1.7], [CUT[3], 1.6]], t); panels(t, kf(DIVK, t), leftReact, rightReadWait, { camL: { z, fx: 40, fy: GY - 190, sy: 1180 }, camR: { z: 1.55, fx: 40, fy: GY - 190, sy: 1180 }, dimR: .55 }); }
function leftReact(t) { const tk = sm((t - THUMB + .3) / .3), sleep = sm((t - THUMB - .9) / .5);
  if (sleep < 1) { g.save(); g.globalAlpha = 1 - sleep; const h = friendBed(t, 1, { pose: mix(PS.sitPhone, PS.sitThumb, tk), mood: tk > .5 ? 'smile' : 'neutral', look: [1, -1.5] }); if (tk > 0) { g.font = '70px sans-serif'; g.textAlign = 'center'; const hh = jp(30, GY - 52, S_M * .95, PS.sitThumb, 'rh', 1); g.fillText('👍', hh[0] + 6, hh[1] - 34); } g.restore(); }
  if (sleep > 0) { g.save(); g.globalAlpha = sleep; room(t, { tone: 0, lamp: 0, door: 0, dark: .45, win: 1 }); bedD(60, 0); nightstand(-260); clockD(-260, GY - 170, t, .8); lying(-40, S_M * .95); g.restore();
    g.save(); g.fillStyle = 'rgba(200,210,255,.7)'; g.font = '900 44px Mont'; for (let i = 0; i < 3; i++) { const k = ((t - THUMB) * .6 + i / 3) % 1; g.globalAlpha = sleep * Math.sin(Math.PI * k); g.fillText('z', -120 + k * 60 + i * 10, 1180 - k * 140); } g.restore(); } }
function rightReadWait(t) { friendBed(t, 0, { mood: 'neutral', look: [1, -1.5] }); }
// ---------- 4 RIGHT reads it… and stops ----------
function sRightR(t) { const z = kf([[CUT[3], 1.6], [STOPS, 1.9], [CUT[4], 2.15]], t); panels(t, kf(DIVK, t), leftSleep, rightStop, { camL: { z: 1.6, fx: 40, fy: GY - 190, sy: 1180 }, camR: { z, fx: 60, fy: GY - 230, sy: 1160 }, dimL: .55 }); }
function leftSleep(t) { room(t, { tone: 0, lamp: 0, door: 0, dark: .45 }); bedD(60, 0); nightstand(-260); clockD(-260, GY - 170, t, .8); lying(-40, S_M * .95); }
function rightStop(t) { const st = sm((t - STOPS + .1) / .4); friendBed(t, 0, { pose: mix(PS.sitPhone, PS.sitUp, st), mood: st > .5 ? 'shock' : 'neutral', look: st > .5 ? [1, -2] : [1, -1.5], extra: { blink: 0 } }); }

// ---------- 5 he never says I'm fine: the chat history scrolls ----------
function sHistory(t) { const u = t - CUT[4]; vgrad([[0, '#05060c'], [1, '#121020']]); glowDot(W / 2, 1000, 700, '255,90,70', .12 * sm((t - NOTW) / .5));
  const sc = kf([[CUT[4], 0], [NEVER + .2, 0], [NOTW - .2, 520], [CUT[5], 520]], t);
  phoneBig(W / 2, 1110, 1.1, { t, header: 'SAM', typing: '', sent: 1, scroll: -560 + sc, msgs: [
    { txt: 'HAHAHA 😂😂', me: 0, a: 1 }, { txt: 'bro come play', me: 0, a: 1 }, { txt: 'pizza tonight? 🍕', me: 0, a: 1 }, { txt: 'LET\'S GOOO 🔥', me: 0, a: 1 }, { txt: 'you won\'t believe this', me: 0, a: 1 }, { txt: 'hahaha no way', me: 1, a: 1 }, { txt: "I'm fine.", me: 0, a: 1, glow: t > NOTW ? '#ff3b2f' : 0 }] }); }

// ---------- 6 shoes on ----------
function sShoes(t) { panels(t, W, shoesP, shoesP, { camL: { z: kf([[CUT[5], 1.5], [CUT[6], 1.7]], t), fx: 0, fy: GY - 150, sy: 1200 } }); }
function shoesP(t) { room(t, { tone: 0, lamp: .5, door: 0, dark: .1 }); doorL(260, 0, 0); const k = sm((t - CUT[5]) / .5), up = sm((t - SHOES) / .35);
  const p = up > 0 ? mix(PS.tie, idle2(t), up) : mix(PS.sitUp, PS.tie, k); man(40, S_M, p, { ...RF, face: 1, mood: 'determined', t, wind: up });
  // shoe laces flick
  if (up < .5) { const lh = jp(40, GY, S_M, PS.tie, 'lh', 1); line5(lh[0], lh[1], lh[0] + 20 + Math.sin(t * 25) * 10, lh[1] + 14, '#fff', 3, 8); } }
// ---------- 7 he runs through the night with a thermos ----------
function sRun(t) { const u = t - CUT[6]; panels(t, W, (tt) => runP(tt, u), runP, { camL: { z: 1.3, fx: 0, fy: GY - 260, sy: 1120 } }); }
function runP(t, u) { street(t, { tone: 0, pan: u * 900 }); const ph = u * 9.5; const p = gait(ph, .85); man(0, S_M, p, { ...RF, face: 1, mood: 'determined', t, wind: 1 });
  const h = jp(0, GY, S_M, p, 'rh', 1); g.save(); g.fillStyle = '#c9ccd8'; g.shadowColor = '#fff'; g.shadowBlur = 10; rrect(h[0] - 10, h[1] - 40, 20, 56, 6); g.fill(); g.restore();
  speedLines(t, .35, 540, 1100); glowDot(-60, GY - 220, 200, '255,255,255', .06); }

// ---------- 8 knock ----------
function sKnock(t) { const z = kf([[CUT[7], 1.15], [KNOCK, 1.25], [CUT[8], 1.35]], t); panels(t, W, knockP, knockP, { camL: { z, fx: -80, fy: GY - 230, sy: 1150 } }); }
function knockP(t) { const op = sm((t - KNOCK - .45) / .5), kn = t > KNOCK - .15 && t < KNOCK + .5;
  room(t, { tone: 0, lamp: .15, door: 0, dark: .25 }); doorL(-300, op, op); bedD(120, 0);
  const look = t > KNOCK - .1; man(100, S_M, breathe(look ? mix(PS.sitHunch, PS.sitUp, sm((t - KNOCK + .1) / .3)) : PS.sitHunch, t, .7), { ...SAM, lift: 52, face: look ? -1 : 1, mood: look ? 'shock' : 'tired', t, look: look ? [-1.5, 0] : [1, 1] });
  if (kn) { const k = (t - KNOCK + .15) / .65; for (let i = 0; i < 2; i++) { const kk = k * 2 - i; if (kk > 0 && kk < 1) shock(-215, GY - 240, kk, '255,220,170', 120); } }
  if (op > .2) { g.save(); g.globalAlpha = sm((op - .2) / .4); const p = PS.carry; man(-300, S_M, p, { ...RF, face: .4, mood: 'smile', t, color: '#fff' }); const a = jp(-300, GY, S_M, p, 'lh', .4), b = jp(-300, GY, S_M, p, 'rh', .4); cup(a[0] - 4, a[1] - 6, 1.6, t); cup(b[0] + 4, b[1] - 6, 1.6, t); g.restore(); glowDot(-300, GY - 200, 380, WARM, .3 * op); } }

// ---------- 9 tea until sunrise ----------
function sTea(t) { const u = t - CUT[8], k = sm((t - TALK) / (CUT[9] - TALK - .2)); const z = kf([[CUT[8], 1.55], [TALK, 1.4], [CUT[9], 1.15]], t);
  panels(t, W, (tt) => teaP(tt, k), teaP, { camL: { z, fx: 0, fy: GY - 260, sy: 1160 } }); }
function teaP(t, k) { vgrad([[0, '#0b0e18'], [1, `rgb(${lerp(26, 60, k) | 0},${lerp(32, 36, k) | 0},${lerp(50, 40, k) | 0})`]], 300, GY); g.fillStyle = '#0a0b10'; g.fillRect(-900, GY, 1800, 700); line5(-900, GY, 900, GY, 'rgba(255,200,150,.4)', 3, 10);
  windowSky(0, 860, 420, 380, k, t); couchD(0, k > .5 ? 1 : 0);
  const pA = breathe(PS.sitCup, t, .5), pB = breathe(PS.sitCup, t + 1, .5);
  man(-95, S_M, pA, { ...SAM, face: .5, mood: k > .6 ? 'smile' : 'tired', t, look: [1, -1] }); man(95, S_M, pB, { ...RF, face: -.5, mood: 'calm', t, look: [0, -1] });
  const a = jp(-95, GY, S_M, pA, 'rh', .5), b = jp(95, GY, S_M, pB, 'rh', -.5); cup(a[0], a[1] - 8, 1.5, t); cup(b[0], b[1] - 8, 1.5, t);
  glowDot(0, GY - 240, 500, '255,190,110', .18 + .2 * k); bokeh5(t, .3 * k, '255,200,140', 14, .4); }

// ---------- 10 next morning LEFT: a thumbs-up in the chat ----------
const DIVM = [[CUT[9], 1080], [CUT[9] + .35, 720], [CUT[10] - .15, 720], [CUT[10] + .25, 360], [CUT[11] - .1, 360], [CUT[11] + .2, 720], [ST[12] - .2, 720], [ST[12] + .2, 360], [CUT[12] - .1, 360], [CUT[12] + .25, 540]];
function sMornL(t) { panels(t, kf(DIVM, t), mornLeft, warmRight, { camL: { z: 1.5, fx: 40, fy: GY - 190, sy: 1180 }, camR: { z: 1.2, fx: 0, fy: GY - 260, sy: 1160 }, dimR: .5 }); }
function mornLeft(t) { room(t, { tone: 1, lamp: 0, door: 0, dark: 0, win: 1 }); glowDot(-150, 820, 400, '255,210,150', .35); bedD(60, 0); nightstand(-260);
  const p = breathe(PS.sitPhone, t, .5); man(30, S_M * .95, p, { ...LF, lift: 52, face: 1, mood: 'neutral', t, look: [1, -1.5] }); const h = jp(30, GY - 52, S_M * .95, p, 'rh', 1); phone(h[0] + 2, h[1] - 2, 1.05, .2, { screen: 1, t }); }
function warmRight(t) { const k = t > CUT[10] ? 1 : 0; vgrad([[0, '#2a2234'], [1, '#4a3024']], 300, GY); g.fillStyle = '#0a0b10'; g.fillRect(-900, GY, 1800, 700); windowSky(0, 860, 420, 380, 1, t); couchD(0, 1);
  man(-95, S_M, PS.sitSleep, { ...SAM, face: .5, mood: 'calm', blink: 1, t }); cup(-30, GY - 20, 1.4, t, { steam: 0 }); cup(60, GY - 20, 1.4, t, { steam: 0 });
  // the empty seat still glows warm
  const w = .5 + .5 * sm((t - CHAIR) / .8); glowDot(95, GY - 140, 230, '255,170,80', .55 * w); g.save(); g.strokeStyle = `rgba(255,200,120,${.5 * w})`; g.lineWidth = 3; for (let i = 0; i < 4; i++) { g.beginPath(); for (let j = 0; j < 16; j++) { const yy = GY - 170 - j * 12, xx = 50 + i * 30 + Math.sin(t * 3 + j * .6 + i) * 6; j ? g.lineTo(xx, yy) : g.moveTo(xx, yy); } g.stroke(); } g.restore(); }
// ---------- 11 the warm chair (right big) ----------
function sWarm(t) { panels(t, kf(DIVM, t), mornLeft, warmRight, { camL: { z: 1.5, fx: 40, fy: GY - 190, sy: 1180 }, camR: { z: kf([[CUT[10], 1.2], [WARMW, 1.45], [CUT[11], 1.5]], t), fx: 40, fy: GY - 240, sy: 1170 }, dimL: .5 }); }
// ---------- 12 words vs you ----------
function sWords(t) { const yr = t > ST[12] - .2; panels(t, kf(DIVM, t), wordsLeft, youRight, { camL: { z: 1.5, fx: 40, fy: GY - 190, sy: 1180 }, camR: { z: 1.35, fx: 0, fy: GY - 260, sy: 1160 }, dimL: yr ? .5 : 0, dimR: yr ? 0 : .5 }); }
function wordsLeft(t) { mornLeft(t); }
function youRight(t) { teaP(t, 1); }
// ---------- 13 end ----------
function sEnd(t) { panels(t, kf(DIVM, t), wordsLeft, youRight, { camL: { z: 1.4, fx: 40, fy: GY - 190, sy: 1180 }, camR: { z: 1.3, fx: 0, fy: GY - 260, sy: 1160 } }); }
function tags(t, at, div) { [['LEFT', div / 2, at, '#9ec8ff'], ['RIGHT', (div + W) / 2, at + .25, GLD]].forEach(([s, x, a, col]) => { const k = t - a; if (k < 0) return; const e = backOut(cl(k / .3)), bo = Math.abs(Math.sin(t * 5)) * 10; g.save(); g.translate(x, 700); g.scale(e, e); g.font = '900 64px Mont'; const w = g.measureText(s).width + 60; g.fillStyle = 'rgba(0,0,0,.55)'; rrect(-w / 2, -48, w, 96, 48); g.fill(); g.strokeStyle = col; g.lineWidth = 5; g.shadowColor = col; g.shadowBlur = 22; rrect(-w / 2, -48, w, 96, 48); g.stroke(); g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, 0, 4);
  g.beginPath(); g.moveTo(-18, 66 + bo); g.lineTo(18, 66 + bo); g.lineTo(0, 92 + bo); g.fill(); g.restore(); }); }

// ---------- main ----------
const SCN = [sHook, sSender, sType, sLeftR, sRightR, sHistory, sShoes, sRun, sKnock, sTea, sMornL, sWarm, sWords, sEnd];
function render(t) { SHAKE = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  impact(t, KNOCK, 12, .3); impact(t, KNOCK + .3, 8, .25); impact(t, SHOES, 10, .3);
  let i = 0; while (i < CUT.length && t >= CUT[i]) i++;
  g.save(); if (SHAKE) g.translate((rnd(Math.floor(t * 30)) - .5) * SHAKE, (rnd(Math.floor(t * 30) + 7) - .5) * SHAKE); SCN[i](t); g.restore();
  // chat cards (screen space)
  if (i === 0) { const r = t > LEFT1 ? 0 : 0; chatCard(270, 700, .95, t + .35, {}); chatCard(810, 700, .95, t + .35, {}); }
  if (i === 3) { const d = kf(DIVK, t); chatCard(d / 2, 640, .95, 1, { reply: t - THUMB + .1, out: 1 - sm((t - THUMB - .9) / .4) }); }
  if (i === 4) { const d = kf(DIVK, t); chatCard((d + W) / 2, 640, .9, 1, { seen: 1 }); }
  [[0, 1], [2, -1], [4, 1], [6, 1], [7, -1], [9, -1]].forEach(([c2, d]) => whip(t, CUT[c2], .16, d)); [1, 3, 5, 8, 10, 11, 12].forEach(c2 => zoomBlur(t, CUT[c2], .2, .1));
  { const pg = g.createLinearGradient(0, 1500, 0, H); pg.addColorStop(0, 'rgba(0,0,0,0)'); pg.addColorStop(1, 'rgba(0,0,0,.65)'); g.fillStyle = pg; g.fillRect(0, 1500, W, H - 1500); }
  // kinetic text
  if (i === 0) { slamL(["I'M", 'FINE.'], 1, t, -.15, { y: 1640, size: 160, dur: TWOW - IMF + .05, out: .08 }); slamL(['TWO', 'WORDS.', 'TWO', 'FRIENDS.'], 3, t, TWOW - .05, { y: 1640, size: 110, dur: COMM1 - TWOW - .25, out: .1 });
    if (t > COMM1 - .1) slamL(['COMMENT', 'LEFT', 'OR', 'RIGHT', '👇'], [1, 3], t, COMM1 - .1, { y: 1680, size: 96, dur: CUT[0] - COMM1, rot: -.03 }); if (t > LEFT1 - .1) tags(t, LEFT1 - .1, 540); }
  if (i === 1) slamL(['2:14', 'AM'], 0, t, TIME - .05, { y: 1680, size: 160, dur: CUT[1] - TIME - .1 });
  if (i === 2 && t > IMF2 + .5) slamL(["I'M", 'FINE.'], 1, t, IMF2 + .55, { y: 1730, size: 150, dur: CUT[2] - IMF2 - .6 });
  if (i === 3 && t > THUMB - .05) slamL(['👍'], -1, t, THUMB - .05, { x: kf(DIVK, t) / 2, y: 1700, size: 170, dur: CUT[3] - THUMB, line: 0 });
  if (i === 4 && t > STOPS - .05) slamL(['STOPS.'], 0, t, STOPS - .05, { x: (kf(DIVK, t) + W) / 2, y: 1700, size: 130, dur: CUT[4] - STOPS, maxW: W - kf(DIVK, t) - 40 });
  if (i === 5 && t > NOTW - .1) slamL(['NOT', 'AT', '2', 'AM.'], [2, 3], t, NOTW - .1, { y: 1720, size: 130, dur: CUT[5] - NOTW });
  if (i === 6 && t > SHOES - .1) slamL(['SHOES', 'ON.'], 0, t, SHOES - .1, { y: 1700, size: 150, dur: CUT[6] - SHOES + .9, out: .1 });
  if (i === 7) slamL(['SHOES', 'ON.'], 0, t, SHOES - .1, { y: 1700, size: 150, dur: CUT[6] - SHOES + .9, out: .1 });
  if (i === 8 && t > KNOCK - .1) slamL(['KNOCK.', 'KNOCK.'], [0, 1], t, KNOCK - .1, { y: 1700, size: 130, dur: CUT[8] - KNOCK });
  if (i === 9) { slamL(['TWO', 'CUPS', 'OF', 'TEA.'], 3, t, TEA - .05, { y: 1700, size: 110, dur: TALK - TEA - .2, col: '#fff', rc: GLD, accent: GLD, out: .1 }); if (t > SUN - .25) slamL(['UNTIL', 'SUNRISE.'], 1, t, SUN - .25, { y: 1700, size: 120, dur: CUT[9] - SUN + .1, rc: GLD, accent: GLD }); }
  if (i === 10 && t > THUMB9 - .1) slamL(['👍'], -1, t, THUMB9 - .1, { x: kf(DIVM, t) / 2, y: 1700, size: 150, dur: CUT[10] - THUMB9, line: 0, out: .1 });
  if (i === 11 && t > WARMW - .2) slamL(['STILL', 'WARM.'], 1, t, WARMW - .2, { x: (kf(DIVM, t) + W) / 2, y: 1700, size: 130, dur: CUT[11] - WARMW + .1, rc: GLD, accent: GLD, maxW: W - kf(DIVM, t) - 40 });
  if (i === 12) { slamL(['YOUR', 'WORDS.'], -1, t, WORDS - .3, { x: kf(DIVM, t) / 2, y: 1700, size: 120, dur: ST[12] - WORDS, col: '#9aa0b4', accent: '#9aa0b4', maxW: kf(DIVM, t) - 40, out: .1 }); if (t > YOU - .3) slamL(['READ', 'YOU.'], 1, t, YOU - .3, { x: (kf(DIVM, t) + W) / 2, y: 1700, size: 140, dur: CUT[12] - YOU + .2, maxW: W - kf(DIVM, t) - 40 }); }
  if (i === 13 && t < END + .2) { tags(t, WHICH2 - .2, kf(DIVM, t)); if (t > LEFT2 - .1) slamL(['LEFT', 'OR', 'RIGHT?', '👇'], [0, 2], t, LEFT2 - .1, { y: 1690, size: 120, dur: END - LEFT2 + .1 }); }
  flash(t, KNOCK + .5, .4, .3, '255,215,150'); flash(t, SUN, .6, .3, '255,215,150');
  bloomCheap(.22); film(t, { vig: .55, grain: .05, leak: (i === 9 || i === 11) ? .25 : 0, leakCol: '255,170,110', bloom: 0 });
  if (t > END) { g.save(); g.globalAlpha = cl((t - END) / .35) * .66; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); cta(t, t - END); } else captions(t);
  const f = Math.min(1, cl((TOTAL - .1 - t) / .5)); if (f < 1) { g.globalAlpha = 1 - f; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } }
window.KT = { IMF, TWOW, COMM1, LEFT1, TIME, SLEEP, TYPES, IMF2, READS3, THUMB, READS4, STOPS, NEVER, NOTW, SHOES, KNOCK, TEA, TALK, SUN, REMEM, THUMB9, CHAIR, WARMW, WORDS, YOU, WHICH2, LEFT2, END, CUT };
