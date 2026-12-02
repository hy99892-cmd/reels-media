// world.js — "Cubeville" blocky 3D series engine (three.js r15x). Reusable across episodes.
// Exposes: W3 {renderer, scene, camera}, buildCity(), blocky(opts) characters, clockTower, fountain, gears room, glowCube, particles,
// setTime(mode 'day'|'sunset'|'night'), camAt(pos, look, fov), and render3d(). The 2D caption canvas (#c, lib.js) is composited on top.
const C3 = document.getElementById('g3');
const renderer = new THREE.WebGLRenderer({ canvas: C3, antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(1080, 1920, false);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(50, 1080 / 1920, 0.1, 400);
const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const cl3 = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ez = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
function R(n) { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

// ---------- pixel textures (voxel look) ----------
function pixTex(base, vary = 18, size = 16, seed = 1, draw) {
  const cv = document.createElement('canvas'); cv.width = cv.height = size; const x = cv.getContext('2d');
  const c = new THREE.Color(base);
  for (let i = 0; i < size; i++) for (let j = 0; j < size; j++) {
    const v = (R(seed * 97 + i * 31 + j * 7) - .5) * vary / 255;
    x.fillStyle = `rgb(${Math.round(cl3(c.r + v) * 255)},${Math.round(cl3(c.g + v) * 255)},${Math.round(cl3(c.b + v) * 255)})`; x.fillRect(i, j, 1, 1);
  }
  if (draw) draw(x, size);
  const t = new THREE.CanvasTexture(cv); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter; t.colorSpace = THREE.SRGBColorSpace; return t;
}
const MAT = {};
function mat(key, base, opts = {}) {
  if (MAT[key]) return MAT[key];
  const m = new THREE.MeshStandardMaterial({ map: pixTex(base, opts.vary ?? 20, 16, key.length * 13 + (opts.seed || 0), opts.draw), roughness: .9, metalness: 0, ...(opts.std || {}) });
  MAT[key] = m; return m;
}
const BOX = new THREE.BoxGeometry(1, 1, 1);
function block(w, h, d, m, x, y, z, parent = scene) {
  const b = new THREE.Mesh(BOX, m); b.scale.set(w, h, d); b.position.set(x, y + h / 2, z); b.castShadow = b.receiveShadow = true; parent.add(b); return b;
}

// ---------- lights / sky ----------
const hemi = new THREE.HemisphereLight(0xcfe6ff, 0x55704a, .9); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xfff1d6, 2.2); sun.position.set(30, 50, 25); sun.castShadow = true;
sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -45, right: 45, top: 45, bottom: -45, near: 1, far: 160 }); scene.add(sun);
const skyCv = document.createElement('canvas'); skyCv.width = 4; skyCv.height = 256; const skyX = skyCv.getContext('2d');
const skyTex = new THREE.CanvasTexture(skyCv); skyTex.colorSpace = THREE.SRGBColorSpace; scene.background = skyTex;
function paintSky(top, mid, bot) { const g2 = skyX.createLinearGradient(0, 0, 0, 256); g2.addColorStop(0, top); g2.addColorStop(.6, mid); g2.addColorStop(1, bot); skyX.fillStyle = g2; skyX.fillRect(0, 0, 4, 256); skyTex.needsUpdate = true; }
const starGeo = new THREE.BufferGeometry(); { const p = []; for (let i = 0; i < 700; i++) { const a = R(i) * 6.28, e = .15 + R(i + 9) * 1.2, r = 180; p.push(Math.cos(a) * Math.cos(e) * r, Math.sin(e) * r, Math.sin(a) * Math.cos(e) * r); } starGeo.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); }
const starPts = new THREE.Points(starGeo, new THREE.PointsMaterial({ color: 0xffffff, size: 1.3, sizeAttenuation: false, transparent: true, opacity: 0 })); scene.add(starPts);
const moon = new THREE.Mesh(new THREE.BoxGeometry(8, 8, 1), new THREE.MeshBasicMaterial({ color: 0xf2f4ff })); moon.position.set(-60, 90, -150); moon.lookAt(0, 0, 0); scene.add(moon);
const WINDOWS = [];
function setTime(mode, k = 1) {
  const P = {
    day: { sky: ['#3d9bff', '#8fd0ff', '#e8f6ff'], hemi: [0xe6f3ff, 0x7fa86a, 1.6], sun: [0xfff1d6, 3.0, V3(30, 50, 25)], win: 0, stars: 0, moon: 0, exp: 1.25 },
    sunset: { sky: ['#3b3f9a', '#f0709a', '#ffc27a'], hemi: [0xffd2b8, 0x6a5a7a, 1.5], sun: [0xffa86a, 3.0, V3(-40, 25, 30)], win: .6, stars: .2, moon: 0, exp: 1.25 },
    night: { sky: ['#060a24', '#16245e', '#2f3f8f'], hemi: [0x9fb0ff, 0x3a3f66, 1.25], sun: [0xbfd0ff, 1.6, V3(-20, 60, 40)], win: 1.4, stars: 1, moon: 1, exp: 1.35 },
  }[mode];
  paintSky(...P.sky); hemi.color.set(P.hemi[0]); hemi.groundColor.set(P.hemi[1]); hemi.intensity = P.hemi[2];
  sun.color.set(P.sun[0]); sun.intensity = P.sun[1]; sun.position.copy(P.sun[2]);
  WINDOWS.forEach(m => m.emissiveIntensity = P.win * (.7 + .6 * R(m.id)));
  starPts.material.opacity = P.stars; moon.visible = P.moon > 0; renderer.toneMappingExposure = P.exp;
}

