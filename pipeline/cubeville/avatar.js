// avatar.js — Cubeville v2 characters: smooth "online-game avatar" look (rounded limbs, cylinder head with a real cartoon face,
// sculpted hair styles, clothes prints, shoes, accessories). Original design (no third-party characters). Needs world.js loaded first.
const GEO = {};
function rboxGeo(w, h, d, r = .08, s = 4) {
  const key = [w, h, d, r, s].join(); if (GEO[key]) return GEO[key];
  const geo = new THREE.BoxGeometry(w, h, d, s * 2, s * 2, s * 2), p = geo.attributes.position, v = new THREE.Vector3(), inner = new THREE.Vector3();
  const hx = w / 2 - r, hy = h / 2 - r, hz = d / 2 - r;
  for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); inner.set(cl3(v.x, -hx, hx), cl3(v.y, -hy, hy), cl3(v.z, -hz, hz)); v.sub(inner); if (v.lengthSq() > 0) v.normalize().multiplyScalar(r); v.add(inner); p.setXYZ(i, v.x, v.y, v.z); }
  geo.computeVertexNormals(); GEO[key] = geo; return geo;
}
function rbox(w, h, d, m, r = .08) { const b = new THREE.Mesh(rboxGeo(w, h, d, r), m); b.castShadow = true; b.receiveShadow = true; return b; }
const SM = {};
function smat(col, o = {}) { const key = col + JSON.stringify(o); if (SM[key] && !o.map) return SM[key]; const m = new THREE.MeshStandardMaterial({ color: col, roughness: .55, metalness: 0, ...o }); if (!o.map) SM[key] = m; return m; }
function cvTex(w, h, draw, nearest = false) { const cv = document.createElement('canvas'); cv.width = w; cv.height = h; const x = cv.getContext('2d'); draw(x, w, h); const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; if (nearest) t.magFilter = THREE.NearestFilter; t.userData = { cv, x }; return t; }
const HEAD_R = .64, HEAD_H = 1.04, HEAD_C = .2;
const headGeo = (() => { const pts = [], R = HEAD_R, H = HEAD_H, r = HEAD_C; pts.push(new THREE.Vector2(0, -H / 2)); for (let i = 0; i <= 8; i++) { const a = -Math.PI / 2 + i / 8 * Math.PI / 2; pts.push(new THREE.Vector2(R - r + Math.cos(a) * r, -H / 2 + r + Math.sin(a) * r)); }
  for (let i = 0; i <= 8; i++) { const a = i / 8 * Math.PI / 2; pts.push(new THREE.Vector2(R - r + Math.cos(a) * r, H / 2 - r + Math.sin(a) * r)); } pts.push(new THREE.Vector2(0, H / 2)); return new THREE.LatheGeometry(pts, 40); })();
const FACE_ARC = 2.1, FACE_H = .7;
const faceGeo = new THREE.CylinderGeometry(HEAD_R + .006, HEAD_R + .006, FACE_H, 40, 1, true, -FACE_ARC / 2, FACE_ARC);

