// world3.js — Cubeville v4 "big town" look: real streets, sidewalks, detailed storefronts, trees, cars, props, physical sky,
// soft shadows + post-processing (GTAO ambient occlusion, depth of field, bloom, ACES output). Needs three_post.js, world.js, avatar.js, world2.js.
// Scale: characters ~4.2 units tall, one building floor = 4.2 units.
const P3 = window.POST;
// speed profile (software GL): render 720x1280, upscale on the 2D canvas; AO/DOF opt-in per shot; point lights only when lit
const RW = 720, RH = 1280; renderer.setSize(RW, RH, false);
renderer.shadowMap.type = THREE.PCFShadowMap; sun.shadow.mapSize.set(1024, 1024);
const sc3 = sun.shadow.camera; sc3.left = -32; sc3.right = 32; sc3.top = 32; sc3.bottom = -32; sc3.far = 260; sun.shadow.bias = -.0004; sun.shadow.normalBias = .03; sun.shadow.radius = 4;
// ---------- post chain ----------
const composer = new P3.EffectComposer(renderer, new THREE.WebGLRenderTarget(RW, RH, { samples: 2, type: THREE.HalfFloatType })); composer.setSize(RW, RH);
const rpass = new P3.RenderPass(scene, camera); composer.addPass(rpass);
const gtao = new P3.GTAOPass(scene, camera, RW, RH); gtao.output = P3.GTAOPass.OUTPUT.Default; gtao.blendIntensity = .9;
gtao.updateGtaoMaterial({ radius: 1.4, distanceExponent: 1.6, thickness: 2, scale: 1.2, samples: 8 }); gtao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 5, rings: 2, samples: 8 }); composer.addPass(gtao);
const bokeh = new P3.BokehPass(scene, camera, { focus: 10, aperture: .0006, maxblur: .006 }); composer.addPass(bokeh);
const bloom3 = new P3.UnrealBloomPass(new THREE.Vector2(360, 640), .22, .45, .92); composer.addPass(bloom3);
composer.addPass(new P3.OutputPass()); gtao.setSize(360, 640);
let DOF = { on: false, focus: 10 }, AO = { on: false };
function render3d() { bokeh.enabled = DOF.on; gtao.enabled = AO.on; bokeh.uniforms.focus.value = DOF.focus; PL.forEach(p => p.visible = p.intensity > 0);
  // shadow box follows the camera target so a small map stays sharp
  const tg = camera.userData.tgt; if (tg) { sun.target.position.set(tg.x, 0, tg.z); const d = sun.position.clone().sub(sun.target.position).normalize(); sun.position.copy(sun.target.position).addScaledVector(d, 120); sun.target.updateMatrixWorld(); }
  composer.render(); }