// ---------- city ----------
const PAL = ['#e8604c', '#f2b134', '#4cb5ae', '#7a6fd6', '#f08fb2', '#6cc46a', '#f6e7c8', '#5aa0e8'];
const CITY = { tower: null, clockFace: null, clockCtx: null, fountain: null, fountainLid: null };
function windowMat(i) { const m = new THREE.MeshStandardMaterial({ color: 0x2a3550, emissive: 0xffc76a, emissiveIntensity: 0, roughness: .4 }); WINDOWS.push(m); return m; }
function house(x, z, w, d, h, col, roof, rot = 0) {
  const g = new THREE.Group(); g.position.set(x, 0, z); g.rotation.y = rot; scene.add(g);
  block(w, h, d, mat('wall' + col, col), 0, 0, 0, g);
  const rm = mat('roof' + roof, roof, { vary: 30 });
  for (let i = 0; i < 3; i++) block(w + .6 - i * (w / 3), .6, d + .6 - i * (d / 3), rm, 0, h + i * .6, 0, g);
  const wm = windowMat(x * 3 + z);
  for (let fl = 0; fl < Math.floor(h / 2.2); fl++) for (let c = 0; c < Math.max(1, Math.floor(w / 2)); c++) {
    const wx = -w / 2 + 1 + c * 2 + (w % 2 ? .0 : .5) - (Math.floor(w / 2) - 1) * 0; if (wx > w / 2 - .6) continue;
    const win = new THREE.Mesh(BOX, wm); win.scale.set(.8, .9, .1); win.position.set(wx, 1.2 + fl * 2.2, d / 2 + .02); g.add(win);
  }
  const door = new THREE.Mesh(BOX, mat('door', '#6b4426')); door.scale.set(1, 1.8, .1); door.position.set(0, .9, d / 2 + .03); g.add(door);
  return g;
}
function drawClock(h, m, glow = 0) {
  const x = CITY.clockCtx, S = 256; x.fillStyle = '#f4ead2'; x.fillRect(0, 0, S, S); x.strokeStyle = '#3a2a1a'; x.lineWidth = 12; x.strokeRect(6, 6, S - 12, S - 12);
  x.fillStyle = '#3a2a1a'; for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2; x.fillRect(S / 2 + Math.sin(a) * 100 - 6, S / 2 - Math.cos(a) * 100 - 6, 12, 12); }
  const hand = (ang, len, w) => { x.save(); x.translate(S / 2, S / 2); x.rotate(ang); x.fillRect(-w / 2, -len, w, len); x.restore(); };
  hand((h % 12 + m / 60) / 12 * Math.PI * 2, 62, 14); hand(m / 60 * Math.PI * 2, 92, 9);
  if (glow > 0) { x.fillStyle = `rgba(120,255,220,${.35 * glow})`; x.fillRect(0, 0, S, S); }
  CITY.clockFace.material.map.needsUpdate = true;
}
function buildCity() {
  // ground: grass + stone plaza
  const grass = mat('grass', '#5fae4a', { vary: 34 }), stone = mat('stone', '#a7a39a', { vary: 26, draw: (x, s) => { x.fillStyle = 'rgba(0,0,0,.18)'; x.fillRect(0, s - 1, s, 1); x.fillRect(s - 1, 0, 1, s); } });
  const gm = new THREE.Mesh(new THREE.BoxGeometry(160, 1, 160), grass); gm.position.y = -.5; gm.receiveShadow = true; grass.map.wrapS = grass.map.wrapT = THREE.RepeatWrapping; grass.map.repeat.set(80, 80); scene.add(gm);
  const pm = new THREE.Mesh(new THREE.BoxGeometry(34, .1, 34), stone); pm.position.y = .03; pm.receiveShadow = true; stone.map.wrapS = stone.map.wrapT = THREE.RepeatWrapping; stone.map.repeat.set(17, 17); scene.add(pm);
  // clock tower (north side of plaza)
  const tw = new THREE.Group(); tw.position.set(0, 0, -12); scene.add(tw); CITY.tower = tw;
  const brick = mat('brick', '#b8794e', { vary: 30, draw: (x, s) => { x.fillStyle = 'rgba(60,30,10,.35)'; for (let r = 0; r < s; r += 4) { x.fillRect(0, r, s, 1); for (let c = (r / 4 % 2) * 4; c < s; c += 8) x.fillRect(c, r, 1, 4); } } });
  block(6, 20, 6, brick, 0, 0, 0, tw); block(7, .8, 7, mat('trim', '#e8d9b5'), 0, 20, 0, tw);
  block(5, 4, 5, brick, 0, 20.8, 0, tw);
  for (let i = 0; i < 4; i++) block(5 - i * 1.2, 1.2, 5 - i * 1.2, mat('roofT', '#3e5f9e', { vary: 30 }), 0, 24.8 + i * 1.2, 0, tw);
  const cv = document.createElement('canvas'); cv.width = cv.height = 256; CITY.clockCtx = cv.getContext('2d');
  const ctex = new THREE.CanvasTexture(cv); ctex.colorSpace = THREE.SRGBColorSpace; ctex.magFilter = THREE.NearestFilter;
  CITY.clockFace = new THREE.Mesh(new THREE.PlaneGeometry(4.2, 4.2), new THREE.MeshStandardMaterial({ map: ctex, emissive: 0xffffff, emissiveMap: ctex, emissiveIntensity: .25 }));
  CITY.clockFace.position.set(0, 16, 3.06); tw.add(CITY.clockFace); drawClock(11, 59);
  const door = new THREE.Mesh(BOX, mat('door', '#6b4426')); door.scale.set(2, 3.2, .2); door.position.set(0, 1.6, 3.02); tw.add(door);
  // fountain (center)
  const fg = new THREE.Group(); scene.add(fg); CITY.fountain = fg; const fs = mat('fstone', '#cfc8b8', { vary: 22 });
  block(7, .9, 7, fs, 0, 0, 0, fg); const water = new THREE.Mesh(new THREE.BoxGeometry(5.8, .2, 5.8), new THREE.MeshStandardMaterial({ color: 0x4fb6e8, emissive: 0x1a6aa0, emissiveIntensity: .35, roughness: .15, transparent: true, opacity: .9 }));
  water.position.y = .85; fg.add(water); block(1.4, 2.2, 1.4, fs, 0, .9, 0, fg); block(2.6, .5, 2.6, fs, 0, 3.1, 0, fg);
  CITY.fountainLid = fg;
  // houses around the plaza + streets beyond
  let k = 0; const ring = [[-14, -6], [-14, 3], [-14, 11], [14, -6], [14, 3], [14, 11], [-7, 16], [7, 16], [-9, -14], [9, -14]];
  ring.forEach(([x, z]) => { const side = Math.abs(x) > 12 ? (x > 0 ? -Math.PI / 2 : Math.PI / 2) : (z > 0 ? Math.PI : 0);
    house(x, z, 6, 6, 4 + Math.round(R(k) * 3) * 2.2, PAL[k % PAL.length], ['#9e3b2e', '#3e5f9e', '#5b3d7a', '#2f6b4f'][k % 4], side); k++; });
  for (let i = 0; i < 26; i++) { const a = R(i * 3) * 6.28, r = 26 + R(i * 5) * 24; house(Math.cos(a) * r, Math.sin(a) * r - 10, 5 + Math.round(R(i) * 3), 5, 4 + Math.round(R(i + 4) * 4) * 2.2, PAL[(i + 3) % PAL.length], ['#9e3b2e', '#3e5f9e', '#5b3d7a'][i % 3], -a); }
  // lamp posts
  [[-8, -4], [8, -4], [-8, 8], [8, 8]].forEach(([x, z]) => { block(.3, 3.4, .3, mat('iron', '#2b2b33'), x, 0, z); const lm = windowMat(x * 7 + z); const l = new THREE.Mesh(BOX, lm); l.scale.set(.7, .7, .7); l.position.set(x, 3.7, z); scene.add(l); });
  // blocky trees
  for (let i = 0; i < 14; i++) { const a = R(i * 7 + 1) * 6.28, r = 20 + R(i * 11) * 8; const x = Math.cos(a) * r, z = Math.sin(a) * r;
    block(.8, 2.4, .8, mat('trunk', '#7a5230'), x, 0, z); block(3, 2.6, 3, mat('leaf', '#3f9a45', { vary: 40 }), x, 2.4, z); block(2, 1.4, 2, mat('leaf', '#3f9a45'), x, 5, z); }
}

