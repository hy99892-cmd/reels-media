// world2.js — Cubeville v2 sets & look: brighter cinematic lighting (rim light, movable sun), attic, time tunnel,
// neon future city, giant robot, retro toaster, 2D post (grade + bloom + grain). Needs world.js + avatar.js.
const rim = new THREE.DirectionalLight(0x9fd8ff, 1.6); rim.position.set(-20, 18, -30); scene.add(rim); scene.add(rim.target);
scene.add(sun.target);
function sunAt(x, z) { const d = sun.position.clone().sub(sun.target.position); sun.target.position.set(x, 0, z); sun.position.copy(sun.target.position).add(d); rim.target.position.set(x, 0, z); rim.position.set(x - 20, 18, z - 30); }
// fixed pool of point lights (count never changes → no shader recompiles)
const PL = []; for (let i = 0; i < 5; i++) { const p = new THREE.PointLight(0xffffff, 0, 30, 1.6); scene.add(p); PL.push(p); }
function lightsOff() { PL.forEach(p => p.intensity = 0); }
function pl(i, x, y, z, col, inten, dist = 30) { const p = PL[i]; p.position.set(x, y, z); p.color.set(col); p.intensity = inten; p.distance = dist; }
function look(mode2) { // brighter, more saturated than v1
  setTime(mode2 === 'neon' ? 'night' : mode2);
  if (mode2 === 'day') { hemi.intensity = 2.0; sun.intensity = 3.6; renderer.toneMappingExposure = 1.35; rim.intensity = 1.8; rim.color.set(0xbfe4ff); }
  if (mode2 === 'dawn') { hemi.intensity = 2.0; sun.intensity = 3.6; renderer.toneMappingExposure = 1.35; rim.intensity = 2.2; rim.color.set(0xffd2a0); }
  if (mode2 === 'sunset') { hemi.intensity = 1.8; sun.intensity = 3.4; renderer.toneMappingExposure = 1.35; rim.intensity = 2.4; rim.color.set(0xff9ad0); }
  if (mode2 === 'neon') { paintSky('#07031a', '#2a0f5e', '#c23aa8'); scene.fog = new THREE.Fog(0x3a1660, 40, 170); hemi.color.set(0xb8a0ff); hemi.groundColor.set(0x301050); hemi.intensity = 1.5; sun.color.set(0x9fb4ff); sun.intensity = 1.8; rim.color.set(0xff4fd8); rim.intensity = 1.8; renderer.toneMappingExposure = 1.25; }
  if (mode2 === 'night') { hemi.intensity = 1.5; rim.intensity = 2.0; rim.color.set(0x7fb0ff); renderer.toneMappingExposure = 1.45; }
}
// ---------- attic (x = -200) ----------
function attic() {
  const g = new THREE.Group(); g.position.set(-200, 0, 0); scene.add(g); const X = -200;
  const plankT = (base) => cvTex(256, 256, (x, w, h) => { x.fillStyle = base; x.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { x.fillStyle = `rgba(0,0,0,${.06 + R(i) * .1})`; x.fillRect(0, i * 32, w, 32); x.fillStyle = 'rgba(0,0,0,.35)'; x.fillRect(0, i * 32, w, 2); x.fillStyle = 'rgba(255,230,190,.08)'; for (let k = 0; k < 6; k++) x.fillRect(R(i * 9 + k) * w, i * 32 + 6 + R(k + i) * 20, 40 + R(k) * 60, 2); } });
  const floorT = plankT('#8a5a34'); floorT.wrapS = floorT.wrapT = THREE.RepeatWrapping; floorT.repeat.set(3, 3);
  const fl = new THREE.Mesh(new THREE.BoxGeometry(16, .3, 16), smat('#fff', { map: floorT, roughness: .8 })); fl.position.y = -.15; fl.receiveShadow = true; g.add(fl);
  const wallT = plankT('#9b6a42'); wallT.wrapS = wallT.wrapT = THREE.RepeatWrapping; wallT.repeat.set(3, 2);
  const wm = smat('#fff', { map: wallT, roughness: .85 });
  const back = new THREE.Mesh(new THREE.BoxGeometry(16, 11, .3), wm); back.position.set(0, 5.5, -6); back.receiveShadow = true; g.add(back);
  for (const sx of [-1, 1]) { const r = new THREE.Mesh(new THREE.BoxGeometry(11, .3, 16), wm); r.position.set(sx * 4.4, 7.6, 0); r.rotation.z = sx * -.78; r.receiveShadow = true; g.add(r); }
  for (let i = -2; i <= 2; i++) { const beam = rbox(.4, .5, 16, smat('#5a3820'), .05); beam.position.set(i * 3, 10.6 - Math.abs(i) * 2.2, 0); if (i) beam.rotation.z = 0; g.add(beam); }
  // round window with sky + light shaft
  const winT = cvTex(256, 256, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#9fdcff'); gr.addColorStop(1, '#fff4d8'); x.fillStyle = gr; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill(); x.strokeStyle = '#4a2c16'; x.lineWidth = 16; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.stroke(); x.beginPath(); x.moveTo(128, 8); x.lineTo(128, 248); x.moveTo(8, 128); x.lineTo(248, 128); x.stroke(); });
  const win = new THREE.Mesh(new THREE.PlaneGeometry(3, 3), new THREE.MeshBasicMaterial({ map: winT, transparent: true })); win.position.set(0, 7.2, -5.82); g.add(win);
  const shaftT = cvTex(64, 256, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, 'rgba(255,240,200,.55)'); gr.addColorStop(1, 'rgba(255,240,200,0)'); x.fillStyle = gr; x.fillRect(0, 0, w, h); });
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(1.4, 3.2, 12, 24, 1, true), new THREE.MeshBasicMaterial({ map: shaftT, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide, opacity: .55 }));
  shaft.position.set(0, 3.6, -1.2); shaft.rotation.x = .62; g.add(shaft);
  // dust motes
  const dg = new THREE.BufferGeometry(), dp = []; for (let i = 0; i < 160; i++) dp.push((R(i) - .5) * 6, R(i + 1) * 8, (R(i + 2) - .5) * 8); dg.setAttribute('position', new THREE.Float32BufferAttribute(dp, 3));
  const dust = new THREE.Points(dg, new THREE.PointsMaterial({ color: 0xfff2c8, size: 3, sizeAttenuation: false, transparent: true, opacity: .8, blending: THREE.AdditiveBlending, depthWrite: false })); g.add(dust);
  // props: boxes, trunk, shelf, lamp, crate (toaster stand), door, photo frame
  const card = smat('#c99a5e', { roughness: .9 }), tape = smat('#e8d29a');
  [[-5.2, -4, 1.6, 1.3, 1.4], [-5.6, -2.3, 1.2, 1, 1.1], [-4.9, -4.1, 1.1, .9, 1, 1.3], [5.4, 1.5, 1.4, 1.2, 1.3], [4.6, 3.2, 1.1, 1, 1]].forEach(([x, z, w, h, d, y = 0]) => { const b = rbox(w, h, d, card, .05); b.position.set(x, y + h / 2, z); g.add(b); const t = rbox(w * 1.01, .05, .25, tape, .02); t.position.set(x, y + h + .01, z); g.add(t); });
  const trunk = rbox(2.2, 1.2, 1.2, smat('#5b2f1c'), .12); trunk.position.set(-4.6, .6, 2.6); trunk.rotation.y = .4; g.add(trunk); const tb = rbox(2.24, .14, 1.24, smat('#c8a040', { metalness: .6, roughness: .35 }), .05); tb.position.set(-4.6, .95, 2.6); tb.rotation.y = .4; g.add(tb);
  const crate = rbox(1.5, 1.05, 1.2, smat('#a07040', { roughness: .85 }), .06); crate.position.set(0, .52, .2); g.add(crate);
  const shelf = rbox(3.4, .14, .7, smat('#5a3820'), .03); shelf.position.set(4.2, 3.2, -5.5); g.add(shelf);
  for (let i = 0; i < 5; i++) { const j = new THREE.Mesh(new THREE.CylinderGeometry(.18, .2, .45 + R(i) * .2, 14), smat(['#7fb5c8', '#c8a07f', '#9fc87f', '#c87f9f', '#e0d090'][i], { roughness: .3, transparent: true, opacity: .85 })); j.position.set(3 + i * .55, 3.5, -5.45); g.add(j); }
  const doorFrame = rbox(2.4, 4.4, .3, smat('#4a2c16'), .05); doorFrame.position.set(4.6, 2.2, -5.84); g.add(doorFrame);
  const doorGlow = new THREE.Mesh(new THREE.PlaneGeometry(2, 4), new THREE.MeshBasicMaterial({ color: 0xffd9a0 })); doorGlow.position.set(4.6, 2.05, -5.66); g.add(doorGlow);
  const doorPiv = new THREE.Group(); doorPiv.position.set(3.6, 0, -5.6); g.add(doorPiv); const door = rbox(2, 4.05, .18, smat('#6b4426'), .05); door.position.set(1, 2.03, 0); doorPiv.add(door);
  const knob = new THREE.Mesh(new THREE.SphereGeometry(.1, 10, 8), smat('#d9b04a', { metalness: .7, roughness: .3 })); knob.position.set(1.75, 2, .14); doorPiv.add(knob);
  // photo frame (texture assigned later from a render target)
  const frame = rbox(2.5, 2, .14, smat('#3a2414'), .05); frame.position.set(-3.4, 4.6, -5.8); g.add(frame);
  const photoM = new THREE.MeshBasicMaterial({ color: 0xd8c090 }); const photo = new THREE.Mesh(new THREE.PlaneGeometry(2.2, 1.7), photoM); photo.position.set(-3.4, 4.6, -5.71); g.add(photo);
  return { g, X, dust, doorPiv, photoM, shaft, crateTop: V3(X, 1.05, .2) };
}
// ---------- retro toaster ----------
function toaster({ old = false, twin = false, scale = 1 } = {}) {
  const g = new THREE.Group(); g.scale.setScalar(scale); scene.add(g);
  const body = smat(old ? '#b9a88a' : '#e9e2d0', { metalness: old ? .25 : .55, roughness: old ? .7 : .22 }), trim = smat(old ? '#7a6a55' : '#c8c8cc', { metalness: .8, roughness: .25 });
  const w = twin ? 1.5 : 1.0; const b = rbox(w, .72, .62, body, .2); b.position.y = .36; g.add(b);
  const stripe = rbox(w + .02, .1, .64, smat(old ? '#8a3a2a' : '#e0402e'), .04); stripe.position.y = .3; g.add(stripe);
  const base = rbox(w + .08, .08, .7, trim, .04); base.position.y = .04; g.add(base);
  const toasts = [];
  (twin ? [-.35, .35] : [-.13, .13]).forEach(o2 => { const sl = rbox(twin ? .12 : .7, .04, twin ? .46 : .12, smat('#111'), .02); sl.position.set(twin ? o2 : 0, .73, twin ? 0 : o2); g.add(sl);
    const tst = rbox(twin ? .08 : .6, .55, twin ? .42 : .08, smat('#d99a52', { roughness: .9 }), .04); tst.position.set(twin ? o2 : 0, .5, twin ? 0 : o2); g.add(tst); toasts.push(tst); });
  const btnM = new THREE.MeshStandardMaterial({ color: 0xff2a2a, emissive: 0xff1010, emissiveIntensity: 1.2, roughness: .3 });
  const buttons = (twin ? [-.42, .42] : [0]).map(bx => { const bt = new THREE.Mesh(new THREE.CylinderGeometry(.09, .09, .08, 20), btnM); bt.rotation.x = Math.PI / 2; bt.position.set(bx, .4, .33); g.add(bt); return bt; });
  const lever = rbox(.08, .2, .1, trim, .03); lever.position.set(w / 2 + .05, .45, 0); g.add(lever);
  const halo = glowSprite('rgba(255,60,40,.9)'); halo.scale.set(.6, .6, 1); halo.position.set(0, .4, .36); g.add(halo);
  let note = null; if (old) { const nt = cvTex(256, 160, (x, w2, h2) => { x.fillStyle = '#f6efd8'; x.fillRect(0, 0, w2, h2); x.fillStyle = '#c0281e'; x.font = '900 46px Mont, sans-serif'; x.textAlign = 'center'; x.fillText('DO NOT', 128, 66); x.fillText('PRESS!', 128, 120); x.strokeStyle = 'rgba(0,0,0,.2)'; x.lineWidth = 3; x.strokeRect(6, 6, 244, 148); });
    note = new THREE.Mesh(new THREE.PlaneGeometry(.62, .39), new THREE.MeshStandardMaterial({ map: nt, roughness: .9 })); note.position.set(-.12, .56, .32); note.rotation.z = .12; g.add(note); }
  return { g, toasts, buttons, halo, btnM, note };
}
// ---------- time tunnel (x = -400) ----------
function tunnel() {
  const g = new THREE.Group(); g.position.set(-400, 0, 0); scene.add(g);
  const T = cvTex(512, 512, (x, w, h) => { const gr = x.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#1a0a4a'); gr.addColorStop(.5, '#3a1a8a'); gr.addColorStop(1, '#1a0a4a'); x.fillStyle = gr; x.fillRect(0, 0, w, h);
    for (let i = 0; i < 14; i++) { x.strokeStyle = ['#46f0ff', '#ff4fd8', '#ffd24a', '#8a7dff'][i % 4]; x.globalAlpha = .55; x.lineWidth = 6 + R(i) * 10; x.beginPath(); for (let y = 0; y <= h; y += 8) x.lineTo((i / 14 * w + y * .9) % w, y); x.stroke(); }
    x.globalAlpha = 1; x.fillStyle = 'rgba(255,255,255,.9)'; x.font = '900 40px Mont, sans-serif'; for (let i = 0; i < 18; i++) x.fillText(['XII', 'III', 'VI', 'IX', '1956', '2026', '2096', '∞'][i % 8], R(i * 3) * w, R(i * 5) * h);
    for (let i = 0; i < 300; i++) { x.fillStyle = `rgba(255,255,255,${R(i) * .8})`; x.fillRect(R(i + 1) * w, R(i + 2) * h, 2, 2); } });
  T.wrapS = T.wrapT = THREE.RepeatWrapping; T.repeat.set(2, 6);
  const tube = new THREE.Mesh(new THREE.CylinderGeometry(7, 7, 220, 48, 1, true), new THREE.MeshBasicMaterial({ map: T, side: THREE.BackSide })); tube.rotation.x = Math.PI / 2; tube.position.z = -90; g.add(tube);
  const clocks = []; const ct = cvTex(256, 256, (x) => { x.fillStyle = 'rgba(255,250,230,.95)'; x.beginPath(); x.arc(128, 128, 120, 0, 7); x.fill(); x.strokeStyle = '#2a1a4a'; x.lineWidth = 12; x.stroke(); x.fillStyle = '#2a1a4a'; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; x.beginPath(); x.arc(128 + Math.sin(a) * 96, 128 - Math.cos(a) * 96, 8, 0, 7); x.fill(); } x.lineWidth = 10; x.beginPath(); x.moveTo(128, 128); x.lineTo(128, 50); x.moveTo(128, 128); x.lineTo(180, 140); x.stroke(); });
  for (let i = 0; i < 12; i++) { const c = new THREE.Mesh(new THREE.CircleGeometry(.9, 32), new THREE.MeshBasicMaterial({ map: ct, transparent: true, side: THREE.DoubleSide })); g.add(c); clocks.push(c); }
  const streaks = []; for (let i = 0; i < 40; i++) { const s = new THREE.Mesh(new THREE.BoxGeometry(.06, .06, 3 + R(i) * 4), new THREE.MeshBasicMaterial({ color: [0x46f0ff, 0xff4fd8, 0xffd24a, 0xffffff][i % 4], transparent: true, opacity: .8, blending: THREE.AdditiveBlending })); g.add(s); streaks.push(s); }
  const upd = (t) => { T.offset.y = -t * .9; T.offset.x = t * .12; clocks.forEach((c, i) => { const z = ((t * 14 + i * 9) % 100); c.position.set(Math.cos(i * 2.1) * (3 + R(i) * 2.5), Math.sin(i * 2.1) * (3 + R(i) * 2.5), -95 + z); c.rotation.z = t * (1 + i % 3) * (i % 2 ? 1 : -1); c.rotation.y = Math.sin(t + i) * .6; });
    streaks.forEach((s, i) => { const z = ((t * 40 + i * 7) % 110); s.position.set(Math.cos(i * 1.7) * (4 + R(i + 3) * 2.6), Math.sin(i * 1.7) * (4 + R(i + 3) * 2.6), -100 + z); }); };
  return { g, upd };
}
// ---------- neon future city (x = 400) ----------
function futureCity() {
  const g = new THREE.Group(); g.position.set(400, 0, 0); scene.add(g);
  const road = new THREE.Mesh(new THREE.BoxGeometry(220, .2, 220), smat('#1a1630', { roughness: .25, metalness: .35 })); road.position.y = -.1; road.receiveShadow = true; g.add(road);
  for (let z = -100; z < 60; z += 5) { const ln = new THREE.Mesh(new THREE.BoxGeometry(.25, .04, 2.6), new THREE.MeshBasicMaterial({ color: 0x46f0ff })); ln.position.set(0, .02, z); g.add(ln); }
  for (const sx of [-1, 1]) { const side = new THREE.Mesh(new THREE.BoxGeometry(5, .4, 200), smat('#2a2448', { roughness: .4 })); side.position.set(sx * 8.5, .2, -40); g.add(side); const edge = new THREE.Mesh(new THREE.BoxGeometry(.18, .1, 200), new THREE.MeshBasicMaterial({ color: sx > 0 ? 0xff4fd8 : 0x46f0ff })); edge.position.set(sx * 6, .42, -40); g.add(edge); }
  const winTex = (hue) => cvTex(64, 256, (x, w, h) => { x.fillStyle = '#141028'; x.fillRect(0, 0, w, h); for (let r = 0; r < 32; r++) for (let c = 0; c < 4; c++) { const on = R(r * 7 + c * 3 + hue) > .45; x.fillStyle = on ? ['#7ff6ff', '#ff8af0', '#ffe27a', '#c0b0ff'][Math.floor(R(r + c + hue) * 4)] : '#251f44'; x.fillRect(4 + c * 15, 4 + r * 8, 10, 4); } });
  const wt = [winTex(1), winTex(2), winTex(3)];
  const towers = [];
  for (let i = 0; i < 26; i++) { const sx = i % 2 ? 1 : -1, row = Math.floor(i / 2), z = 10 - row * 11 - R(i) * 3, x = sx * (14 + R(i + 4) * 8 + (row % 3) * 4), h = 18 + R(i + 9) * 40, w = 6 + R(i + 2) * 4;
    const t = wt[i % 3].clone(); t.needsUpdate = true; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(1, h / 30);
    const m = new THREE.MeshStandardMaterial({ color: 0x2a2450, map: t, emissive: 0xffffff, emissiveMap: t, emissiveIntensity: 1.1, roughness: .4, metalness: .3 });
    const tw = rbox(w, h, w, m, .5); tw.position.set(x, h / 2, z); tw.castShadow = false; g.add(tw); towers.push(tw);
    if (R(i + 11) > .4) { const cap = new THREE.Mesh(new THREE.BoxGeometry(w * .5, 1.2, w * .5), new THREE.MeshBasicMaterial({ color: [0xff4fd8, 0x46f0ff, 0xffd24a][i % 3] })); cap.position.set(x, h + .6, z); g.add(cap); } }
  // neon signs
  const sign = (txt, col, x, y, z, ry, wd = 7) => { const st = cvTex(512, 160, (c, w, h) => { c.fillStyle = 'rgba(10,5,30,.85)'; c.beginPath(); c.roundRect(4, 4, w - 8, h - 8, 26); c.fill(); c.strokeStyle = col; c.lineWidth = 10; c.shadowColor = col; c.shadowBlur = 30; c.stroke(); c.fillStyle = '#fff'; c.font = '900 84px Mont, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(txt, w / 2, h / 2 + 4); });
    const s = new THREE.Mesh(new THREE.PlaneGeometry(wd, wd * 160 / 512), new THREE.MeshBasicMaterial({ map: st, transparent: true })); s.position.set(x, y, z); s.rotation.y = ry; g.add(s); return s; };
  sign('NEO CUBE', '#ff4fd8', -10.2, 9, -14, Math.PI / 2, 9); sign('HOVER BAR', '#46f0ff', 10.2, 7, -24, -Math.PI / 2, 8); sign('YEAR 2096', '#ffd24a', -10.2, 14, -40, Math.PI / 2, 10); sign('ROBO REPAIR', '#7fff8a', 10.2, 12, -6, -Math.PI / 2, 9);
  // hover cars
  const cars = []; for (let i = 0; i < 9; i++) { const c = new THREE.Group(); const b = rbox(2.2, .7, 1.2, smat(['#ff4fd8', '#46f0ff', '#ffd24a', '#ffffff', '#8a7dff'][i % 5], { metalness: .6, roughness: .25 }), .3); c.add(b); const gl = rbox(1.1, .45, 1.0, smat('#1a1a3a', { metalness: .9, roughness: .1 }), .2); gl.position.y = .5; c.add(gl);
    const glow = glowSprite(['rgba(255,80,220,.8)', 'rgba(70,240,255,.8)'][i % 2]); glow.scale.set(3, 1.4, 1); glow.position.y = -.5; c.add(glow); g.add(c); cars.push(c); }
  // floating holo clock
  const holoT = cvTex(256, 256, () => { }); const holo = new THREE.Mesh(new THREE.PlaneGeometry(4, 4), new THREE.MeshBasicMaterial({ map: holoT, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); holo.position.set(0, 11, -30); g.add(holo);
  const upd = (t) => { cars.forEach((c, i) => { const lane = i % 3, dir = i % 2 ? 1 : -1, sp = 9 + (i % 4) * 3; const z = ((t * sp * dir + i * 23) % 120 + 120) % 120 - 100; c.position.set((lane - 1) * 4.5 + (dir > 0 ? 1.5 : -1.5), 4.5 + lane * 3.2 + Math.sin(t * 2 + i) * .3, z); c.rotation.y = dir > 0 ? Math.PI / 2 : -Math.PI / 2; c.rotation.y += Math.PI / 2; });
    const x = holoT.userData.x; x.clearRect(0, 0, 256, 256); x.strokeStyle = 'rgba(70,240,255,.9)'; x.lineWidth = 8; x.beginPath(); x.arc(128, 128, 110, 0, 7); x.stroke(); x.lineWidth = 10; const a = t * 2; x.beginPath(); x.moveTo(128, 128); x.lineTo(128 + Math.sin(a) * 90, 128 - Math.cos(a) * 90); x.moveTo(128, 128); x.lineTo(128 + Math.sin(a / 12) * 60, 128 - Math.cos(a / 12) * 60); x.stroke();
    x.fillStyle = 'rgba(255,80,220,.9)'; for (let i = 0; i < 12; i++) { const b = i / 12 * 6.283; x.fillRect(128 + Math.sin(b) * 96 - 5, 128 - Math.cos(b) * 96 - 5, 10, 10); } holoT.needsUpdate = true; holo.rotation.y = Math.sin(t * .5) * .4; };
  return { g, upd };
}
// ---------- giant robot ----------
function robot({ scale = 1, body = '#e8ecf2', accent = '#ff7a2a' } = {}) {
  const g = new THREE.Group(); g.scale.setScalar(scale); scene.add(g);
  const bm = smat(body, { metalness: .55, roughness: .28 }), am = smat(accent, { metalness: .4, roughness: .35 }), dk = smat('#2a2f3a', { metalness: .6, roughness: .4 });
  const leg = sx => { const p = new THREE.Group(); p.position.set(sx * .8, 2.4, 0); g.add(p); const u = rbox(.9, 1.3, .9, dk, .2); u.position.y = -.6; p.add(u); const l = rbox(1.1, 1.2, 1.1, bm, .25); l.position.y = -1.6; p.add(l); const f = rbox(1.3, .45, 1.7, am, .18); f.position.set(0, -2.2, .2); p.add(f); return p; };
  const legL = leg(-1), legR = leg(1);
  const waist = new THREE.Group(); waist.position.y = 2.5; g.add(waist);
  const hip = rbox(2.2, .6, 1.4, dk, .2); hip.position.y = 0; waist.add(hip);
  const chest = rbox(3.2, 2.6, 2.0, bm, .45); chest.position.y = 1.7; waist.add(chest);
  const cav = rbox(1.8, 1.4, .6, smat('#0b0f1a', { emissive: 0x3a8aff, emissiveIntensity: .25 }), .1); cav.position.set(0, 1.7, .78); waist.add(cav);
  const chestLight = glowSprite('rgba(90,200,255,.9)'); chestLight.scale.set(0, 0, 1); chestLight.position.set(0, 1.7, 1.1); waist.add(chestLight);
  const door = sx => { const p = new THREE.Group(); p.position.set(sx * .95, 1.7, 1.17); waist.add(p); const d = rbox(.95, 1.5, .12, am, .08); d.position.x = -sx * .47; p.add(d); const st = rbox(.6, .1, .14, smat('#fff'), .04); st.position.set(-sx * .47, .4, .02); p.add(st); return p; };
  const doorL = door(-1), doorR = door(1);
  const arm = sx => { const p = new THREE.Group(); p.position.set(sx * 2.0, 2.7, 0); waist.add(p); const sh = new THREE.Mesh(new THREE.SphereGeometry(.6, 20, 14), am); p.add(sh); const u = rbox(.7, 1.6, .7, bm, .2); u.position.y = -1.0; p.add(u); const f = rbox(.85, 1.3, .85, bm, .22); f.position.y = -2.3; p.add(f); const h = rbox(.9, .7, .9, dk, .2); h.position.y = -3.2; p.add(h); return p; };
  const armL = arm(-1), armR = arm(1);
  const headG = new THREE.Group(); headG.position.y = 3.2; waist.add(headG);
  const neck = rbox(.6, .4, .6, dk, .1); neck.position.y = .1; headG.add(neck);
  const head = rbox(2.2, 1.5, 1.6, bm, .4); head.position.y = .95; headG.add(head);
  const visT = cvTex(512, 192, () => { }); const visM = new THREE.MeshBasicMaterial({ map: visT });
  const vis = new THREE.Mesh(rboxGeo(1.8, .75, .1, .05), visM); vis.position.set(0, 1.0, .78); headG.add(vis);
  const ant = rbox(.1, .7, .1, dk, .03); ant.position.set(.6, 1.9, 0); headG.add(ant); const tip = glowSprite('rgba(255,120,40,.95)'); tip.scale.set(.6, .6, 1); tip.position.set(.6, 2.3, 0); headG.add(tip);
  for (const sx of [-1, 1]) { const ear = new THREE.Mesh(new THREE.CylinderGeometry(.32, .32, .25, 20), am); ear.rotation.z = Math.PI / 2; ear.position.set(sx * 1.15, .95, 0); headG.add(ear); }
  const visor = (mode, t) => { const x = visT.userData.x, w = 512, h = 192; x.fillStyle = '#061018'; x.fillRect(0, 0, w, h);
    if (mode === 'eye' || mode === 'eyeR') { x.fillStyle = '#ff2a2a'; x.shadowColor = '#ff2a2a'; x.shadowBlur = 40; x.beginPath(); x.ellipse(256 + (mode === 'eyeR' ? Math.sin(t * 6) * 120 : 0), 96, 60, 46, 0, 0, 7); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.arc(256 + (mode === 'eyeR' ? Math.sin(t * 6) * 120 : 0), 96, 14, 0, 7); x.fill(); x.shadowBlur = 0; }
    else if (mode === 'scan') { const y = (Math.sin(t * 4) * .5 + .5) * h; x.fillStyle = 'rgba(255,60,60,.9)'; x.fillRect(0, y - 6, w, 12); x.fillStyle = 'rgba(255,60,60,.25)'; x.fillRect(0, y - 30, w, 60); }
    else { const blink = mode === 'blink'; x.fillStyle = mode === 'happy' ? '#7fffb0' : '#5fe0ff'; x.shadowColor = x.fillStyle; x.shadowBlur = 30;
      for (const ex of [150, 362]) { x.beginPath(); if (blink) x.roundRect(ex - 50, 90, 100, 14, 7); else if (mode === 'happy') { x.lineWidth = 22; x.strokeStyle = x.fillStyle; x.arc(ex, 120, 46, Math.PI * 1.1, Math.PI * 1.9); x.stroke(); continue; } else x.roundRect(ex - 36, 44, 72, 104, 36); x.fill(); } x.shadowBlur = 0; }
    visT.needsUpdate = true; };
  visor('eyes', 0);
  return { g, waist, headG, doorL, doorR, armL, armR, legL, legR, visor, chestLight, cavPos: () => { const v = V3(0, 1.7, 1.0); waist.localToWorld(v); return v; } };
}
// ---------- 2D post: grade + bloom + grain + vignette ----------
const BLM = document.createElement('canvas'); BLM.width = 270; BLM.height = 480; const blx = BLM.getContext('2d');
function post(src, { filter = 'saturate(1.28) contrast(1.06)', bloom = .22, grain = .05, vig = .4, t = 0 } = {}) {
  g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.clearRect(0, 0, W, H); g.filter = filter; g.drawImage(src, 0, 0); g.filter = 'none';
  if (bloom > 0) { blx.filter = 'brightness(.55) contrast(4)'; blx.clearRect(0, 0, 270, 480); blx.drawImage(src, 0, 0, 270, 480); blx.filter = 'blur(7px)'; blx.globalCompositeOperation = 'copy'; blx.drawImage(BLM, 0, 0); blx.globalCompositeOperation = 'source-over'; blx.filter = 'none';
    g.save(); g.globalCompositeOperation = 'lighter'; g.globalAlpha = bloom; g.drawImage(BLM, 0, 0, W, H); g.restore(); }
  if (vig > 0) { const vg = g.createRadialGradient(W / 2, H * .55, 460, W / 2, H * .55, 1250); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, `rgba(0,0,0,${vig})`); g.fillStyle = vg; g.fillRect(0, 0, W, H); }
  if (grain > 0) { g.save(); g.globalAlpha = grain; for (let i = 0; i < 260; i++) { g.fillStyle = rnd(i + Math.floor(t * 30) * 7) > .5 ? '#fff' : '#000'; g.fillRect(rnd(i * 3 + Math.floor(t * 30)) * W, rnd(i * 5 + Math.floor(t * 30) * 3) * H, 3, 3); } g.restore(); }
}
// render a scene snapshot into a texture (for photos / screens)
function snapshot(w, h, setup) { const rt = new THREE.WebGLRenderTarget(w, h); rt.texture.colorSpace = THREE.SRGBColorSpace; const asp = camera.aspect; camera.aspect = w / h; setup(); camera.updateProjectionMatrix(); renderer.setRenderTarget(rt); renderer.render(scene, camera); renderer.setRenderTarget(null); camera.aspect = asp; camera.updateProjectionMatrix(); return rt.texture; }

// ---------- v3 additions: env reflections, code texture, bird, machine hall, pixel burst ----------
function envLight(top = '#9fd0ff', mid = '#ffffff', bot = '#6a7a5a', inten = .6) {
  const tex = cvTex(512, 256, (x, w, h) => { const gr = x.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, top); gr.addColorStop(.5, mid); gr.addColorStop(1, bot); x.fillStyle = gr; x.fillRect(0, 0, w, h); const s = x.createRadialGradient(w * .3, h * .28, 2, w * .3, h * .28, 40); s.addColorStop(0, '#fff'); s.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = s; x.fillRect(0, 0, w, h); });
  tex.mapping = THREE.EquirectangularReflectionMapping; const pm = new THREE.PMREMGenerator(renderer); const env = pm.fromEquirectangular(tex).texture; pm.dispose(); return env; }
const CODE = cvTex(256, 512, () => { }); CODE.wrapS = CODE.wrapT = THREE.RepeatWrapping;
const CODE_COLS = Array.from({ length: 16 }, (_, i) => ({ y: R(i) * 512, sp: 60 + R(i + 3) * 140 }));
function codeUpd(t) { const x = CODE.userData.x; x.fillStyle = 'rgba(0,10,4,1)'; x.fillRect(0, 0, 256, 512); x.font = '900 16px monospace';
  CODE_COLS.forEach((c, i) => { const head = (c.y + t * c.sp) % 600; for (let j = 0; j < 22; j++) { const y = head - j * 18; if (y < -20 || y > 530) continue; const ch = '01▢▣◧◨10110▤'[Math.floor(R(i * 31 + j + Math.floor(t * 8)) * 12)]; x.fillStyle = j === 0 ? '#d8ffe0' : `rgba(40,255,120,${1 - j / 22})`; x.fillText(ch, i * 16 + 2, y); } }); CODE.needsUpdate = true; }
const codeMat = new THREE.MeshBasicMaterial({ map: CODE });
function swapMat(group, on) { group.traverse(m => { if (!m.isMesh) return; if (on) { if (!m.userData.orig) m.userData.orig = m.material; m.material = codeMat; } else if (m.userData.orig) m.material = m.userData.orig; }); }
const wireMat = new THREE.MeshBasicMaterial({ color: 0x2bff7a, wireframe: true, transparent: true, opacity: .85 });
function bird(col = '#3a3a48') { const g = new THREE.Group(); scene.add(g); const m = smat(col), bk = smat('#ffb02e');
  const b = rbox(.9, .5, .5, m, .2); g.add(b); const h = rbox(.45, .42, .42, m, .18); h.position.set(.55, .2, 0); g.add(h); const beak = rbox(.25, .1, .14, bk, .04); beak.position.set(.85, .18, 0); g.add(beak);
  for (const sz of [-1, 1]) { const e = new THREE.Mesh(new THREE.SphereGeometry(.05, 8, 6), smat('#fff')); e.position.set(.7, .3, sz * .18); g.add(e); }
  const wing = sz => { const p = new THREE.Group(); p.position.set(0, .15, sz * .22); g.add(p); const w = rbox(.6, .06, .8, m, .03); w.position.z = sz * .4; p.add(w); return p; };
  const wl = wing(-1), wr = wing(1); const flap = t => { const a = Math.sin(t * 16) * .8; wl.rotation.x = a; wr.rotation.x = -a; }; return { g, flap }; }
function machineHall(Z = -300) {
  const g = new THREE.Group(); g.position.set(0, 0, Z); scene.add(g);
  const fl = new THREE.Mesh(new THREE.BoxGeometry(160, .2, 160), smat('#0c1016', { roughness: .3, metalness: .6 })); fl.position.y = -.1; fl.receiveShadow = true; g.add(fl);
  const glass = new THREE.MeshStandardMaterial({ color: 0x9ff7ff, transparent: true, opacity: .16, roughness: .05, metalness: .2, depthWrite: false }), frame = smat('#3a4250', { metalness: .7, roughness: .35 }), sleeper = smat('#8a95a8', { roughness: .6 });
  const cubeGeo = rboxGeo(2.6, 4.7, 2.6, .12), frGeo = rboxGeo(2.8, .25, 2.8, .06);
  const pods = [], N = 9; const glowM = new THREE.MeshBasicMaterial({ color: 0x2bff7a });
  const inst = new THREE.InstancedMesh(cubeGeo, glass, 220), base = new THREE.InstancedMesh(frGeo, frame, 440), body = new THREE.InstancedMesh(rboxGeo(.9, 2.2, .6, .25), sleeper, 220), headI = new THREE.InstancedMesh(new THREE.SphereGeometry(.5, 16, 12), sleeper, 220), lamp = new THREE.InstancedMesh(new THREE.BoxGeometry(.5, .08, .5), glowM, 220);
  const M4 = new THREE.Matrix4(); let n = 0;
  for (let r = 0; r < 11; r++) for (let c = -10; c <= 9; c++) { if (n >= 220) break; const x = c * 3.6, z = -r * 4.2 + 6; if (Math.abs(x) < 2.5 && r === 0) continue;
    M4.makeTranslation(x, 2.5, z); inst.setMatrixAt(n, M4); M4.makeTranslation(x, .12, z); base.setMatrixAt(n * 2, M4); M4.makeTranslation(x, 4.9, z); base.setMatrixAt(n * 2 + 1, M4);
    M4.makeTranslation(x, 1.45, z); body.setMatrixAt(n, M4); M4.makeTranslation(x, 3.0, z); headI.setMatrixAt(n, M4); M4.makeTranslation(x, 5.05, z); lamp.setMatrixAt(n, M4); n++; }
  [inst, base, body, headI, lamp].forEach(m => { m.count = m === base ? n * 2 : n; g.add(m); }); inst.renderOrder = 2;
  // cables + giant machine core
  const core = new THREE.Mesh(new THREE.CylinderGeometry(6, 8, 60, 32), smat('#1a2230', { metalness: .8, roughness: .3, emissive: 0x0a3a1a, emissiveIntensity: .6 })); core.position.set(0, 30, -60); g.add(core);
  for (let i = 0; i < 26; i++) { const cb = new THREE.Mesh(new THREE.CylinderGeometry(.12, .12, 40, 6), smat('#151a22')); cb.position.set(-40 + i * 3.2, 22, -30 + R(i) * 10); cb.rotation.z = (R(i + 2) - .5) * .5; g.add(cb); }
  const ringT = []; for (let i = 0; i < 5; i++) { const r = new THREE.Mesh(new THREE.TorusGeometry(8.5, .25, 8, 48), new THREE.MeshBasicMaterial({ color: 0x2bff7a })); r.rotation.x = Math.PI / 2; r.position.set(0, 8 + i * 10, -60); g.add(r); ringT.push(r); }
  // hero pod (empty slot at x=0,z=6 for Zane)
  const hp = new THREE.Mesh(cubeGeo, glass.clone()); hp.position.set(0, 2.5, 6); g.add(hp); const hb = new THREE.Mesh(frGeo, frame); hb.position.set(0, .12, 6); g.add(hb);
  const mist = glowSprite('rgba(60,255,140,.35)'); mist.scale.set(60, 14, 1); mist.position.set(0, 2, -20); g.add(mist);
  return { g, Z, heroPod: hp, rings: ringT };
}
function pixelBurst(n = 90, cols = ['#ffffff', '#ff3030', '#2bff7a']) { const arr = []; for (let i = 0; i < n; i++) { const b = new THREE.Mesh(BOX, new THREE.MeshBasicMaterial({ color: cols[i % cols.length] })); b.scale.setScalar(.15 + R(i) * .25); b.visible = false; scene.add(b); arr.push(b); } return arr; }
function burstAt(arr, c, k, spread = 1) { arr.forEach((b, i) => { const d = k - R(i * 3) * .3; if (d < 0 || d > 2.2) { b.visible = false; return; } b.visible = true; const a = R(i) * 6.28, e = (R(i + 5) - .3) * 1.6, sp = (3 + R(i + 2) * 7) * spread;
  b.position.set(c.x + Math.cos(a) * Math.cos(e) * sp * d, c.y + Math.sin(e) * sp * d + (R(i + 8) - .5) * 4, c.z + Math.sin(a) * Math.cos(e) * sp * d); b.rotation.set(d * 4 + i, d * 3, 0); b.scale.setScalar((.15 + R(i) * .25) * (1 - d / 2.4)); }); }
