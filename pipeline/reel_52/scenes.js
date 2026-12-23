// reel_52 — "SAME GRADE. TWO HOMES." Split screen LEFT (the father who shouts) / RIGHT (the father who sits down).
// Two boys, the same 62/100; ten years later the same rejection letter in the rain and DAD on both phones: one puts it away, one calls.
// ---------- key times ----------
const SAME = wd(0, 0), TWO = wd(0, 2), WHICH1 = wd(1, 0), COMM1 = wd(1, 7), LEFT1 = wd(1, 8), RIGHT1 = wd(1, 10);
const SIXTY = wd(2, 7), HUND = wd(2, 11);
const SEES = wd(3, 6), NUMW = wd(3, 8), EXPL = wd(3, 10);
const PUTS = wd(4, 6), DOWNW = wd(4, 9), SITS = wd(4, 11), HIMW = wd(4, 14);
const NIGHTW = wd(5, 4), HIDEW = wd(6, 2), MISTW = wd(6, 4), BRINGW = wd(7, 3), DADW = wd(7, 6);
const TENW = wd(8, 0), RAINW = wd(9, 0), REJW = wd(9, 3), PHONESW = wd(10, 5), DADSCR = wd(10, 6);
const POCKW = wd(11, 7), PUTW = wd(11, 1), CALLW = wd(12, 2), HEARW = wd(12, 4), LETSW = wd(12, 5);
const FORGW = wd(13, 3), VOICEW = wd(13, 5), WASW = wd(13, 6), WHICH2 = wd(14, 1), LEFT2 = wd(14, 8), RIGHT2 = wd(14, 10), END = lend(14) + .35;
const CUT = [ST[2] - .2, SIXTY - .06, ST[3] - .12, ST[4] - .12, ST[5] - .14, ST[6] - .12, ST[7] - .1, ST[8] - .2, ST[9] - .12, ST[10] - .1, DADSCR - .05, ST[11] - .12, ST[12] - .1, ST[13] - .12, ST[14] - .12];
const DIVK = [[0, 540], [CUT[2], 540], [CUT[2] + .45, 700], [CUT[3] - .15, 700], [CUT[3] + .2, 380], [CUT[4] - .15, 380], [CUT[4] + .2, 540], [CUT[5] - .05, 540], [CUT[5] + .3, 720], [CUT[6] - .1, 720], [CUT[6] + .25, 360], [CUT[7] - .1, 360], [CUT[7] + .1, 540], [CUT[11] - .05, 540], [CUT[11] + .3, 720], [CUT[12] - .1, 720], [CUT[12] + .25, 360], [CUT[13] - .1, 360], [CUT[13] + .25, 540]];
const DIV = t => kf(DIVK, t);
const isL = () => PANEL === 0;
const tone = () => PANEL === 0 ? 0 : 1;

// ---------- 0 hook: both boys hold up the same paper ----------
function sHook(t) { const z = kf([[0, 2.35], [TWO, 2.2], [WHICH1, 1.9], [CUT[0], 1.6]], t);
  panels(t, DIV(t), hookP, hookP, { camL: { z, fx: 0, fy: GY - 200, sy: 1150 }, camR: { z, fx: 0, fy: GY - 200, sy: 1150 } }); }
function hookP(t) { room(t, { tone: tone(), lamp: 1, door: 1 }); const L = isL();
  // the fathers wait in the dark behind
  const p = breathe(PS.show, t, 1); kid(-62, S_KID, p, { mood: L ? 'shock' : 'neutral', face: .2, look: [1.5, 0], t });
  const [hx, hy] = jp(-62, GY, S_KID, p, 'rh', .2); paper(hx + 34, hy + 30, .95, (L ? -.08 : .08) + Math.sin(t * 1.5) * .02);
}