// draw the 3D frame onto the 1080x1920 2D canvas (smooth upscale)
function blit3d() { g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, W, H); g.imageSmoothingQuality = 'high'; g.drawImage(C3, 0, 0, RW, RH, 0, 0, W, H); }
function focusOn(p) { DOF.focus = camera.position.distanceTo(p); }
// ---------- materials / textures ----------
function noiseTex(base, dots, n = 900, s = 256, rep = 8) { const t = cvTex(s, s, (x, w, h) => { x.fillStyle = base; x.fillRect(0, 0, w, h); for (let i = 0; i < n; i++) { x.fillStyle = dots[i % dots.length]; x.globalAlpha = .25 + R(i) * .35; x.fillRect(R(i * 3) * w, R(i * 7) * h, 1 + R(i) * 3, 1 + R(i + 1) * 3); } }); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep, rep); return t; }
const M3 = {
  grass: smat('#fff', { map: noiseTex('#5fae4a', ['#4c9a3c', '#73c25a', '#3f8a32', '#86d26a'], 2600, 256, 40), roughness: .95 }),
  asphalt: smat('#fff', { map: noiseTex('#3a3d44', ['#2e3036', '#4a4d55', '#55585f'], 3000, 256, 30), roughness: .85 }),
  walk: smat('#fff', { map: cvTex(128, 128, (x, w, h) => { x.fillStyle = '#c9c3b8'; x.fillRect(0, 0, w, h); x.strokeStyle = 'rgba(0,0,0,.18)'; x.lineWidth = 3; for (let i = 0; i <= 2; i++) { x.beginPath(); x.moveTo(i * 64, 0); x.lineTo(i * 64, h); x.moveTo(0, i * 64); x.lineTo(w, i * 64); x.stroke(); } }), roughness: .9 }),
  curb: smat('#9a958c', { roughness: .8 }), white: smat('#f4f4f0', { roughness: .6 }), yellow: smat('#f2c230', { roughness: .6 }),
  glass: new THREE.MeshStandardMaterial({ color: 0x8fb8d8, metalness: .6, roughness: .08, envMapIntensity: 1.2 }), frame: smat('#f2efe8', { roughness: .5 }), dark: smat('#2a2c33', { roughness: .6 }), metal: smat('#5a5f69', { metalness: .7, roughness: .35 }),
  bark: smat('#6b4a2e', { roughness: .9 }), wood: smat('#a8743e', { roughness: .8 })
};
M3.walk.map.wrapS = M3.walk.map.wrapT = THREE.RepeatWrapping;
// ---------- town ----------
const TOWN = { cars: [], walkers: [], trees: [], g: new THREE.Group() }; scene.add(TOWN.g);
function add3(m, x, y, z, ry = 0, parent = TOWN.g) { m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = true; m.receiveShadow = true; parent.add(m); return m; }
function plane3(w, d, mat, x, y, z, rep) { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), mat.clone ? mat : mat); m.rotation.x = -Math.PI / 2; m.position.set(x, y, z); m.receiveShadow = true; TOWN.g.add(m); if (rep && mat.map) { m.material = mat.clone(); m.material.map = mat.map.clone(); m.material.map.needsUpdate = true; m.material.map.repeat.set(rep[0], rep[1]); } return m; }
function tree3(x, z, s = 1, kind = 0) { const g = new THREE.Group(); add3(g, x, 0, z); const tr = new THREE.Mesh(new THREE.CylinderGeometry(.24 * s, .38 * s, 6.4 * s, 10), M3.bark); tr.position.y = 3.2 * s; tr.castShadow = true; g.add(tr);
  const greens = ['#4f9a3a', '#5fae44', '#3f8a32', '#6cbc4e']; for (let i = 0; i < 6; i++) { const c = new THREE.Mesh(new THREE.IcosahedronGeometry((1.5 + R(i + x) * .9) * s, 1), smat(greens[(i + kind) % 4], { roughness: .85, flatShading: true })); c.position.set((R(i * 3 + z) - .5) * 2.2 * s, (6.4 + R(i + 9) * 2.0) * s, (R(i * 5 + x) - .5) * 2.6 * s); c.castShadow = true; c.receiveShadow = true; g.add(c); }
  TOWN.trees.push(g); return g; }
function lamp3(x, z, ry = 0) { const g = new THREE.Group(); add3(g, x, 0, z, ry); const p = new THREE.Mesh(new THREE.CylinderGeometry(.1, .14, 6.4, 10), M3.dark); p.position.y = 3.2; p.castShadow = true; g.add(p);
  const arm = rbox(1.4, .14, .14, M3.dark, .05); arm.position.set(.6, 6.3, 0); g.add(arm); const hd = rbox(.6, .25, .45, M3.dark, .08); hd.position.set(1.2, 6.2, 0); g.add(hd); const bulb = new THREE.Mesh(new THREE.SphereGeometry(.16, 10, 8), new THREE.MeshStandardMaterial({ color: 0xfff2c8, emissive: 0xffd890, emissiveIntensity: 1.5 })); bulb.position.set(1.2, 6.02, 0); g.add(bulb); return g; }