// ---------- blocky characters ----------
function faceTex(skin, mood = 'neutral', hair = '#3b2614', eyesCol = '#1b1b1b') {
  const cv = document.createElement('canvas'); cv.width = cv.height = 16; const x = cv.getContext('2d');
  x.fillStyle = skin; x.fillRect(0, 0, 16, 16); x.fillStyle = hair; x.fillRect(0, 0, 16, 4); x.fillRect(0, 4, 2, 3); x.fillRect(14, 4, 2, 3);
  const ey = mood === 'scared' || mood === 'wow' ? 6 : 7;
  x.fillStyle = '#fff'; x.fillRect(3, ey, 3, mood === 'wow' || mood === 'scared' ? 3 : 2); x.fillRect(10, ey, 3, mood === 'wow' || mood === 'scared' ? 3 : 2);
  x.fillStyle = eyesCol; x.fillRect(4, ey, 2, 2); x.fillRect(11, ey, 2, 2);
  x.fillStyle = 'rgba(0,0,0,.55)';
  if (mood === 'angry' || mood === 'determined') { x.fillRect(3, ey - 2, 3, 1); x.fillRect(5, ey - 1, 1, 1); x.fillRect(10, ey - 1, 1, 1); x.fillRect(10, ey - 2, 3, 1); }
  else if (mood === 'sad') { x.fillRect(3, ey - 1, 1, 1); x.fillRect(4, ey - 2, 2, 1); x.fillRect(12, ey - 1, 1, 1); x.fillRect(10, ey - 2, 2, 1); }
  else { x.fillRect(3, ey - 2, 3, 1); x.fillRect(10, ey - 2, 3, 1); }
  x.fillStyle = '#7a3b2e';
  if (mood === 'happy') { x.fillRect(5, 11, 6, 1); x.fillRect(4, 10, 1, 1); x.fillRect(11, 10, 1, 1); }
  else if (mood === 'sad') { x.fillRect(5, 11, 6, 1); x.fillRect(4, 12, 1, 1); x.fillRect(11, 12, 1, 1); }
  else if (mood === 'wow' || mood === 'scared') { x.fillRect(6, 10, 4, 3); }
  else if (mood === 'blank') { x.fillStyle = 'rgba(0,0,0,.25)'; x.fillRect(5, 11, 6, 1); }
  else x.fillRect(5, 11, 6, 1);
  const t = new THREE.CanvasTexture(cv); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter; t.colorSpace = THREE.SRGBColorSpace; return t;
}
function blocky({ shirt = '#3d7bd9', pants = '#2b3a55', skin = '#f1c49a', hair = '#3b2614', hat = null, scale = 1 } = {}) {
  const g = new THREE.Group(); g.scale.setScalar(scale); scene.add(g);
  const M = c => new THREE.MeshStandardMaterial({ map: pixTex(c, 16, 8, c.length + 3), roughness: .85 });
  const part = (w, h, d, m, px, py, pz) => { const piv = new THREE.Group(); piv.position.set(px, py, pz); const b = new THREE.Mesh(BOX, m); b.scale.set(w, h, d); b.position.y = -h / 2; b.castShadow = true; piv.add(b); g.add(piv); return piv; };
  const legL = part(.45, 1.1, .45, M(pants), -.24, 1.1, 0), legR = part(.45, 1.1, .45, M(pants), .24, 1.1, 0);
  const torso = new THREE.Mesh(BOX, M(shirt)); torso.scale.set(1, 1.2, .55); torso.position.y = 1.7; torso.castShadow = true; g.add(torso);
  const armL = part(.4, 1.1, .4, M(shirt), -.72, 2.25, 0), armR = part(.4, 1.1, .4, M(shirt), .72, 2.25, 0);
  [armL, armR].forEach(a => { const h = new THREE.Mesh(BOX, M(skin)); h.scale.set(.38, .3, .38); h.position.y = -1.2; a.add(h); });
  const headG = new THREE.Group(); headG.position.y = 2.3; g.add(headG);
  const skinM = M(skin), hairM = M(hair), faceM = new THREE.MeshStandardMaterial({ map: faceTex(skin), roughness: .8 });
  const head = new THREE.Mesh(BOX, [skinM, skinM, hairM, skinM, faceM, hairM]); head.scale.set(.9, .9, .9); head.position.y = .45; head.castShadow = true; headG.add(head);
  if (hat) { const h1 = new THREE.Mesh(BOX, M(hat)); h1.scale.set(1.0, .25, 1.0); h1.position.y = .95; headG.add(h1); const h2 = new THREE.Mesh(BOX, M(hat)); h2.scale.set(.7, .4, .7); h2.position.y = 1.2; headG.add(h2); }
  const ch = { g, legL, legR, armL, armR, headG, faceM, skin, hair, mood: 'neutral' };
  ch.setMood = m => { if (m !== ch.mood) { ch.mood = m; ch.faceM.map = faceTex(skin, m, hair); ch.faceM.needsUpdate = true; } };
  return ch;
}
// pose(ch, action, t): walk | run | idle | climb | dig | reach | point | cheer | frozen
function pose(ch, action, t, amt = 1) {
  const s = Math.sin(t * (action === 'run' ? 14 : 8));
  ch.legL.rotation.x = ch.legR.rotation.x = ch.armL.rotation.x = ch.armR.rotation.x = 0; ch.armL.rotation.z = ch.armR.rotation.z = 0; ch.headG.rotation.set(0, 0, 0);
  if (action === 'walk' || action === 'run') { const a = (action === 'run' ? .9 : .55) * amt; ch.legL.rotation.x = s * a; ch.legR.rotation.x = -s * a; ch.armL.rotation.x = -s * a; ch.armR.rotation.x = s * a; }
  else if (action === 'idle') { ch.headG.rotation.y = Math.sin(t * .8) * .12; ch.armL.rotation.z = -.05; ch.armR.rotation.z = .05; }
  else if (action === 'climb') { ch.armL.rotation.x = -2.6 + s * .4; ch.armR.rotation.x = -2.6 - s * .4; ch.legL.rotation.x = -.6 + s * .5; ch.legR.rotation.x = -.6 - s * .5; }
  else if (action === 'dig') { const d = Math.max(0, Math.sin(t * 7)); ch.armL.rotation.x = ch.armR.rotation.x = -1.8 + d * 1.6; ch.headG.rotation.x = .3; }
  else if (action === 'reach') { ch.armR.rotation.x = -2.2; ch.armL.rotation.x = -.3; ch.headG.rotation.x = -.25; }
  else if (action === 'hold') { ch.armL.rotation.x = ch.armR.rotation.x = -1.4; ch.armL.rotation.z = .25; ch.armR.rotation.z = -.25; }
  else if (action === 'point') { ch.armR.rotation.x = -1.6; }
  else if (action === 'cheer') { ch.armL.rotation.z = -2.6 + s * .2; ch.armR.rotation.z = 2.6 - s * .2; }
  else if (action === 'lookup') { ch.headG.rotation.x = -.5; }
}
function place(ch, x, z, rotY = 0, y = 0) { ch.g.position.set(x, y, z); ch.g.rotation.y = rotY; }