// ---------- 1 walk home ----------
function sWalk(t) { panels(t, DIV(t), walkP, walkP, { camL: { z: 1.25, fx: 0, fy: GY - 240, sy: 1060 }, camR: { z: 1.25, fx: 0, fy: GY - 240, sy: 1060 } }); }
function walkP(t) { const L = isL(); room(t, { tone: tone() }); const u = t - CUT[0];
  dad(-160, S_DAD, idle2(t + PANEL * 2), { face: .5, mood: L ? 'neutral' : 'calm' });
  const d = 190 * sm(cl(u / 2.4)), x = 210 - d, walking = u < 2.4; const p = walking ? gait(d / (S_KID * 53) * 6.283, .15) : mix(idle2(t), PS.holdOne, sm((u - 2.4) / .5));
  kid(x, S_KID, p, { face: -1, mood: 'neutral', t }); const hp = jp(x, GY, S_KID, p, 'rh', -1); paper(hp[0] - 10, hp[1] - 20, .55, .25 + (walking ? Math.sin(u * 7) * .1 : 0));
}
// ---------- 2 insert: 62/100 ----------
function sInsert(t) { const u = t - CUT[1]; panels(t, 540, (tt) => insP(tt, u), (tt) => insP(tt, u), { camL: { z: 1, fx: 0, fy: 960 }, camR: { z: 1, fx: 0, fy: 960 } }); }
function insP(t, u) { vgrad(isL() ? [[0, '#070a14'], [1, '#141a2c']] : [[0, '#140c08'], [1, '#2a1a10']]); glowDot(0, 1000, 600, isL() ? COLD : WARM, .25);
  paper(0, 1060 + Math.sin(t * 1.3 + PANEL) * 6, 2.6, (isL() ? -.06 : .06) + Math.sin(t * .8) * .01); }

// ---------- 3 LEFT: he explodes ----------
function sLeft(t) { const u = t - CUT[2], pz = kf([[CUT[2], 1.25], [SEES, 1.3], [EXPL - .4, 1.4], [EXPL, 1.5], [CUT[3], 1.45]], t);
  panels(t, DIV(t), leftExplode, rightWait, { camL: { z: pz, fx: -20, fy: GY - 250, sy: 1080 }, camR: { z: 1.25, fx: 0, fy: GY - 240, sy: 1060 }, dimR: .55 }); }
function leftExplode(t) { const ex = cl((t - EXPL) / .25), red = t > EXPL ? .6 + .4 * Math.exp(-(t - EXPL) * 2) : 0; room(t, { tone: 0, red });
  // dad: reaches, reads, leans back, shouts
  let p; const take = SEES - 1.1;
  if (t < take) p = mix(idle2(t), PS.readD, sm((t - take + .6) / .6) * .5);
  else if (t < EXPL - .35) p = mix(PS.readD, PS.readD, 0);
  else if (t < EXPL) p = mix(PS.readD, { ...PS.readD, h: [-6, -172], n: [-8, -150] }, sm((t - EXPL + .35) / .35));
  else p = tremble(mix(PS.readD, PS.shout, sm(ex)), t, 2);
  dad(-130, S_DAD, p, { face: .7, mood: t > EXPL - .35 ? 'angry' : (t > SEES ? 'neutral' : 'neutral'), talk: t > EXPL ? t : 0, look: t > SEES && t < EXPL ? [1.2, 2] : [0, 0] });
  // paper: kid hands it over, dad holds it, then crumples and throws it down
  const kp = t < take + .3 ? mix(PS.holdOne, idle2(t), sm((t - take) / .4)) : (t > EXPL + .1 ? mix(idle2(t), PS.shrink, sm((t - EXPL - .1) / .4)) : idle2(t));
  kid(120, S_KID, kp, { face: -1, mood: t > EXPL ? 'sad' : 'neutral', tear: t > EXPL + .8 ? (t - EXPL) * .6 : 0, t });
  const kh = jp(120, GY, S_KID, PS.holdOne, 'rh', -1), dh = jp(-130, GY, S_DAD, p, 'rh', .7), dl = jp(-130, GY, S_DAD, p, 'lh', .7);
  if (t < take) paper(kh[0] - 10, kh[1] - 20, .55, .25);
  else if (t < EXPL + .15) { const k2 = sm((t - take) / .5); paper(lerp(kh[0] - 10, (dh[0] + dl[0]) / 2, k2), lerp(kh[1] - 20, (dh[1] + dl[1]) / 2 - 40, k2), lerp(.55, .75, k2), lerp(.25, -.1, k2)); }
  else { const f = t - EXPL - .15; const x0 = dh[0], y0 = dh[1]; paper(x0 + f * 260, Math.min(GY - 14, y0 + f * 200 + f * f * 1500), .6, f * 6, { crumple: cl(f / .25), mark: 0 }); }
  bubble('62?! WHAT IS THIS?!', -10, 990, t - EXPL, -60, 1030, { kind: 'angry', size: 50, maxW: 360 });
  if (t > EXPL) { shock(-60, 1090, (t - EXPL) / .5, '255,80,60', 420); }
}
function rightWait(t) { room(t, { tone: 1 }); dad(-130, S_DAD, PS.readD, { face: .7, mood: 'calm', look: [1, 2] }); const dh = jp(-130, GY, S_DAD, PS.readD, 'rh', .7), dl = jp(-130, GY, S_DAD, PS.readD, 'lh', .7); paper((dh[0] + dl[0]) / 2, (dh[1] + dl[1]) / 2 - 40, .75, -.1); kid(120, S_KID, idle2(t), { face: -1, mood: 'neutral', t }); }