function bench3(x, z, ry) { const g = new THREE.Group(); add3(g, x, 0, z, ry); for (let i = 0; i < 3; i++) { const s = rbox(2.4, .12, .32, M3.wood, .04); s.position.set(0, .95, -.32 + i * .34); g.add(s); } const b = rbox(2.4, .5, .1, M3.wood, .04); b.position.set(0, 1.4, -.5); b.rotation.x = -.15; g.add(b); for (const sx of [-1, 1]) { const l = rbox(.12, .95, .9, M3.dark, .03); l.position.set(sx * 1.05, .47, -.1); g.add(l); } return g; }
function planter3(x, z) { const g = new THREE.Group(); add3(g, x, 0, z); const b = rbox(1.6, .8, 1.6, smat('#b98a5a'), .12); b.position.y = .4; g.add(b); for (let i = 0; i < 9; i++) { const f = new THREE.Mesh(new THREE.SphereGeometry(.22, 8, 6), smat(['#ff5c8a', '#ffd24a', '#ff8a3a', '#c07aff'][i % 4])); f.position.set((R(i) - .5) * 1.1, .95 + R(i + 2) * .25, (R(i + 4) - .5) * 1.1); g.add(f); } const bush = new THREE.Mesh(new THREE.IcosahedronGeometry(.75, 1), smat('#4f9a3a', { flatShading: true })); bush.position.y = .95; bush.scale.y = .6; g.add(bush); return g; }
function car3(col, x, z, ry) { const g = new THREE.Group(); add3(g, x, 0, z, ry); const body = rbox(4.4, 1.0, 2.0, smat(col, { metalness: .45, roughness: .25 }), .35); body.position.y = .95; g.add(body); const top = rbox(2.4, .9, 1.8, smat(col, { metalness: .45, roughness: .25 }), .35); top.position.set(-.2, 1.75, 0); g.add(top);
  const gl = rbox(2.2, .7, 1.84, M3.glass, .25); gl.position.set(-.2, 1.78, 0); g.add(gl); for (const [wx, wz] of [[1.4, 1], [1.4, -1], [-1.4, 1], [-1.4, -1]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(.42, .42, .32, 18), M3.dark); w.rotation.x = Math.PI / 2; w.position.set(wx, .42, wz); g.add(w); const hub = new THREE.Mesh(new THREE.CylinderGeometry(.2, .2, .34, 12), M3.metal); hub.rotation.x = Math.PI / 2; hub.position.set(wx, .42, wz); g.add(hub); }
  for (const sz of [-.6, .6]) { const hl = new THREE.Mesh(new THREE.SphereGeometry(.14, 8, 6), new THREE.MeshStandardMaterial({ color: 0xffffff, emissive: 0xfff4d0, emissiveIntensity: 1 })); hl.position.set(2.2, 1.0, sz); g.add(hl); } g.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); TOWN.cars.push(g); return g; }