// ---------- cartoon face (transparent decal) ----------
function drawFace(x, W2, H2, mood, o) {
  x.clearRect(0, 0, W2, H2); const cx = W2 / 2, ey = 104, ex = 82, skin = o.skin, eye = o.eye || '#1d1712';
  const S = 1; x.lineCap = 'round'; x.lineJoin = 'round';
  const eyeO = (px, k = 1, look = 0) => { x.fillStyle = eye; x.beginPath(); x.ellipse(px + look, ey, 27 * k, 38 * k, 0, 0, 7); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.ellipse(px + look - 9, ey - 14, 9 * k, 11 * k, 0, 0, 7); x.fill(); x.beginPath(); x.arc(px + look + 9, ey + 12, 4.5 * k, 0, 7); x.fill(); };
  const eyeClosed = (px, up = 1) => { x.strokeStyle = eye; x.lineWidth = 9; x.beginPath(); if (up > 0) x.arc(px, ey + 10, 26, Math.PI * 1.15, Math.PI * 1.85); else x.arc(px, ey - 14, 26, Math.PI * .15, Math.PI * .85); x.stroke(); };
  const eyeScared = px => { x.fillStyle = '#fff'; x.strokeStyle = eye; x.lineWidth = 6; x.beginPath(); x.ellipse(px, ey, 30, 40, 0, 0, 7); x.fill(); x.stroke(); x.fillStyle = eye; x.beginPath(); x.arc(px, ey + 4, 10, 0, 7); x.fill(); };
  const lid = (px, frac) => { x.fillStyle = skin; x.fillRect(px - 34, ey - 46, 68, 92 * frac); x.strokeStyle = eye; x.lineWidth = 7; x.beginPath(); x.moveTo(px - 30, ey - 46 + 92 * frac); x.lineTo(px + 30, ey - 46 + 92 * frac); x.stroke(); };
  const brow = (px, tilt, lift = 0, w = 11) => { x.strokeStyle = o.brow || eye; x.lineWidth = w; x.beginPath(); x.moveTo(px - 26, ey - 56 - lift + tilt * (px < cx ? 1 : -1)); x.lineTo(px + 26, ey - 56 - lift - tilt * (px < cx ? 1 : -1)); x.stroke(); };
  const mouthArc = (wd, dep, y = 196) => { x.strokeStyle = '#3a1712'; x.lineWidth = 9; x.beginPath(); x.moveTo(cx - wd, y); x.quadraticCurveTo(cx, y + dep, cx + wd, y); x.stroke(); };
  const mouthOpen = (wd, dep, y = 186, teeth = true) => { x.fillStyle = '#3a1210'; x.beginPath(); x.moveTo(cx - wd, y); x.quadraticCurveTo(cx, y + dep * 1.9, cx + wd, y); x.closePath(); x.fill();
    x.save(); x.clip(); if (teeth) { x.fillStyle = '#fff'; x.fillRect(cx - wd, y - 2, wd * 2, 13); } x.fillStyle = '#e2566a'; x.beginPath(); x.ellipse(cx, y + dep * 1.3, wd * .55, dep * .55, 0, 0, 7); x.fill(); x.restore(); };
  const oMouth = (r = 18, y = 200) => { x.fillStyle = '#3a1210'; x.beginPath(); x.ellipse(cx, y, r * .8, r, 0, 0, 7); x.fill(); };
  if (o.blush !== false) { x.fillStyle = 'rgba(255,110,120,.28)'; x.beginPath(); x.ellipse(cx - 128, 168, 30, 16, 0, 0, 7); x.fill(); x.beginPath(); x.ellipse(cx + 128, 168, 30, 16, 0, 0, 7); x.fill(); }
  if (o.freckles) { x.fillStyle = 'rgba(150,80,40,.55)'; for (const [a, b] of [[-130, 150], [-112, 162], [-140, 170], [130, 150], [112, 162], [140, 170]]) { x.beginPath(); x.arc(cx + a, b, 4, 0, 7); x.fill(); } }
  const L = cx - ex, Rr = cx + ex;
  switch (mood) {
    case 'happy': eyeO(L); eyeO(Rr); brow(L, -4, 8); brow(Rr, -4, 8); mouthOpen(46, 30); break;
    case 'grin': eyeClosed(L); eyeClosed(Rr); brow(L, -4, 10); brow(Rr, -4, 10); mouthOpen(52, 34); break;
    case 'smirk': eyeO(L, 1, 6); eyeO(Rr, 1, 6); lid(L, .42); lid(Rr, .42); brow(L, 6, -6); brow(Rr, -10, 14); x.strokeStyle = '#3a1712'; x.lineWidth = 9; x.beginPath(); x.moveTo(cx - 36, 200); x.quadraticCurveTo(cx + 10, 206, cx + 44, 184); x.stroke(); break;
    case 'wow': eyeO(L, 1.15); eyeO(Rr, 1.15); brow(L, -2, 22); brow(Rr, -2, 22); oMouth(22, 204); break;
    case 'scared': eyeScared(L); eyeScared(Rr); brow(L, -12, 14); brow(Rr, -12, 14); x.strokeStyle = '#3a1712'; x.lineWidth = 8; x.beginPath(); x.moveTo(cx - 40, 204); for (let i = 1; i <= 8; i++) x.lineTo(cx - 40 + i * 10, 204 + (i % 2 ? -8 : 6)); x.stroke(); break;
    case 'shout': eyeO(L, .95); eyeO(Rr, .95); brow(L, 10, 0); brow(Rr, 10, 0); x.fillStyle = '#3a1210'; x.beginPath(); x.moveTo(cx - 40, 178); x.lineTo(cx + 40, 178); x.lineTo(cx + 26, 236); x.lineTo(cx - 26, 236); x.closePath(); x.fill(); x.fillStyle = '#e2566a'; x.beginPath(); x.ellipse(cx, 226, 20, 9, 0, 0, 7); x.fill(); x.fillStyle = '#fff'; x.fillRect(cx - 38, 178, 76, 10); break;
    case 'angry': eyeO(L); eyeO(Rr); brow(L, 12, -4, 13); brow(Rr, 12, -4, 13); mouthArc(30, -14, 206); break;
    case 'determined': eyeO(L); eyeO(Rr); lid(L, .22); lid(Rr, .22); brow(L, 8, 0, 12); brow(Rr, 8, 0, 12); x.strokeStyle = '#3a1712'; x.lineWidth = 9; x.beginPath(); x.moveTo(cx - 30, 200); x.lineTo(cx + 30, 196); x.stroke(); break;
    case 'wink': eyeO(L); eyeClosed(Rr); brow(L, -4, 12); brow(Rr, 6, -2); mouthOpen(44, 26, 184); break;
    case 'sleep': eyeClosed(L, -1); eyeClosed(Rr, -1); brow(L, -2, 0); brow(Rr, -2, 0); oMouth(10, 206); break;
    case 'blink': eyeClosed(L, -1); eyeClosed(Rr, -1); brow(L, -2, 2); brow(Rr, -2, 2); mouthArc(30, 12); break;
    case 'sad': eyeO(L); eyeO(Rr); brow(L, -12, 8); brow(Rr, -12, 8); mouthArc(28, -14, 208); break;
    case 'lookL': eyeO(L, 1, -12); eyeO(Rr, 1, -12); brow(L, -2, 4); brow(Rr, -2, 4); mouthArc(26, 8); break;
    case 'lookR': eyeO(L, 1, 12); eyeO(Rr, 1, 12); brow(L, -2, 4); brow(Rr, -2, 4); mouthArc(26, 8); break;
    default: eyeO(L); eyeO(Rr); brow(L, -3, 4); brow(Rr, -3, 4); mouthArc(34, 16);
  }
  if (o.glasses) { x.strokeStyle = '#2a2a2a'; x.lineWidth = 8; x.beginPath(); x.arc(L, ey, 48, 0, 7); x.stroke(); x.beginPath(); x.arc(Rr, ey, 48, 0, 7); x.stroke(); x.beginPath(); x.moveTo(L + 48, ey - 6); x.lineTo(Rr - 48, ey - 6); x.stroke(); x.fillStyle = 'rgba(200,230,255,.18)'; x.beginPath(); x.arc(L, ey, 44, 0, 7); x.arc(Rr, ey, 44, 0, 7); x.fill(); }
  if (o.mustache) { x.fillStyle = o.mustache; x.beginPath(); x.ellipse(cx - 26, 172, 30, 13, .2, 0, 7); x.ellipse(cx + 26, 172, 30, 13, -.2, 0, 7); x.fill(); }
  if (o.wrinkles) { x.strokeStyle = 'rgba(120,70,50,.35)'; x.lineWidth = 4; x.beginPath(); x.moveTo(cx - 40, 36); x.lineTo(cx + 40, 36); x.moveTo(cx - 30, 48); x.lineTo(cx + 30, 48); x.stroke(); }
}