// ---------- 4 RIGHT: he puts it down and sits next to him ----------
function sRight(t) { const pz = kf([[CUT[3], 1.25], [SITS, 1.3], [HIMW + .2, 1.45], [CUT[4], 1.47]], t);
  panels(t, DIV(t), leftAfter, rightSit, { camL: { z: 1.25, fx: -20, fy: GY - 240, sy: 1060 }, camR: { z: pz, fx: 0, fy: GY - 220, sy: 1090 }, dimL: .55 }); }
function leftAfter(t) { room(t, { tone: 0, red: .55 }); dad(-130, S_DAD, tremble(PS.shout, t, 1), { face: .7, mood: 'angry', talk: t }); kid(120, S_KID, PS.shrink, { face: -1, mood: 'sad', tear: t * .6, t }); paper(220, GY - 14, .6, 2.2, { crumple: 1, mark: 0 }); }
function rightSit(t) { room(t, { tone: 1, couch: 30, lamp: 1 + .25 * sm((t - SITS) / .8) }); tableD(-300);
  // kid already sits on the couch, head down; dad stands left with the paper
  const kidLook = t > SITS + .4; kid(110, S_KID, mix(PS.sitK, { ...PS.sitK, h: [-6, -120] }, kidLook ? 0 : 1), { face: -1, mood: kidLook ? 'smile' : 'sad', t, look: kidLook ? [-1.5, 0] : [0, 2] });
  let x = -150, p;
  if (t < PUTS - .1) p = mix(idle2(t), PS.readD, .9);
  else if (t < DOWNW + .3) p = mix(PS.readD, PS.putDown, sm((t - PUTS + .1) / .5));
  else if (t < SITS - .1) { const k = sm((t - DOWNW - .3) / (SITS - DOWNW - .2)); p = gait(k * 2.5, 0); x = lerp(-150, -60, k); }
  else { const k = sm((t - SITS + .1) / .55); x = -60; p = mix(PS.putDown, { ...PS.sitD, re: [30, -112], rh: [70, -100] }, k); }
  const face = t < DOWNW + .3 ? -.6 : .6; const xx = t < DOWNW + .3 ? -150 : x;
  // while putting down he faces the table on the left
  dad(xx, S_DAD, p, { face, mood: t > SITS ? 'smile' : 'calm', lift: 0 });
  const dh = jp(xx, GY, S_DAD, p, 'rh', face), dl = jp(xx, GY, S_DAD, p, 'lh', face);
  if (t < PUTS - .1) paper((dh[0] + dl[0]) / 2, (dh[1] + dl[1]) / 2 - 40, .75, .1);
  else { const k = sm((t - PUTS + .1) / .8); paper(lerp((dh[0] + dl[0]) / 2, -300, k), lerp((dh[1] + dl[1]) / 2 - 40, GY - 158, k), lerp(.75, .7, k), lerp(.1, 1.45, k)); }
  bubble("Let's look at it together.", 10, 1010, t - SITS - .35, -20, 1150, { kind: 'warm', size: 44, maxW: 380 });
  if (t > SITS) glowDot(20, GY - 180, 420, WARM, .22 * sm((t - SITS) / 1));
}

// ---------- 5 that night ----------
function sNight(t) { panels(t, DIV(t), nightP, nightP, { camL: { z: 1.6, fx: 30, fy: GY - 200, sy: 1150 }, camR: { z: 1.6, fx: 30, fy: GY - 200, sy: 1150 } }); }
function nightP(t) { const L = isL(); room(t, { tone: tone(), lamp: .35, door: 0, bed: 0, dark: .15 }); bedD(60, tone());
  kid(30, S_KID, breathe(PS.sitBed, t, .6), { lift: 52, face: L ? -1 : 1, mood: L ? 'sad' : 'smile', t, look: L ? [0, 2] : [1, -1] }); }