const SIGNS = ['BAKERY', 'PIZZA', 'BOOKS', 'CAFÉ', 'TOYS', 'FLOWERS', 'ARCADE', 'MARKET', 'BURGERS', 'MUSIC'];
function shop3(x, z, w, floors, col, ry, idx) { const g = new THREE.Group(); add3(g, x, 0, z, ry); const H = floors * 4.2 + .6, d = 9;
  const wall = rbox(w, H, d, smat(col, { roughness: .85 }), .1); wall.position.set(0, H / 2, -d / 2); g.add(wall);
  // ground floor storefront
  const sf = rbox(w - .8, 3.2, .3, M3.glass, .05); sf.position.set(0, 1.9, .02); g.add(sf); const door = rbox(1.6, 3.0, .32, smat('#6b4426', { roughness: .6 }), .05); door.position.set(w / 2 - 1.6, 1.5, .04); g.add(door);
  for (let i = -1; i <= 1; i++) { const mul = rbox(.14, 3.2, .36, M3.frame, .03); mul.position.set(i * (w - 3) / 3 - .6, 1.9, .05); g.add(mul); }
  const aw = new THREE.Mesh(new THREE.BoxGeometry(w - .2, .14, 2.0), new THREE.MeshStandardMaterial({ map: cvTex(128, 32, (c, ww, hh) => { for (let i = 0; i < 8; i++) { c.fillStyle = i % 2 ? '#fff' : ['#e8402e', '#2f6bff', '#2bae66', '#ff8a3a', '#7a4fd6'][idx % 5]; c.fillRect(i * 16, 0, 16, hh); } }), roughness: .8 })); aw.position.set(0, 4.0, 1.0); aw.rotation.x = .28; aw.castShadow = true; g.add(aw);
  const st = cvTex(512, 128, (c, ww, hh) => { c.fillStyle = '#1e2230'; c.beginPath(); c.roundRect(4, 4, ww - 8, hh - 8, 20); c.fill(); c.fillStyle = '#ffe9b0'; c.font = '900 76px Mont, sans-serif'; c.textAlign = 'center'; c.textBaseline = 'middle'; c.fillText(SIGNS[idx % SIGNS.length], ww / 2, hh / 2 + 4); });
  const sign = new THREE.Mesh(new THREE.BoxGeometry(Math.min(w - 1, 6), 1.3, .18), [M3.dark, M3.dark, M3.dark, M3.dark, new THREE.MeshStandardMaterial({ map: st, emissive: 0xffffff, emissiveMap: st, emissiveIntensity: .35 }), M3.dark]); sign.position.set(0, 4.9, .15); g.add(sign);
  // upper floors: windows with frames, sills, some balconies
  for (let f = 1; f < floors; f++) { const y = f * 4.2 + 2.2; const nW = Math.max(2, Math.floor(w / 3.2)); for (let i = 0; i < nW; i++) { const wx = -w / 2 + (i + .5) * w / nW;
      const fr = rbox(1.7, 2.3, .2, M3.frame, .05); fr.position.set(wx, y, .02); g.add(fr); const gl = rbox(1.4, 2.0, .22, M3.glass, .03); gl.position.set(wx, y, .04); g.add(gl); const sill = rbox(2.0, .16, .5, M3.frame, .04); sill.position.set(wx, y - 1.25, .2); g.add(sill);
      if ((f + i + idx) % 4 === 0) { const bal = rbox(2.4, .2, 1.2, M3.frame, .05); bal.position.set(wx, y - 1.3, .6); g.add(bal); const rail = rbox(2.4, .9, .08, M3.dark, .03); rail.position.set(wx, y - .8, 1.2); g.add(rail); }
      if ((f * 3 + i + idx) % 5 === 0) { const pot = new THREE.Mesh(new THREE.SphereGeometry(.3, 8, 6), smat('#ff5c8a')); pot.position.set(wx - .4, y - .95, .4); g.add(pot); } } }
  const cor = rbox(w + .4, .5, d + .4, M3.frame, .08); cor.position.set(0, H, -d / 2); g.add(cor); if (idx % 2) { const ac = rbox(1.4, .9, 1.2, M3.metal, .1); ac.position.set(w / 4, H + .7, -d / 2); g.add(ac); } else { const tank = new THREE.Mesh(new THREE.CylinderGeometry(.9, .9, 1.8, 14), smat('#8a6a4a')); tank.position.set(-w / 4, H + 1.4, -d / 2); g.add(tank); }
  g.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } }); return g; }