// ---------- torso prints ----------
function shirtTex(kind, col, o = {}) {
  return cvTex(256, 256, (x, w, h) => {
    x.fillStyle = col; x.fillRect(0, 0, w, h);
    const sh = (a) => { x.fillStyle = `rgba(0,0,0,${a})`; };
    if (kind === 'hoodie') { sh(.18); x.beginPath(); x.roundRect(48, 150, 160, 76, 22); x.fill(); x.fillStyle = o.print || '#ffffff'; x.beginPath(); x.moveTo(140, 40); x.lineTo(104, 104); x.lineTo(132, 104); x.lineTo(116, 150); x.lineTo(160, 82); x.lineTo(132, 82); x.closePath(); x.fill();
      x.strokeStyle = '#f2f2f2'; x.lineWidth = 7; x.beginPath(); x.moveTo(96, 0); x.lineTo(92, 62); x.moveTo(160, 0); x.lineTo(164, 62); x.stroke(); sh(.25); x.fillRect(0, 238, w, 18); }
    else if (kind === 'shirt') { x.fillStyle = 'rgba(0,0,0,.08)'; for (let i = 0; i < 256; i += 16) x.fillRect(i, 0, 2, h); x.fillStyle = o.straps || '#6b3f1f'; x.fillRect(52, 0, 30, h); x.fillRect(174, 0, 30, h); x.fillStyle = '#d9b24a'; x.fillRect(58, 160, 18, 18); x.fillRect(180, 160, 18, 18);
      x.fillStyle = 'rgba(0,0,0,.25)'; for (let i = 0; i < 4; i++) { x.beginPath(); x.arc(128, 40 + i * 52, 6, 0, 7); x.fill(); } x.fillStyle = 'rgba(0,0,0,.12)'; x.beginPath(); x.moveTo(90, 0); x.lineTo(128, 34); x.lineTo(166, 0); x.fill(); }
    else if (kind === 'cardigan') { x.fillStyle = o.inner || '#e8e2d0'; x.beginPath(); x.moveTo(96, 0); x.lineTo(128, 120); x.lineTo(160, 0); x.fill(); x.fillStyle = 'rgba(0,0,0,.2)'; x.fillRect(124, 120, 8, 136); x.fillStyle = '#e8d8a0'; for (let i = 0; i < 4; i++) { x.beginPath(); x.arc(142, 140 + i * 30, 7, 0, 7); x.fill(); }
      x.fillStyle = 'rgba(0,0,0,.12)'; x.beginPath(); x.roundRect(30, 170, 60, 50, 10); x.fill(); x.beginPath(); x.roundRect(166, 170, 60, 50, 10); x.fill(); x.fillStyle = 'rgba(255,255,255,.06)'; for (let r = 0; r < h; r += 10) x.fillRect(0, r, w, 3); }
    else if (kind === 'tee') { x.fillStyle = o.print || 'rgba(255,255,255,.85)'; x.beginPath(); x.arc(128, 110, 46, 0, 7); x.fill(); x.fillStyle = col; x.beginPath(); x.arc(128, 110, 30, 0, 7); x.fill(); x.fillStyle = 'rgba(0,0,0,.15)'; x.beginPath(); x.arc(128, 0, 40, 0, Math.PI); x.fill(); }
    else if (kind === 'dress') { x.fillStyle = 'rgba(255,255,255,.5)'; for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) { x.beginPath(); x.arc(14 + i * 30 + (j % 2) * 15, 14 + j * 30, 5, 0, 7); x.fill(); } x.fillStyle = 'rgba(255,255,255,.9)'; x.beginPath(); x.moveTo(86, 0); x.lineTo(128, 40); x.lineTo(170, 0); x.fill(); }
    else if (kind === 'coat') { x.fillStyle = 'rgba(255,255,255,.07)'; x.beginPath(); x.moveTo(70, 0); x.lineTo(128, 120); x.lineTo(110, 0); x.fill(); x.beginPath(); x.moveTo(186, 0); x.lineTo(128, 120); x.lineTo(146, 0); x.fill(); x.fillStyle = o.inner || '#2b2f3a'; x.beginPath(); x.moveTo(110, 0); x.lineTo(128, 110); x.lineTo(146, 0); x.fill();
      x.fillStyle = 'rgba(0,0,0,.45)'; x.fillRect(126, 110, 4, 146); x.fillStyle = '#7a7a86'; for (let i = 0; i < 3; i++) { x.beginPath(); x.arc(142, 140 + i * 36, 6, 0, 7); x.fill(); } x.fillStyle = 'rgba(0,0,0,.4)'; x.fillRect(0, 200, w, 14); }
    else if (kind === 'suit') { x.fillStyle = '#f2f2f2'; x.beginPath(); x.moveTo(92, 0); x.lineTo(128, 130); x.lineTo(164, 0); x.fill(); x.fillStyle = o.tie || '#c0392b'; x.beginPath(); x.moveTo(120, 10); x.lineTo(136, 10); x.lineTo(140, 110); x.lineTo(128, 130); x.lineTo(116, 110); x.fill(); }
  });
}
function splitTex(top, bottom, frac, band = null) { return cvTex(8, 128, (x, w, h) => { x.fillStyle = top; x.fillRect(0, 0, w, h * frac); x.fillStyle = bottom; x.fillRect(0, h * frac, w, h); if (band) { x.fillStyle = band; x.fillRect(0, h * frac - 6, w, 8); } }); }