// ---------- 6 LEFT: hide your mistakes ----------
function sHide(t) { panels(t, DIV(t), hideP, nightKeep, { camL: { z: 1.6, fx: 20, fy: GY - 160, sy: 1150 }, camR: { z: 1.6, fx: 30, fy: GY - 200, sy: 1150 }, dimR: .55 }); }
function hideP(t) { room(t, { tone: 0, lamp: .35, door: 0, dark: .15 }); bedD(60, 0); const k = sm((t - CUT[5]) / .5), push = sm((t - HIDEW + .2) / .6);
  const p = mix(PS.sitBed, t > MISTW ? PS.look : PS.hide, k); const x = lerp(30, -40, k);
  kid(x, S_KID, p, { face: 1, mood: t > MISTW ? 'shock' : 'sad', look: t > MISTW ? [-2, 0] : [1, 1], t });
  const h = jp(x, GY, S_KID, p, 'rh', 1); paper(lerp(h[0], h[0] + 120, push), lerp(h[1] - 10, GY - 30, push), .55, 1.57 * push, { a: 1 - cl((push - .85) / .15) });
  if (t > MISTW) { g.save(); g.globalAlpha = .5; glowDot(-40, GY - 160, 200, '255,60,50', .25); g.restore(); } }
function nightKeep(t) { room(t, { tone: 1, lamp: .35, door: 0, dark: .15 }); bedD(60, 1); kid(30, S_KID, breathe(PS.sitBed, t, .6), { lift: 52, face: 1, mood: 'smile', t }); }

// ---------- 7 RIGHT: bring them to Dad ----------
function sBring(t) { panels(t, DIV(t), hideKeep, bringP, { camL: { z: 1.6, fx: 20, fy: GY - 160, sy: 1150 }, camR: { z: 1.1, fx: 0, fy: GY - 230, sy: 1160 }, dimL: .55 }); }
function hideKeep(t) { room(t, { tone: 0, lamp: .35, door: 0, dark: .15 }); bedD(60, 0); kid(-40, S_KID, PS.look, { face: 1, mood: 'sad', t }); }
function bringP(t) { room(t, { tone: 1, couch: 0 }); const u = t - CUT[6];
  // dad kneels on the left; the boy runs in from the door with a new paper
  const kp = sm((t - BRINGW + .2) / .3); dad(-170, S_DAD, mix(PS.kneel, { ...PS.kneel, re: [34, -150], rh: [60, -196] }, sm((t - DADW + .15) / .25)), { face: .8, mood: 'happy' });
  const d = 300 * sm(cl(u / 1.4)), x = 230 - d; const run = u < 1.4; const hi = sm((t - DADW + .15) / .25);
  const p = run ? gait(d / (S_KID * 64) * 6.283, .8) : mix(PS.holdOne, PS.high5, hi); kid(x, S_KID, p, { face: -1, mood: 'happy', t, wind: run ? 1 : 0 });
  const h = jp(x, GY, S_KID, run ? PS.holdOne : mix(PS.holdOne, { ...PS.holdOne }, 0), 'lh', -1); paper(x + 20, GY - 120, .5, -.2, { mark: 0 });
  if (t > DADW) { sparks(-40, 1060, DADW, t, 26, GLD, 420); shock(-40, 1080, (t - DADW) / .5, '255,210,130', 260); }
}

// ---------- 8 ten years later ----------
function sTen(t) { const u = cl((t - CUT[7]) / (CUT[8] - CUT[7])); panels(t, 540, (tt) => tenP(tt, u), (tt) => tenP(tt, u), { camL: { z: lerp(1.2, 1.05, u), fx: 0, fy: GY - 260, sy: 1130 }, camR: { z: lerp(1.2, 1.05, u), fx: 0, fy: GY - 260, sy: 1130 } }); }
function tenP(t, u) { const L = isL(); const gr = sm((u - .15) / .6);
  if (u < .5) room(t, { tone: tone(), dark: .3 }); else street(t, { tone: tone() });
  // flying calendar pages
  g.save(); for (let i = 0; i < 18; i++) { const ph = (u * 2.2 + rnd(i)) % 1; g.globalAlpha = .7 * Math.sin(Math.PI * ph); g.fillStyle = '#e8e4da'; g.translate(0, 0); const px = (rnd(i + 3) - .5) * 500 + Math.sin(i + t * 3) * 40, py = 1500 - ph * 1100; g.save(); g.translate(px, py); g.rotate(ph * 6 + i); g.fillRect(-26, -32, 52, 64); g.fillStyle = '#c33'; g.fillRect(-26, -32, 52, 12); g.restore(); } g.restore();
  const s = lerp(S_KID, S_MAN, gr); kid(0, s, idle2(t), { face: L ? .2 : -.2, mood: 'neutral', t, alpha: 1 });
  if (u > .45) rainL(t, sm((u - .45) / .3)); }