function walker3(opts, path, speed, phase) { const ch = avatar(opts); TOWN.walkers.push({ ch, path, speed, phase }); return ch; }
// Layout: main street runs along z (x = 0), sidewalks at |x| 6..10, shops facing the street at |x| = 10.5, cross street along x at z = -40.
function buildTown3() {
  plane3(600, 600, M3.grass, 0, -.02, 0);
  plane3(12, 220, M3.asphalt, 0, .01, -40, [4, 70]); plane3(220, 12, M3.asphalt, 0, .012, -40, [70, 4]);
  for (let z = -140; z < 70; z += 6) { if (Math.abs(z + 40) < 8) continue; const ln = new THREE.Mesh(new THREE.PlaneGeometry(.22, 3), M3.white); ln.rotation.x = -Math.PI / 2; ln.position.set(0, .03, z); TOWN.g.add(ln); }
  for (let i = -5; i <= 5; i++) { const cw = new THREE.Mesh(new THREE.PlaneGeometry(.7, 5), M3.white); cw.rotation.x = -Math.PI / 2; cw.position.set(i * 1.05, .03, -31); TOWN.g.add(cw); }
  for (const sx of [-1, 1]) { const sw = new THREE.Mesh(new THREE.BoxGeometry(4.6, .3, 220), M3.walk); sw.material = M3.walk.clone(); sw.material.map = M3.walk.map.clone(); sw.material.map.repeat.set(2, 100); sw.material.map.needsUpdate = true; sw.position.set(sx * 8.3, .15, -40); sw.receiveShadow = true; TOWN.g.add(sw); const cb = rbox(.3, .32, 220, M3.curb, .05); cb.position.set(sx * 6.05, .16, -40); TOWN.g.add(cb); }
  // shops both sides
  let idx = 0; for (const sx of [-1, 1]) { let z = 40; while (z > -120) { const w = 7 + R(idx) * 4, fl = 2 + Math.floor(R(idx + 7) * 3); if (!(z - w / 2 < -33 && z + w / 2 > -47)) shop3(sx * 10.6, z - w / 2, w, fl, ['#f2d6a8', '#e9a07a', '#9fc6e8', '#c8e0a0', '#f0b8c8', '#d8c0f0', '#f6e08a', '#bfe3d6'][idx % 8], sx > 0 ? -Math.PI / 2 : Math.PI / 2, idx); z -= w + .3; idx++; } }
  // props along the sidewalks
  for (let z = 30; z > -120; z -= 14) { if (Math.abs(z + 40) < 10) continue; lamp3(-6.6, z, 0); lamp3(6.6, z - 7, Math.PI); tree3(-6.9, z - 5, .95, (z / 14) | 0); tree3(6.9, z + 2, .9, 1 + ((z / 14) | 0)); if ((z / 14 | 0) % 2) { bench3(-9.2, z - 9, Math.PI / 2); planter3(9.2, z - 10); } else { planter3(-9.2, z - 9); bench3(9.2, z - 11, -Math.PI / 2); } }
  // parked cars
  ['#e8402e', '#2f6bff', '#f2c230', '#2bae66', '#f4f4f4', '#7a4fd6'].forEach((c, i) => car3(c, (i % 2 ? 4.4 : -4.4), 20 - i * 17, 0));
  // distant hills
  for (let i = 0; i < 12; i++) { const h = new THREE.Mesh(new THREE.SphereGeometry(40 + R(i) * 30, 20, 12), smat(['#7ab86a', '#6aa85a', '#8ac87a'][i % 3], { roughness: 1 })); h.position.set((R(i + 3) - .5) * 400, -20, -200 - R(i + 5) * 100); h.scale.y = .5; TOWN.g.add(h); }
}
// physical sky + environment reflections
const SKY3 = new P3.Sky(); SKY3.scale.setScalar(4000); scene.add(SKY3);
function sky3(elev = 35, az = 160, turb = 4, ray = 1.6) { const u = SKY3.material.uniforms; u.turbidity.value = turb; u.rayleigh.value = ray; u.mieCoefficient.value = .005; u.mieDirectionalG.value = .8; const phi = THREE.MathUtils.degToRad(90 - elev), th = THREE.MathUtils.degToRad(az); const v = new THREE.Vector3().setFromSphericalCoords(1, phi, th); u.sunPosition.value.copy(v); scene.background = null; SKY3.visible = true;
  sun.position.copy(sun.target.position).addScaledVector(v, 120); }