// ---------- props / fx ----------
function glowSprite(color = '#7fffe0') {
  const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d'); const gr = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.25, color); gr.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128);
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(cv), blending: THREE.AdditiveBlending, transparent: true, depthWrite: false })); return s;
}
function glowCube(color = 0x6fffd8) {
  const g = new THREE.Group(); scene.add(g);
  const m = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: 2.2, map: pixTex('#6fffd8', 60, 8, 5) }));
  g.add(m); const sp = glowSprite('rgba(110,255,215,.8)'); sp.scale.set(6, 6, 1); g.add(sp); const pl = new THREE.PointLight(color, 30, 18, 1.6); g.add(pl);
  return { g, m, sp, pl };
}
function gearMesh(r, teeth, col) {
  const g = new THREE.Group(); const m = mat('gear' + col, col, { vary: 25, std: { metalness: .4, roughness: .5 } });
  const disc = new THREE.Mesh(new THREE.CylinderGeometry(r, r, .5, 8), m); disc.rotation.x = Math.PI / 2; g.add(disc);
  for (let i = 0; i < teeth; i++) { const a = i / teeth * Math.PI * 2; const t = new THREE.Mesh(BOX, m); t.scale.set(.45, .55, .5); t.position.set(Math.cos(a) * (r + .2), Math.sin(a) * (r + .2), 0); t.rotation.z = a; g.add(t); }
  return g;
}
function clockRoom() { // a separate interior set placed far away (x=200)
  const g = new THREE.Group(); g.position.set(200, 0, 0); scene.add(g);
  const rep = (m, rx, ry) => { const mm = m.clone(); mm.map = m.map.clone(); mm.map.wrapS = mm.map.wrapT = THREE.RepeatWrapping; mm.map.repeat.set(rx, ry); mm.map.needsUpdate = true; return mm; };
  const brickB = rep(MAT['brick'] || mat('brick', '#b8794e'), 8, 7), brickS = rep(MAT['brick'] || mat('brick', '#b8794e'), 8, 7), plank = rep(mat('plank', '#7a5230', { vary: 30 }), 8, 8);
  block(16, .5, 16, plank, 0, 0, 0, g);
  block(16, 14, .5, brickB, 0, 0, -6, g); block(.5, 14, 16, brickS, -8, 0, 0, g); block(.5, 14, 16, brickS, 8, 0, 0, g);
  const gears = [];[[-4.6, 8.4, -5.4, 2.2, 12, '#d0a24a'], [4.6, 9.2, -5.4, 1.6, 9, '#a8a8b8'], [4.8, 3.2, -5.4, 1.8, 10, '#d0a24a'], [-4.8, 2.6, -5.4, 1.3, 7, '#a8a8b8']].forEach(([x, y, z, r, n, c]) => { const gm = gearMesh(r, n, c); gm.position.set(x, y, z); g.add(gm); gears.push(gm); });
  // the empty cube slot (dark hole in a frame)
  block(2.4, 2.4, .6, mat('trim', '#e8d9b5'), 0, 3.0, -5.3, g); const hole = new THREE.Mesh(BOX, new THREE.MeshBasicMaterial({ color: 0x050505 })); hole.scale.set(1.2, 1.2, .2); hole.position.set(0, 4.2, -4.95); g.add(hole);
  const lamp = new THREE.PointLight(0xffc77a, 120, 40, 1.4); const amb = new THREE.PointLight(0x9fb0ff, 40, 40, 1.4); amb.position.set(0, 6, 8); g.add(amb); lamp.position.set(0, 10, 2); g.add(lamp);
  return { g, gears, hole };
}
// dirt blocks popping out
function makeDebris(n = 24) {
  const arr = []; const m = mat('dirt', '#7a5a36', { vary: 40 }); for (let i = 0; i < n; i++) { const b = new THREE.Mesh(BOX, m); b.scale.setScalar(.35 + R(i) * .25); b.visible = false; b.castShadow = true; scene.add(b); arr.push(b); } return arr;
}
function debrisAt(arr, x, y, z, k) { arr.forEach((b, i) => { const d = k - R(i * 3) * .8; if (d < 0 || d > 1.6) { b.visible = false; return; } b.visible = true; const vx = (R(i) - .5) * 6, vz = (R(i + 7) - .5) * 6, vy = 6 + R(i + 2) * 5; b.position.set(x + vx * d, y + vy * d - 9.8 * d * d, z + vz * d); b.rotation.set(d * 5 + i, d * 3, 0); if (b.position.y < .2) b.position.y = .2; }); }

function camAt(pos, look, fov = 50, roll = 0) { camera.fov = fov; camera.updateProjectionMatrix(); camera.position.copy(pos); camera.lookAt(look); camera.rotation.z += roll; }
function render3d() { renderer.render(scene, camera); }
window.W3 = { renderer, scene, camera };