// ---------- hair ----------
function addHair(headG, style, col) {
  const m = smat(col, { roughness: .5 }), hg = new THREE.Group(); headG.add(hg); const top = HEAD_H / 2;
  const cap = (sy = .62, phi = 1.3) => { const c = new THREE.Mesh(new THREE.SphereGeometry(HEAD_R * 1.06, 32, 16, 0, Math.PI * 2, 0, phi), m); c.scale.y = sy; c.position.y = top - .16; c.castShadow = true; hg.add(c); return c; };
  const back = (y0 = -.25) => { const b = rbox(HEAD_R * 2.05, top - y0, .5, m, .2); b.position.set(0, (top + y0) / 2 - .05, -HEAD_R * .62); hg.add(b); };
  const spike = (len, rad, pos, dir) => { const c = new THREE.Mesh(new THREE.ConeGeometry(rad, len, 7), m); c.castShadow = true; const d = dir.clone().normalize(); c.quaternion.setFromUnitVectors(V3(0, 1, 0), d); c.position.copy(pos).addScaledVector(d, len * .42); hg.add(c); };
  if (style === 'spiky' || style === 'spikyShort') { const s = style === 'spiky' ? 1 : .6; cap(.72); back(-.15);
    // crown spikes swept up & back (never over the eyes)
    for (let i = 0; i < 9; i++) { const a = (i / 9) * Math.PI * 2 + .35; const dir = V3(Math.sin(a) * .75, 1, Math.cos(a) * .55 - .65); spike((.46 + (i % 3) * .1) * s, .22, V3(Math.sin(a) * .34, top + .14, Math.cos(a) * .3 - .05), dir); }
    for (let i = 0; i < 3; i++) spike((.5 + i * .06) * s, .24, V3(-.25 + i * .25, top + .2, .28), V3(-.25 + i * .25, 1, .25));
    spike(.6 * s, .26, V3(0, top + .3, -.05), V3(.05, 1, -.45));
    const fr = rbox(1.15, .2, .3, m, .1); fr.position.set(0, top - .02, .5); fr.rotation.x = -.25; hg.add(fr); }
  else if (style === 'swoop') { cap(.6); back(-.3); const f = rbox(1.2, .34, .5, m, .16); f.position.set(.12, top - .02, .38); f.rotation.z = -.22; hg.add(f); const f2 = rbox(.7, .3, .4, m, .14); f2.position.set(.46, top - .2, .4); f2.rotation.z = -.6; hg.add(f2); }
  else if (style === 'bob') { cap(.62); const b = rbox(HEAD_R * 2.15, .8, .85, m, .3); b.position.set(0, top - .5, -.38); hg.add(b); const f = rbox(1.1, .2, .26, m, .1); f.position.set(.08, top - .02, .52); f.rotation.z = -.12; hg.add(f); }
  else if (style === 'ponytail') { cap(.62); back(-.2); const p = rbox(.36, .9, .36, m, .16); p.position.set(0, top - .4, -.85); p.rotation.x = .4; hg.add(p); const tie = rbox(.26, .14, .26, smat('#ff4f7a'), .06); tie.position.set(0, top - .02, -.72); hg.add(tie); }
  else if (style === 'afro') { for (let i = 0; i < 14; i++) { const a = R(i) * 6.28, e = R(i + 3) * 1.2; const s = new THREE.Mesh(new THREE.SphereGeometry(.38 + R(i + 5) * .12, 16, 12), m); s.position.set(Math.cos(a) * Math.cos(e) * .55, top + .05 + Math.sin(e) * .35, Math.sin(a) * Math.cos(e) * .5 - .08); s.castShadow = true; hg.add(s); } }
  else if (style === 'bald') { }
  else { cap(.6); back(-.2); }
  return hg;
}
function addHat(headG, kind, col, col2) {
  const m = smat(col), top = HEAD_H / 2, hg = new THREE.Group(); headG.add(hg);
  if (kind === 'flatcap') { const c = new THREE.Mesh(new THREE.CylinderGeometry(HEAD_R * 1.12, HEAD_R * 1.08, .3, 32), m); c.position.y = top + .12; c.scale.z = 1.05; c.castShadow = true; hg.add(c); const br = rbox(1.0, .08, .45, m, .04); br.position.set(0, top + .0, .72); br.rotation.x = .18; hg.add(br); }
  else if (kind === 'cap') { const c = new THREE.Mesh(new THREE.SphereGeometry(HEAD_R * 1.09, 28, 14, 0, Math.PI * 2, 0, 1.35), m); c.scale.y = .62; c.position.y = top - .1; c.castShadow = true; hg.add(c); const br = rbox(1.0, .07, .62, smat(col2 || col), .04); br.position.set(0, top - .04, .8); hg.add(br); }
  else if (kind === 'beanie') { const c = new THREE.Mesh(new THREE.SphereGeometry(HEAD_R * 1.1, 28, 14, 0, Math.PI * 2, 0, 1.6), m); c.scale.y = .75; c.position.y = top - .12; hg.add(c); const p = new THREE.Mesh(new THREE.SphereGeometry(.18, 12, 10), smat(col2 || '#fff')); p.position.y = top + .42; hg.add(p); }
  else if (kind === 'tophat') { const b = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.0, .08, 32), m); b.position.y = top + .02; hg.add(b); const c = new THREE.Mesh(new THREE.CylinderGeometry(.58, .62, .8, 32), m); c.position.y = top + .44; c.castShadow = true; hg.add(c); const band = new THREE.Mesh(new THREE.CylinderGeometry(.63, .63, .14, 32), smat(col2 || '#a33')); band.position.y = top + .14; hg.add(band); }
  else if (kind === 'helmet') { const c = new THREE.Mesh(new THREE.SphereGeometry(HEAD_R * 1.15, 28, 14, 0, Math.PI * 2, 0, 1.5), smat(col, { metalness: .5, roughness: .3 })); c.scale.y = .8; c.position.y = top - .1; hg.add(c); }
  return hg;
}