// ---------- 9 rain + rejection letter ----------
function sLetter(t) { const z = kf([[CUT[8], 1.3], [REJW, 1.55], [CUT[9], 1.6]], t); panels(t, 540, letterP, letterP, { camL: { z, fx: 0, fy: GY - 300, sy: 1120 }, camR: { z, fx: 0, fy: GY - 300, sy: 1120 } }); }
function letterP(t) { const L = isL(); street(t, { tone: tone() }); const p = breathe(PS.letterRead, t, .6);
  kid(0, S_MAN, p, { face: L ? .3 : -.3, mood: t > REJW + .3 ? 'sad' : 'neutral', look: [0, 2], t });
  const a = jp(0, GY, S_MAN, p, 'lh', L ? .3 : -.3), b = jp(0, GY, S_MAN, p, 'rh', L ? .3 : -.3);
  paper((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 58, 1.05, L ? .08 : -.08, { mark: 0, letter: 1, stamp: t > REJW ? t - REJW : 0 }); rainL(t, 1); }

// ---------- 10 phones out ----------
function sPhones(t) { panels(t, 540, phonesP, phonesP, { camL: { z: 1.35, fx: 0, fy: GY - 300, sy: 1120 }, camR: { z: 1.35, fx: 0, fy: GY - 300, sy: 1120 } }); }
function phonesP(t) { const L = isL(); street(t, { tone: tone() }); const k = sm((t - CUT[9]) / .6); const p = mix(PS.letterRead, PS.phoneLook, k);
  kid(0, S_MAN, p, { face: L ? .3 : -.3, mood: 'sad', look: [0, 2], t }); const h = jp(0, GY, S_MAN, p, 'rh', L ? .3 : -.3);
  phone(h[0], h[1] - 6, 1.2, L ? -.1 : .1, { screen: sm((t - PHONESW) / .3), t }); if (t > PHONESW) glowDot(h[0], h[1] - 40, 160, '150,190,255', .3); rainL(t, 1); }
function sPhoneIns(t) { panels(t, 540, phIns, phIns, { camL: { z: 1, fx: 0, fy: 960 }, camR: { z: 1, fx: 0, fy: 960 } }); }
function phIns(t) { vgrad(isL() ? [[0, '#05070e'], [1, '#101626']] : [[0, '#0e0a10'], [1, '#22181c']]); glowDot(0, 1050, 500, '150,190,255', .25); phone(0, 1070 + Math.sin(t * 2 + PANEL) * 5, 4.4, isL() ? -.05 : .05, { screen: 1, t }); rainL(t, .7, 0, 50); }

// ---------- 11 LEFT: phone back in the pocket ----------
function sPocket(t) { panels(t, DIV(t), pocketP, holdKeep, { camL: { z: kf([[CUT[11], 1.3], [POCKW + .3, 1.15]], t), fx: 0, fy: GY - 280, sy: 1130 }, camR: { z: 1.35, fx: 0, fy: GY - 300, sy: 1120 }, dimR: .55 }); }
function pocketP(t) { const k = sm((t - PUTW) / .8), w = sm((t - POCKW - .1) / 1.4); street(t, { tone: 0, dark: .35 * w });
  let p = mix(PS.phoneLook, PS.pocket, k), x = 0; if (t > POCKW + .1) { const d = 150 * w; x = -d; p = mix(p, gait(d / (S_MAN * 53) * 6.283, 0), cl(w * 4)); }
  kid(x, S_MAN, p, { face: t > POCKW + .1 ? -1 : .3, mood: 'sad', look: [0, 2], t, alpha: 1 - .35 * w });
  const h = jp(x, GY, S_MAN, p, 'rh', .3); if (k < .95) phone(h[0], h[1] - 6, 1.2, -.1 + k * 1.4, { screen: 1 - k, t, a: 1 - sm((k - .75) / .2) }); rainL(t, 1); }
function holdKeep(t) { street(t, { tone: 1 }); kid(0, S_MAN, PS.phoneLook, { face: -.3, mood: 'sad', look: [0, 2], t }); const h = jp(0, GY, S_MAN, PS.phoneLook, 'rh', -.3); phone(h[0], h[1] - 6, 1.2, .1, { screen: 1, t }); rainL(t, 1); }

// ---------- 12 RIGHT: he calls ----------
function sCall(t) { panels(t, DIV(t), leftGone, callP, { camL: { z: 1.15, fx: 0, fy: GY - 280, sy: 1130 }, camR: { z: kf([[CUT[12], 1.35], [LETSW, 1.5], [CUT[13], 1.55]], t), fx: 0, fy: GY - 300, sy: 1130 }, dimL: .6 }); }
function leftGone(t) { street(t, { tone: 0, dark: .35 }); kid(-150, S_MAN, gait(150 / (S_MAN * 53) * 6.283 + (t - CUT[12]) * 2, 0), { face: -1, mood: 'sad', t, alpha: .65 }); rainL(t, 1); }
function callP(t) { const gk = sm((t - LETSW + .2) / 1.4); street(t, { tone: 1, gold: gk });
  // golden memory: the father and the small boy on the couch, behind him
  if (t > LETSW - .1) { const a = .45 * sm((t - LETSW + .1) / .8); g.save(); g.globalAlpha = a; couchD(-120, 1); dad(-190, S_DAD * .9, { ...PS.sitD, re: [30, -112], rh: [70, -100] }, { face: .6, mood: 'smile', color: '#ffd89a', glow: 'rgba(255,190,90,.9)', shadow: false }); kid(-50, S_KID * .9, PS.sitK, { face: -1, mood: 'smile', color: '#ffd89a', glow: 'rgba(255,190,90,.9)', shadow: false }); g.restore(); }
  const k = sm((t - CALLW + .3) / .6); const p = mix(PS.phoneLook, PS.ear, k);
  kid(110, S_MAN, p, { face: -.3, mood: t > LETSW ? 'smile' : 'sad', blink: t > LETSW + .6 ? 1 : 0, look: [0, k > .5 ? 0 : 2], t, tear: t > LETSW ? (t - LETSW) * .5 : 0 });
  const h = jp(110, GY, S_MAN, p, 'rh', -.3); phone(h[0] - 4, h[1] + 4, 1.2, lerp(.1, -.35, k), { screen: 1, call: t > CALLW ? 1 : 0, t });
  if (t > CALLW) glowDot(h[0], h[1], 120 + 30 * Math.sin(t * 10), '255,210,140', .35);
  bubble("Let's look at it together.", 10, 960, t - LETSW + .05, h[0] - 10, h[1] - 40, { kind: 'warm', size: 42, maxW: 360 });
  rainL(t, 1, gk); }

// ---------- 13 the grade was forgotten, the voice wasn't ----------
function sVoice(t) { panels(t, 540, voiceP, voiceP, { camL: { z: 1.2, fx: 0, fy: GY - 280, sy: 1140 }, camR: { z: 1.2, fx: 0, fy: GY - 280, sy: 1140 } }); }
function voiceP(t) { const L = isL(); street(t, { tone: tone(), gold: L ? 0 : .6, dark: L ? .2 : 0 }); kid(0, S_MAN, idle2(t), { face: L ? .3 : -.3, mood: L ? 'sad' : 'smile', t, look: [0, -1.5] });
  // the old papers float up and dissolve into dust
  const u = t - CUT[13], fd = sm((t - FORGW) / 1.0); if (fd < 1) { paper(0, 990 - u * 50, 1.0, Math.sin(t) * .1, { a: 1 - fd }); }
  if (t > FORGW) { g.save(); for (let i = 0; i < 40; i++) { const k = cl((t - FORGW) / 1.6), an = rnd(i) * 6.28, r = k * (120 + rnd(i + 2) * 200); g.globalAlpha = (1 - k) * .8; g.fillStyle = '#f4f1e8'; g.fillRect(Math.cos(an) * r, 990 - u * 50 + Math.sin(an) * r - k * 120, 4, 4); } g.restore(); }
  const vk = t - VOICEW + .1; if (L) { bubble('62?! WHAT IS THIS?!', 0, 860, vk, 20, 1050, { kind: 'angry', size: 40, maxW: 320 }); } else bubble("Let's look at it together.", 0, 860, vk, 20, 1050, { kind: 'warm', size: 38, maxW: 320 });
  rainL(t, L ? 1 : .8, L ? 0 : .7); }

// ---------- 14 end: LEFT or RIGHT? ----------
function sEnd(t) { panels(t, 540, endP, endP, { camL: { z: 1.05, fx: 0, fy: GY - 260, sy: 1140 }, camR: { z: 1.05, fx: 0, fy: GY - 260, sy: 1140 } }); }
function endP(t) { const L = isL(); if (L) room(t, { tone: 0, red: .25 }); else room(t, { tone: 1, couch: 30 });
  if (L) { dad(-140, S_DAD, PS.shout, { face: .7, mood: 'angry', alpha: .9 }); kid(110, S_KID, PS.shrink, { face: -1, mood: 'sad', t }); }
  else { dad(-60, S_DAD, { ...PS.sitD, re: [30, -112], rh: [70, -100] }, { face: .6, mood: 'smile' }); kid(110, S_KID, PS.sitK, { face: -1, mood: 'smile', t }); }
}
function tags(t, at, a2 = 1) { [['LEFT', DIV(t) / 2, at, '#ff5a4a'], ['RIGHT', (DIV(t) + W) / 2, at + .25, GLD]].forEach(([s, x, a, col]) => { const k = t - a; if (k < 0) return; const e = backOut(cl(k / .3)), bo = Math.abs(Math.sin(t * 5)) * 10; g.save(); g.globalAlpha = a2; g.translate(x, 730); g.scale(e, e); g.font = '900 64px Mont'; const w = g.measureText(s).width + 60; g.fillStyle = 'rgba(0,0,0,.55)'; rrect(-w / 2, -48, w, 96, 48); g.fill(); g.strokeStyle = col; g.lineWidth = 5; g.shadowColor = col; g.shadowBlur = 22; rrect(-w / 2, -48, w, 96, 48); g.stroke(); g.fillStyle = col; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(s, 0, 4);
  g.beginPath(); g.moveTo(-18, 66 + bo); g.lineTo(18, 66 + bo); g.lineTo(0, 92 + bo); g.fill(); g.restore(); }); }

// ---------- main ----------
const SCN = [sHook, sWalk, sInsert, sLeft, sRight, sNight, sHide, sBring, sTen, sLetter, sPhones, sPhoneIns, sPocket, sCall, sVoice, sEnd];
function render(t) { SHAKE = 0; g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; g.filter = 'none'; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  impact(t, EXPL, 30, .5); impact(t, REJW, 10, .3); impact(t, DADW, 12, .3);
  let i = 0; while (i < CUT.length && t >= CUT[i]) i++;
  g.save(); if (SHAKE) g.translate((rnd(Math.floor(t * 30)) - .5) * SHAKE, (rnd(Math.floor(t * 30) + 7) - .5) * SHAKE); SCN[i](t); g.restore();
  [[0, 1], [2, -1], [5, 1], [9, -1], [12, 1]].forEach(([c2, d]) => whip(t, CUT[c2], .16, d)); [1, 7, 8, 10, 13].forEach(c2 => zoomBlur(t, CUT[c2], .2, .12));
  { const pg = g.createLinearGradient(0, 1500, 0, H); pg.addColorStop(0, 'rgba(0,0,0,0)'); pg.addColorStop(1, 'rgba(0,0,0,.65)'); g.fillStyle = pg; g.fillRect(0, 1500, W, H - 1500); }
  // kinetic text
  if (i === 0) { slamL(['SAME', 'GRADE.'], 1, t, SAME - .05, { y: 1640, size: 150, dur: TWO - SAME - .1, out: .08 }); slamL(['TWO', 'HOMES.'], 1, t, TWO - .05, { y: 1640, size: 150, dur: COMM1 - TWO - .2 });
    if (t > COMM1 - .1) slamL(['COMMENT', 'LEFT', 'OR', 'RIGHT', '👇'], [1, 3], t, COMM1 - .1, { y: 1680, size: 96, dur: CUT[0] - COMM1, rot: -.03 }); if (t > LEFT1 - .1) tags(t, LEFT1 - .1); }
  if (i === 2) slamL(['62/100'], 0, t, SIXTY, { y: 1690, size: 190, dur: CUT[2] - SIXTY - .2 });
  if (i === 3) slamL(['WHAT', 'IS', 'THIS?!'], 2, t, EXPL - .02, { x: DIV(t) / 2, y: 1700, size: 110, dur: 1.2, maxW: DIV(t) - 40 });
  if (i === 4 && t > SITS + .2) slamL(['TOGETHER.'], -1, t, SITS + .25, { x: (DIV(t) + W) / 2, y: 1700, size: 120, dur: CUT[4] - SITS - .5, col: GLD, accent: GLD, maxW: W - DIV(t) - 40 });
  if (i === 6) slamL(['HIDE', 'IT.'], 0, t, HIDEW - .05, { x: DIV(t) / 2, y: 1700, size: 140, dur: CUT[6] - HIDEW - .1, maxW: DIV(t) - 40 });
  if (i === 7) slamL(['BRING', 'IT.'], -1, t, BRINGW - .05, { x: (DIV(t) + W) / 2, y: 1700, size: 140, dur: CUT[7] - BRINGW - .1, col: GLD, accent: GLD, maxW: W - DIV(t) - 40 });
  if (i === 8) slamL(['10', 'YEARS', 'LATER.'], 0, t, TENW - .05, { y: 1680, size: 130, dur: CUT[8] - TENW - .1 });
  if (i === 9) slamL(['REJECTED.'], 0, t, REJW + .02, { y: 1700, size: 150, dur: CUT[9] - REJW - .2 });
  if (i === 11) slamL(['DAD'], -1, t, DADSCR, { y: 1700, size: 170, dur: CUT[11] - DADSCR - .15 });
  if (i === 12) slamL(['POCKET.'], -1, t, POCKW - .05, { x: DIV(t) / 2, y: 1700, size: 120, dur: CUT[12] - POCKW - .1, accent: '#8a93b0', maxW: DIV(t) - 40 });
  if (i === 13) slamL(['CALL.'], -1, t, CALLW - .05, { x: (DIV(t) + W) / 2, y: 1700, size: 140, dur: CUT[13] - CALLW - .1, col: GLD, accent: GLD, maxW: W - DIV(t) - 40 });
  if (i === 14) { slamL(['FORGOTTEN.'], -1, t, FORGW - .05, { y: 1680, size: 130, dur: VOICEW - FORGW - .25, col: '#9aa0b4', accent: '#9aa0b4', out: .1 }); slamL(['THE', 'VOICE', "WASN'T."], 1, t, VOICEW - .2, { y: 1680, size: 120, dur: CUT[14] - VOICEW });
  }
  if (i === 15 && t < END + .2) { tags(t, WHICH2 - .2); if (t > LEFT2 - .1) slamL(['LEFT', 'OR', 'RIGHT?', '👇'], [0, 2], t, LEFT2 - .1, { y: 1690, size: 120, dur: END - LEFT2 + .1 }); }
  invertFrame(t, EXPL, .07); invertFrame(t, REJW + .02, .05); flash(t, DADW, .3, .4, '255,225,150'); flash(t, LETSW, .5, .35, '255,215,150');
  bloomCheap(.22); film(t, { vig: .55, grain: .05, leak: (i === 4 || i === 13 || i === 7) ? .25 : 0, leakCol: '255,170,110', bloom: 0 });
  if (t > END) { g.save(); g.globalAlpha = cl((t - END) / .35) * .66; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.restore(); cta(t, t - END); } else captions(t);
  const f = Math.min(cl((t + .05) / .06), cl((TOTAL - .1 - t) / .5)); if (f < 1) { g.globalAlpha = 1 - f; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } }
window.KT = { SAME, TWO, COMM1, LEFT1, RIGHT1, SIXTY, SEES, EXPL, PUTS, DOWNW, SITS, NIGHTW, HIDEW, BRINGW, DADW, TENW, RAINW, REJW, PHONESW, DADSCR, PUTW, POCKW, CALLW, LETSW, FORGW, VOICEW, WHICH2, LEFT2, END, CUT };
