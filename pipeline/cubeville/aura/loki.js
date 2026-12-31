// LOKI — AURA series hero (built in Blender: pipeline/blender_viktor, exported by export3.py → loki_model.js). Rig is in Blender axes (z up, faces -y); G.rotation.x maps it to three.js (faces +z).
function loki(scale = .88) {
  const dec = s => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new Float32Array(u.buffer); };
  const S = (c, r, m = 0, e = {}) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: m, ...e });
  const faceT = new THREE.TextureLoader().load(LOKI_FACE); faceT.colorSpace = THREE.SRGBColorSpace; faceT.anisotropy = 8;
  const MT = { coat: S(0x15161b, .82), pants: S(0x0d0e12, .8), boot: S(0x0a0a0d, .42, .1), silver: S(0xd8dde6, .22, 1), pipe: S(0xe8f0ff, .4, 0, { emissive: 0x9fc4ff, emissiveIntensity: .55 }),
    band: S(0x2a66e8, .5, 0, { emissive: 0x1a4ad0, emissiveIntensity: .5 }), skin: S(0xe2b48e, .6), hair: S(0x0b0c12, .34, .1), shell: S(0x07080c, .55), face: new THREE.MeshStandardMaterial({ map: faceT, transparent: true, roughness: .6, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }) };
  MT.shell.side = MT.coat.side = THREE.DoubleSide;
  const G = new THREE.Group(), AX = new THREE.Group(); AX.rotation.x = -Math.PI / 2; AX.scale.setScalar(scale); G.add(AX); scene.add(G); const N = {};
  for (const n of LOKI_DATA.nodes) { const o = new THREE.Group(); o.position.set(...n.loc); o.rotation.order = 'ZYX'; o.rotation.set(...n.rot); o.scale.set(...n.scale); (n.parent ? N[n.parent] : AX).add(o); N[n.name] = o; }
  { const HC = [0, 0, .73], sd = p => { const q = [Math.abs(p[0]) - .23, Math.abs(p[1]) - .19, Math.abs(p[2] - .70) - .23]; return Math.hypot(Math.max(q[0], 0), Math.max(q[1], 0), Math.max(q[2], 0)) + Math.min(Math.max(...q), 0) - .36; };
    const sm = x => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); }, NA = 160, NT = 26, P = [], I = [];
    for (let i = 0; i <= NA; i++) { const th = (i / NA * 2 - 1) * Math.PI, a = Math.abs(th) / Math.PI, hem = .405 - .3 * sm((a - .17) / .15) - .75 * sm((a - .4) / .2), ph1 = Math.acos(hem);
      for (let j = 0; j <= NT; j++) { const ph = j / NT * ph1, d = [Math.sin(th) * Math.sin(ph), -Math.cos(th) * Math.sin(ph), Math.cos(ph)]; let r = 0; while (r < 1.6 && sd([HC[0] + d[0] * r, HC[1] + d[1] * r, HC[2] + d[2] * r]) < 0) r += .003; r += .004 + .03 * sm((1 - j / NT) * 7); P.push(HC[0] + d[0] * r, HC[1] + d[1] * r, HC[2] + d[2] * r); } }
    for (let i = 0; i < NA; i++) for (let j = 0; j < NT; j++) { const a = i * (NT + 1) + j, b = a + NT + 1; I.push(a, a + 1, b, b, a + 1, b + 1); }
    const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); ge.setIndex(I); ge.computeVertexNormals(); MT.shell.side = THREE.DoubleSide; const c = new THREE.Mesh(ge, MT.shell); c.frustumCulled = false; N.HEADP.add(c); }
  for (const m of LOKI_DATA.meshes) { if (m.mat === 'shell' || (m.parent === 'HIP' && m.mat === 'pants')) continue; const ge = new THREE.BufferGeometry(); ge.setAttribute('position', new THREE.BufferAttribute(dec(m.p), 3)); ge.setAttribute('normal', new THREE.BufferAttribute(dec(m.n), 3)); ge.setAttribute('uv', new THREE.BufferAttribute(dec(m.uv), 2));
    const me = new THREE.Mesh(ge, MT[m.mat] || MT.coat); me.castShadow = m.mat !== 'face'; me.receiveShadow = m.mat !== 'hair'; if (m.mat === 'face') me.renderOrder = 2; me.frustumCulled = false; N[m.parent].add(me); }
  { const tn = new THREE.Mesh(new THREE.CylinderGeometry(.46, .5, .5, 32), MT.pants); tn.rotation.x = Math.PI / 2; tn.position.set(0, .06, -.02); N.HEADP.add(tn); } // black turtleneck fills the collar
  // cigarette: one solid white stick held by the lips (starts inside the mouth), ash ring + glowing ember
  const cg = new THREE.Group(); cg.position.set(.085, -.535, .452); cg.quaternion.setFromUnitVectors(V3(0, 1, 0), V3(.8, -.66, -.2).normalize()); N.HEADP.add(cg);
  const cyl = (r, l, y, m) => { const c = new THREE.Mesh(new THREE.CylinderGeometry(r, r, l, 20), m); c.position.y = y; c.castShadow = true; cg.add(c); return c; };
  cyl(.034, .13, .055, S(0xfaf6ec, .65, 0, { emissive: 0xffffff, emissiveIntensity: .1 })); cyl(.0335, .27, .255, S(0xffffff, .65, 0, { emissive: 0xffffff, emissiveIntensity: .12 })); cyl(.033, .035, .407, S(0x5a5a5e, 1));
  const EMB = S(0xff5a1a, .6, 0, { emissive: 0xff4a10, emissiveIntensity: 2.6 }); cyl(.0325, .03, .438, EMB); const tip = new THREE.Object3D(); tip.position.y = .46; cg.add(tip);
  const soft = (c0, c1) => cvTex(128, 128, x => { const r = x.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, c0); r.addColorStop(1, c1); x.fillStyle = r; x.fillRect(0, 0, 128, 128); });
  const emS = new THREE.Sprite(new THREE.SpriteMaterial({ map: soft('rgba(255,130,40,.9)', 'rgba(255,80,0,0)'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true })); emS.scale.setScalar(.15); tip.add(emS);
  const eL = new THREE.PointLight(0xff7a30, .035, 2, 2); eL.position.y = .1; tip.add(eL);
  // eye glow
  const eyes = [-1, 1].map(s => { const e = new THREE.Sprite(new THREE.SpriteMaterial({ map: soft('rgba(150,210,255,1)', 'rgba(60,130,255,0)'), blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0 })); e.scale.set(.34, .2, 1); e.position.set(s * .217, -.6, .745); N.HEADP.add(e); return e; });
  // smoke: curling ribbon of soft puffs that stays behind in the air as he walks
  const puff = cvTex(128, 128, x => { for (let i = 0; i < 26; i++) { const a = R(i) * 6.28, d = R(i + 50) * 30, r = 14 + R(i + 90) * 20, px = 64 + Math.cos(a) * d, py = 64 + Math.sin(a) * d, gr = x.createRadialGradient(px, py, 0, px, py, r); gr.addColorStop(0, 'rgba(225,232,245,.17)'); gr.addColorStop(1, 'rgba(225,232,245,0)'); x.fillStyle = gr; x.fillRect(0, 0, 128, 128); } });
  const NS = 80, SMK = Array.from({ length: NS }, (_, i) => { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: puff, transparent: true, depthWrite: false, rotation: R(i) * 6 })); s.renderOrder = 5; scene.add(s); return s; });
  const api = { G, N, MT, EMB, eyes, tip };
  api.smoke = (t, vz, amt = 1) => { G.updateMatrixWorld(true); const p = V3(0, 0, 0); tip.getWorldPosition(p); const life = 3.2, rate = NS / life;
    SMK.forEach((s, i) => { const born = Math.floor(t * rate) - i, age = t - born / rate; if (age < 0 || age > life) { s.visible = false; return; } s.visible = amt > 0; const u = age / life, w = u * u;
      s.position.set(p.x + Math.sin(born * .21 + age * 1.6) * .085 * age * (.6 + .4 * Math.sin(born * .07)) + Math.sin(age * 2.3 + born * .05) * .2 * u, p.y + age * .52 + .02, p.z - vz * age * .62 + Math.cos(born * .13 + age * 1.8) * .1 * u);
      s.scale.setScalar(.05 + u * .66); s.material.opacity = amt * .6 * Math.min(1, .25 + age * 2) * (1 - u) ** 1.3 * (.65 + .35 * Math.sin(born * .55)); s.material.rotation = born * 1.3 + age * .5; }); };
  // slow heavy walk; both hands stay in the pockets
  api.walk = (t, k = 1) => { const ph = Math.PI * t / 1.02, s = Math.sin(ph), c = Math.cos(ph), A = .43 * k; N.LGL.rotation.set(A * s, 0, 0); N.LGR.rotation.set(-A * s, 0, 0);
    N.KNL.rotation.set(Math.max(0, -c) ** 1.3 * .75 * k, 0, 0); N.KNR.rotation.set(Math.max(0, c) ** 1.3 * .75 * k, 0, 0);
    N.HIP.position.z = 2.05 - 2 * (1 - Math.cos(A * s)) + .02; N.HIP.rotation.set(0, .025 * c * k, .05 * s * k); N.CHEST.rotation.set(-.035, -.02 * c * k, -.09 * s * k);
    N.SHL.rotation.set(.1 - .05 * s * k, -.09, 0); N.SHR.rotation.set(.1 + .05 * s * k, .09, 0); N['EL-1'].rotation.set(-.42, -.21, 0); N.EL1.rotation.set(-.42, .21, 0); N.HEADP.rotation.set(-.07, 0, .04 * s * k); };
  return api;
}