// ---------- avatar ----------
// avatar({skin, shirt, shirtKind, print, pants, legTex:{top,bottom,frac}, sleeve:'long'|'short', shoes, hair, hairStyle, hat, hatCol, headphones, backpack, glasses, mustache, freckles, eye, scale, wrinkles, hood})
function avatar(o = {}) {
  const skin = o.skin || '#f3c9a0', g = new THREE.Group(); g.scale.setScalar(o.scale || 1); scene.add(g);
  const skinM = smat(skin, { roughness: .6 });
  const pantsM = o.legTex ? smat('#fff', { map: splitTex(o.legTex.top, o.legTex.bottom, o.legTex.frac, o.legTex.band) }) : smat(o.pants || '#2f3e5c');
  const shoeM = smat(o.shoes || '#f4f4f4', { roughness: .4 }), soleM = smat('#2a2a2a');
  const leg = (sx) => { const piv = new THREE.Group(); piv.position.set(sx * .27, 1.28, 0); g.add(piv); const l = rbox(.5, 1.12, .56, pantsM, .14); l.position.y = -.56; piv.add(l);
    const sh = rbox(.56, .3, .78, shoeM, .13); sh.position.set(0, -1.12, .08); piv.add(sh); const so = rbox(.58, .08, .8, soleM, .04); so.position.set(0, -1.25, .08); piv.add(so); return piv; };
  const legL = leg(-1), legR = leg(1);
  const torsoG = new THREE.Group(); torsoG.position.y = 1.28; g.add(torsoG);
  const sCol = o.shirt || '#3d8b5a', front = smat('#fff', { map: shirtTex(o.shirtKind || 'tee', sCol, o), roughness: .7 }), side = smat(sCol, { roughness: .7 });
  const torso = new THREE.Mesh(rboxGeo(1.2, 1.28, .66, .16), [side, side, side, side, front, side]); torso.castShadow = true; torso.position.y = .64; torsoG.add(torso);
  const belt = rbox(1.22, .14, .68, smat(o.belt || '#2a2a2a'), .06); belt.position.y = .06; if (o.shirtKind !== 'dress') torsoG.add(belt);
  if (o.shirtKind === 'dress') { const sk = new THREE.Mesh(new THREE.CylinderGeometry(.62, .95, .85, 24), side); sk.position.y = -.2; sk.castShadow = true; torsoG.add(sk); }
  let coatTail = null; if (o.shirtKind === 'coat') { coatTail = new THREE.Group(); torsoG.add(coatTail); for (const sx of [-1, 1]) { const tl = rbox(.62, 1.15, .7, side, .1); tl.position.set(sx * .31, -.52, -.02); coatTail.add(tl); } const col = rbox(1.3, .34, .74, side, .12); col.position.y = 1.18; torsoG.add(col); }
  { const st = cvTex(64, 64, (x) => { const gr = x.createRadialGradient(32, 32, 2, 32, 32, 32); gr.addColorStop(0, 'rgba(0,0,0,.55)'); gr.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = gr; x.fillRect(0, 0, 64, 64); });
    const blob = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 1.5), new THREE.MeshBasicMaterial({ map: st, transparent: true, depthWrite: false })); blob.rotation.x = -Math.PI / 2; blob.position.y = .03; blob.renderOrder = -1; g.add(blob); o._blob = blob; }
  if (o.hood) { const hd = rbox(1.05, .42, .38, side, .17); hd.position.set(0, 1.26, -.3); torsoG.add(hd); }
  const neck = rbox(.4, .16, .4, skinM, .08); neck.position.y = 1.32; torsoG.add(neck);
  const sleeveM = o.sleeve === 'short' ? smat('#fff', { map: splitTex(sCol, skin, .34) }) : side;
  const arm = (sx) => { const piv = new THREE.Group(); piv.position.set(sx * .82, 1.18, 0); torsoG.add(piv); const a = rbox(.42, 1.12, .46, sleeveM, .15); a.position.y = -.5; piv.add(a);
    const hand = new THREE.Mesh(new THREE.SphereGeometry(.24, 16, 12), skinM); hand.position.y = -1.14; hand.scale.set(1, 1.05, 1); hand.castShadow = true; piv.add(hand); return piv; };
  const armL = arm(-1), armR = arm(1);
  const headG = new THREE.Group(); headG.position.y = 1.42; torsoG.add(headG);
  const headMesh = new THREE.Mesh(headGeo, skinM); headMesh.position.y = HEAD_H / 2 + .02; headMesh.castShadow = true; headG.add(headMesh);
  const fopts = { skin, eye: o.eye, blush: o.blush, freckles: o.freckles, glasses: o.glasses, mustache: o.mustache, wrinkles: o.wrinkles, brow: o.brow };
  const ft = cvTex(512, 256, (x, w, h) => drawFace(x, w, h, 'neutral', fopts));
  const faceM = new THREE.MeshStandardMaterial({ map: ft, transparent: true, roughness: .5, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  const face = new THREE.Mesh(faceGeo, faceM); face.position.y = HEAD_H / 2 + .02; headG.add(face);
  const hairG = new THREE.Group(); hairG.position.y = HEAD_H / 2 + .02; headG.add(hairG); g.rotation.order = 'YXZ';
  if (o.hairStyle !== 'none') addHair(hairG, o.hairStyle || 'short', o.hair || '#3b2614');
  if (o.hat) addHat(hairG, o.hat, o.hatCol || '#5a3a22', o.hatCol2);
  if (o.headphones) { const hm = smat(o.headphones, { roughness: .35 }); const band = new THREE.Mesh(new THREE.TorusGeometry(HEAD_R + .14, .07, 10, 32, Math.PI), hm); band.position.y = .02; band.castShadow = true; hairG.add(band);
    for (const sx of [-1, 1]) { const cup = new THREE.Mesh(new THREE.CylinderGeometry(.26, .26, .2, 24), hm); cup.rotation.z = Math.PI / 2; cup.position.set(sx * (HEAD_R + .1), .02, 0); hairG.add(cup); const pad = new THREE.Mesh(new THREE.CylinderGeometry(.2, .2, .06, 20), smat('#f5f5f5')); pad.rotation.z = Math.PI / 2; pad.position.set(sx * (HEAD_R + .22), .02, 0); hairG.add(pad); } }
  if (o.backpack) { const bp = rbox(.95, 1.05, .45, smat(o.backpack), .18); bp.position.set(0, .72, -.55); torsoG.add(bp); const pk = rbox(.7, .45, .14, smat(o.backpack2 || '#222'), .08); pk.position.set(0, .5, -.8); torsoG.add(pk); }
  const ch = { g, legL, legR, armL, armR, headG, torsoG, faceM, face: ft, fopts, mood: 'neutral', capeP: null, hairG, blob: o._blob, coatTail };
  ch.setMood = (m) => { if (m === ch.mood) return; ch.mood = m; drawFace(ft.userData.x, 512, 256, m, fopts); ft.needsUpdate = true; };
  ch.handR = () => { const v = V3(0, -1.14, 0); armR.localToWorld(v); return v; };
  return ch;
}
// pose2: pose() + extra actions + body bob; call after place()
function pose2(ch, act, t, amt = 1) {
  const base = ['walk', 'run', 'idle', 'climb', 'dig', 'reach', 'hold', 'point', 'cheer', 'lookup', 'shrug', 'talk', 'throw', 'jump', 'fall', 'stoop', 'read'];
  ch.torsoG.rotation.set(0, 0, 0); ch.g.rotation.x = 0; ch.g.rotation.z = 0;
  if (base.includes(act)) pose(ch, act, t, amt); else pose(ch, 'idle', t);
  const s = Math.sin(t * (act === 'run' ? 14 : 8));
  if (act === 'walk' || act === 'run') { ch.g.position.y += Math.abs(s) * (act === 'run' ? .18 : .08); ch.torsoG.rotation.x = act === 'run' ? .18 : .04; }
  else if (act === 'idle') { ch.torsoG.position.y = 1.28 + Math.sin(t * 2.2) * .015; }
  if (ch.coatTail) ch.coatTail.rotation.x = (act === 'run' || act === 'jump' || act === 'fall') ? .5 : (act === 'walk' ? .12 : 0);
  if (act === 'press') { const q = cl3(amt); ch.armR.rotation.x = -1.35 + q * .35; ch.armR.rotation.z = .12; ch.headG.rotation.x = .35; ch.torsoG.rotation.x = .12; }
  else if (act === 'wave') { ch.armR.rotation.z = 2.5 + Math.sin(t * 9) * .35; ch.headG.rotation.z = -.08; }
  else if (act === 'flail') { ch.armL.rotation.z = -2.2 + Math.sin(t * 17) * .7; ch.armR.rotation.z = 2.2 - Math.sin(t * 17 + 1) * .7; ch.legL.rotation.x = Math.sin(t * 15) * .7; ch.legR.rotation.x = -Math.sin(t * 15) * .7; }
  else if (act === 'lunge') { ch.armR.rotation.x = -1.6; ch.armL.rotation.x = -1.3; ch.armL.rotation.z = -.3; ch.legL.rotation.x = -.7; ch.legR.rotation.x = .5; ch.torsoG.rotation.x = .3; }
  else if (act === 'lie') { ch.g.rotation.x = -Math.PI / 2; ch.armL.rotation.z = -.3; ch.armR.rotation.z = .3; }
  else if (act === 'sit') { ch.legL.rotation.x = ch.legR.rotation.x = -1.5; ch.g.position.y -= .95; ch.armL.rotation.x = ch.armR.rotation.x = .3; ch.armL.rotation.z = -.4; ch.armR.rotation.z = .4; }
  else if (act === 'holdUp') { ch.armL.rotation.x = ch.armR.rotation.x = -1.25; ch.armL.rotation.z = .3; ch.armR.rotation.z = -.3; }
  else if (act === 'lookDown') { ch.headG.rotation.x = .4; }
  else if (act === 'tilt') { ch.headG.rotation.z = Math.sin(t * 2) * .18; }
  else if (act === 'thumb') { ch.armR.rotation.x = -1.2; ch.armR.rotation.z = -.2; ch.headG.rotation.z = .1; }
}
// face blink helper: returns the mood with automatic blinks
function blinkMood(m, t, seed = 0) { const p = (t + seed * 1.7) % 3.4; return (p < .12 && ['neutral', 'happy', 'determined', 'lookL', 'lookR', 'wow'].includes(m)) ? 'blink' : m; }