const PM3 = new THREE.PMREMGenerator(renderer); const ENV3 = PM3.fromScene(new P3.RoomEnvironment(), .04).texture;
function look3(mode) { look(mode === 'golden' ? 'sunset' : mode); scene.environment = ENV3; renderer.toneMapping = THREE.ACESFilmicToneMapping; scene.fog = new THREE.Fog(mode === 'storm' ? 0x5a6070 : 0xbfd8ee, 140, 520); scene.environmentIntensity = .45;
  if (mode === 'day') { sky3(34, 150, 2.5, 1.2); hemi.intensity = .55; sun.intensity = 3.6; sun.color.set(0xfff1dc); renderer.toneMappingExposure = .8; scene.fog.color.set(0xc6dcf2); }
  if (mode === 'golden') { sky3(14, 200, 4, 2.0); hemi.intensity = .5; sun.intensity = 3.8; sun.color.set(0xffc48a); renderer.toneMappingExposure = .78; scene.fog.color.set(0xe8c4a4); }
  if (mode === 'storm') { SKY3.visible = false; scene.background = new THREE.Color(0x5a6070); hemi.intensity = 1.0; hemi.color.set(0xa0aac0); sun.intensity = .8; renderer.toneMappingExposure = 1.0; } }
function townUpd(t) { TOWN.walkers.forEach(w => { const L = w.path.length - 1, u = ((t * w.speed + w.phase) % 1 + 1) % 1, f = u * L, i = Math.floor(f), k = f - i; const a = w.path[i], b = w.path[Math.min(L, i + 1)]; const x = lerp(a[0], b[0], k), z = lerp(a[1], b[1], k);
  w.ch.g.visible = true; place(w.ch, x, z, Math.atan2(b[0] - a[0], b[1] - a[1])); pose2(w.ch, 'walk', t * 1.2 + w.phase * 10); w.ch.setMood(blinkMood('happy', t, w.phase * 10)); }); }

// merge all static town meshes by material → a handful of draw calls (huge speed-up on the software renderer)
function mergeStatic(root, skip = []) { root.updateMatrixWorld(true); const groups = new Map(), kill = [];
  root.traverse(m => { if (!m.isMesh || m.isInstancedMesh) return; let p = m; while (p) { if (skip.includes(p)) return; p = p.parent; } const mat = m.material; if (Array.isArray(mat)) return; const key = mat.uuid;
    const geo = m.geometry.index ? m.geometry.toNonIndexed() : m.geometry.clone(); for (const a of Object.keys(geo.attributes)) if (!['position', 'normal', 'uv'].includes(a)) geo.deleteAttribute(a); if (!geo.attributes.uv) return; geo.applyMatrix4(m.matrixWorld);
    if (!groups.has(key)) groups.set(key, { mat, geos: [] }); groups.get(key).geos.push(geo); kill.push(m); });
  kill.forEach(m => m.parent.remove(m)); let n = 0; groups.forEach(({ mat, geos }) => { const merged = P3.BufferGeometryUtils.mergeGeometries(geos, false); if (!merged) return; const mm = new THREE.Mesh(merged, mat); mm.castShadow = true; mm.receiveShadow = true; scene.add(mm); n++; }); return n; }
// hide trees standing between the camera and the subject (keep TOWN.trees out of mergeStatic so they can be toggled)
function clearView(target, r = 2.2) { const a = camera.position, b = target; TOWN.trees.forEach(tr => { const p = tr.position; const dx = b.x - a.x, dz = b.z - a.z, L2 = dx * dx + dz * dz || 1; let u = ((p.x - a.x) * dx + (p.z - a.z) * dz) / L2; u = Math.max(0, Math.min(1, u)); const qx = a.x + u * dx - p.x, qz = a.z + u * dz - p.z; tr.visible = !(u > .02 && u < .98 && qx * qx + qz * qz < r * r); }); }
