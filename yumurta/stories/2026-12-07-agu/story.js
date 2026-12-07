// Bebeğin "agu"su aslında bir soru (Ebeveynin Pusulası, 0-1 yaş, ilk test videosu, 7 Aralık 2026).
// Bilgi: Harvard Center on the Developing Child "Serve and Return" (ver ve al), NAEYC, Head Start ECLKC. Kaynaklar SCRIPT.md'de.
// Set: sıcak bir salon (teal duvar, pencereden gün ışığı, halı, kanepe, duvarda pusula tablosu). Anne ve bebek halının üstünde.
// "Top" metaforu gerçek bir top olarak anne ile bebek arasında gidip gelir. Bilgi kartları overlay'de (yüzde 40-62 arası).
import * as THREE from 'three';
import { woodTex, carpetTex, stoneTex, painted, flat } from '/engine/src/paint.js';
import { Toon, PLUM, blinkAt, flap } from '/engine/src/toon.js';
import { CamPath, smoother } from '/engine/src/camera.js';
import { holedWall, vistaMat, dayGardenTex } from '/engine/src/vista.js';
import { kapakFontlari, kapakYazisi } from '/lib/kapak.js';
import { groupWords } from '/engine/src/captions.js';

export const NAME = '2026-12-07-agu';
export const FPS = 30;
export let DUR = 42;
export const CUES = [];

const S = smoother;
const ramp = (t, a, b) => S((t - a) / (b - a));
const V = (...a) => new THREE.Vector3(...a);
const DEG = Math.PI / 180;
const backOut = x => x <= 0 ? 0 : x >= 1 ? 1 : 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2;
let W, cast = {}, dyn = {};

const TEAL = '#2a8c83', WALL = '#7cc4b8', CREAM = '#fff6e6', CORAL = '#ff6b5a', GOLD = '#f2b84a';

function wordTimes(words) {
  const norm = s => s.toLocaleLowerCase('tr-TR').replace(/[^\p{L}\p{N}]/gu, '');
  return (w, n = 1) => { let k = 0; for (const x of words) if (norm(x.word) === norm(w) && ++k === n) return x.start; throw new Error('word not found: ' + w); };
}
function shadows(g) {
  g.traverse(o => {
    if (!o.isMesh || o.isInstancedMesh) return;
    if (o.material.isMeshLambertMaterial) o.receiveShadow = true;
    if (/Box|Cylinder|Sphere/.test(o.geometry.type) && !o.userData.noShadow) o.castShadow = true;
  });
}
function canvasTex(w, h, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}
function card(scene, w, h, draw, { pw = 512 } = {}) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: canvasTex(pw, Math.round(pw * h / w), draw), transparent: true, depthWrite: false }));
  m.layers.set(1); m.renderOrder = 30; m.visible = false; scene.add(m); return m;
}
// pusula (kanalın simgesi): 2D canvas'a çizer
function pusula(c, x, y, r, { ring = TEAL, n = CORAL, s = '#f6efe2', a = 0 } = {}) {
  c.save(); c.translate(x, y);
  c.fillStyle = CREAM; c.strokeStyle = PLUM; c.lineWidth = r * .12;
  c.beginPath(); c.arc(0, 0, r, 0, 6.29); c.fill(); c.stroke();
  c.strokeStyle = ring; c.lineWidth = r * .1; c.beginPath(); c.arc(0, 0, r * .78, 0, 6.29); c.stroke();
  c.rotate(a);
  c.fillStyle = n; c.strokeStyle = PLUM; c.lineWidth = r * .06; c.lineJoin = 'round';
  c.beginPath(); c.moveTo(0, -r * .7); c.lineTo(r * .17, 0); c.lineTo(-r * .17, 0); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = s; c.beginPath(); c.moveTo(0, r * .7); c.lineTo(r * .17, 0); c.lineTo(-r * .17, 0); c.closePath(); c.fill(); c.stroke();
  c.fillStyle = PLUM; c.beginPath(); c.arc(0, 0, r * .08, 0, 6.29); c.fill();
  c.restore();
}

// ---------------------------------------------------------------- SALON
const RUG = { x: 0, z: 0 };
function buildSalon(scene) {
  const g = new THREE.Group(); scene.add(g);
  const fl = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), painted(woodTex({ base: '#d9b38a', plank: 48, rep: [3, 3] }))); fl.rotation.x = -Math.PI / 2; g.add(fl);
  const rug = new THREE.Mesh(new THREE.PlaneGeometry(3.2, 2.4), painted(carpetTex({ base: '#f3e3c3', band: '#7cc4b8', rows: 2 }))); rug.rotation.x = -Math.PI / 2; rug.position.set(RUG.x, .006, RUG.z); g.add(rug);
  // arka duvar: pencere (bahçeye bakan), teal boya
  const WX = [.6, 2.2], WY = [1.0, 2.35];
  const bw = holedWall(10, 3.2, [WX[0], WY[0], WX[1], WY[1]], painted(stoneTex({ base: WALL, seam: '#6ab3a7', bw: 512, bh: 512, rep: [1 / 2, 1 / 3.2] })));
  bw.position.set(0, 0, -2.2); g.add(bw);
  const out = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 1.7), vistaMat(dayGardenTex(), { yaw: 0, az: Math.PI / 2, el: [-6 * DEG, 30 * DEG], gain: 1.25 }));
  out.position.set((WX[0] + WX[1]) / 2, (WY[0] + WY[1]) / 2, -2.5); g.add(out);
  const fr = flat('#fbf3e4'); const cx = (WX[0] + WX[1]) / 2, cy = (WY[0] + WY[1]) / 2;
  for (const [w, h, x, y] of [[1.76, .1, cx, WY[1] + .03], [1.76, .1, cx, WY[0] - .03], [.1, 1.45, WX[0] - .03, cy], [.1, 1.45, WX[1] + .03, cy], [.05, 1.35, cx, cy]]) { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, .16), fr); b.position.set(x, y, -2.14); g.add(b); }
  // perde
  for (const x of [WX[0] - .22, WX[1] + .22]) { const p = new THREE.Mesh(new THREE.BoxGeometry(.32, 1.7, .04), flat('#f4a582')); p.position.set(x, 1.65, -2.1); g.add(p); }
  // yan duvarlar ve tavan
  const sideM = flat('#86cbbf');
  const left = new THREE.Mesh(new THREE.PlaneGeometry(10, 3.2), sideM); left.position.set(-3.2, 1.6, 0); left.rotation.y = Math.PI / 2; g.add(left);
  const right = new THREE.Mesh(new THREE.PlaneGeometry(10, 3.2), sideM); right.position.set(3.2, 1.6, 0); right.rotation.y = -Math.PI / 2; g.add(right);
  const ceil = new THREE.Mesh(new THREE.PlaneGeometry(10, 10), flat('#f6efe2')); ceil.rotation.x = Math.PI / 2; ceil.position.y = 3.2; g.add(ceil);
  // süpürgelik
  const sk = new THREE.Mesh(new THREE.BoxGeometry(10, .12, .04), flat('#fbf3e4')); sk.position.set(0, .06, -2.18); g.add(sk);
  // kanepe (sol arka)
  const sofaM = flat('#e76f51'), cushM = flat('#f4a261');
  const base = new THREE.Mesh(new THREE.BoxGeometry(2.0, .42, .8), sofaM); base.position.set(-1.7, .21, -1.7); g.add(base);
  const back = new THREE.Mesh(new THREE.BoxGeometry(2.0, .55, .2), sofaM); back.position.set(-1.7, .7, -2.0); g.add(back);
  for (const x of [-2.6, -.8]) { const a = new THREE.Mesh(new THREE.BoxGeometry(.2, .32, .8), sofaM); a.position.set(x, .58, -1.7); g.add(a); }
  for (const x of [-2.15, -1.25]) { const c = new THREE.Mesh(new THREE.BoxGeometry(.85, .12, .62), cushM); c.position.set(x, .48, -1.65); g.add(c); }
  // yer minderi ve oyuncaklar
  const blocks = [['#e63946', -.95, .55], ['#457b9d', -.8, .7], ['#f2b84a', -.88, .62, .18]];
  for (const [col, x, z, y = 0] of blocks) { const b = new THREE.Mesh(new THREE.BoxGeometry(.14, .14, .14), flat(col)); b.position.set(x, .07 + y, z); b.rotation.y = x * 3; g.add(b); }
  // saksı bitki (sağ)
  const pot = new THREE.Mesh(new THREE.CylinderGeometry(.18, .14, .34, 18), flat('#d9825b')); pot.position.set(2.6, .17, -1.7); g.add(pot);
  for (let i = 0; i < 6; i++) { const l = new THREE.Mesh(new THREE.SphereGeometry(.2, 10, 8), flat(i % 2 ? '#3f9a5a' : '#57b36f')); l.position.set(2.6 + Math.cos(i) * .14, .55 + (i % 3) * .14, -1.7 + Math.sin(i) * .14); l.scale.set(1, 1.3, 1); g.add(l); }
  // duvarda pusula tablosu (kanalın simgesi)
  const tab = new THREE.Mesh(new THREE.PlaneGeometry(.72, .72), new THREE.MeshLambertMaterial({ map: canvasTex(512, 512, (c, w, h) => {
    c.fillStyle = '#f6efe2'; c.fillRect(0, 0, w, h); c.strokeStyle = '#8a5a3a'; c.lineWidth = 34; c.strokeRect(17, 17, w - 34, h - 34);
    pusula(c, w / 2, h / 2, w * .32, { a: .35 });
  }) }));
  tab.position.set(-1.7, 2.05, -2.17); g.add(tab);
  // ışık
  const L = new THREE.Group();
  L.add(new THREE.HemisphereLight('#fff1dc', '#9a7a6a', 2.1));
  const sunDir = V(-.35, -.75, -.5).normalize(); dyn.sunDir = sunDir;
  const sun = new THREE.DirectionalLight('#fff0d6', 2.4); sun.position.copy(V(0, 0, 0).addScaledVector(sunDir, -8)); sun.target.position.set(0, 0, 0);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: .5, far: 20 });
  sun.shadow.bias = -.0006; sun.shadow.normalBias = .02; sun.shadow.radius = 3;
  L.add(sun); L.add(sun.target);
  const fill = new THREE.PointLight('#ffe2b8', 2.2, 6, 1.6); fill.position.set(.5, 2.4, 1.6); L.add(fill);
  scene.add(L);
  shadows(g);
}

// ---------------------------------------------------------------- CAST
export const LOOK = {
  anne: { hair: '#4a2a1e', cloth: '#2f8f86', buttons: '#f2b84a', collar: true, height: 1.64 },
  bebek: { hair: '#c89a6a', cloth: '#f2b84a', pattern: 'stripes', height: .82, headW: 300, headH: 280, bodyW: 200 },
};
const POS = { anne: [-.62, 0, .05], bebek: [.62, 0, .25] };

// ---------------------------------------------------------------- CAMERA
function cameraPath() {
  const t = W;
  const keys = [
    // kanca: bebeğe yakın, "agu" balonu; sonra anne de kadraja girer
    { t: 0, pos: [.55, 1.05, 2.9], look: [.35, .75, .2], fov: 44, creep: .3, drift: .03 },
    { t: t('minik') - .1, dur: .5, pos: [.1, 1.25, 3.6], look: [0, .95, .1], fov: 46, creep: .28, drift: .04 },
    // ver ve al: geniş plan, top gidip gelir
    { t: t('Harvard') + .1, dur: .35, move: 'whip', pos: [-.2, 1.5, 4.3], look: [0, 1.0, .1], fov: 48, creep: .25, drift: .05 },
    { t: t('göz') - .1, dur: .5, pos: [-1.2, 1.4, 2.6], look: [-.4, 1.15, .1], fov: 44, creep: .3 },
    // beyin bağlantıları: bebeğin başına yakın
    { t: t('karşılıklı') - .2, dur: .35, move: 'whip', pos: [1.0, 1.0, 2.7], look: [.5, .8, .25], fov: 42, creep: .32, drift: .03 },
    // peki evde: geniş ve sıcak
    { t: t('Peki') - .05, dur: .35, move: 'whip', pos: [.3, 1.55, 4.6], look: [0, 1.0, 0], fov: 50, creep: .24, drift: .04 },
    { t: t('iki') - .1, dur: .5, pos: [-.4, 1.35, 3.6], look: [0, 1.0, .1], fov: 46, creep: .28 },
    { t: t('mükemmel') - .1, dur: .5, pos: [.2, 1.2, 3.2], look: [0, .95, .1], fov: 44, creep: .3 },
    // döngü sonu: açılış kadrajına döner
    { t: t('dahaki') - .2, dur: .6, pos: [.55, 1.05, 2.9], look: [.35, .75, .2], fov: 44, creep: .3, drift: .03 },
  ];
  const cp = new CamPath(keys, { fps: FPS });
  cp.kick(t('atar') + .05, .35); cp.kick(t('döner') + .05, .35);
  return cp;
}

// ---------------------------------------------------------------- SETUP
export async function setup(ctx) {
  W = wordTimes(ctx.words); dyn.groups = groupWords(ctx.words);
  dyn.hookEnd = W('minik') - .1;
  DUR = Math.ceil((ctx.words[ctx.words.length - 1].end + .7) * FPS) / FPS;
  const { scene } = ctx;
  scene.background = new THREE.Color('#f6efe2');
  await kapakFontlari();
  buildSalon(scene);
  for (const [k, l] of Object.entries(LOOK)) cast[k] = new Toon(l, scene);
  // top
  dyn.ball = new THREE.Mesh(new THREE.SphereGeometry(.11, 24, 18), new THREE.MeshLambertMaterial({ map: canvasTex(256, 128, (c, w, h) => {
    const cols = ['#e63946', '#f2b84a', '#2f8f86', '#f6efe2']; for (let i = 0; i < 8; i++) { c.fillStyle = cols[i % 4]; c.fillRect(i * w / 8, 0, w / 8 + 1, h); }
  }) }));
  dyn.ball.castShadow = true; scene.add(dyn.ball);
  // "agu" balonu
  dyn.agu = card(scene, .62, .42, (c, w, h) => {
    c.fillStyle = '#fffaf0'; c.strokeStyle = PLUM; c.lineWidth = w * .035; c.lineJoin = 'round';
    c.beginPath(); c.roundRect(w * .05, h * .05, w * .9, h * .68, h * .3); c.fill(); c.stroke();
    c.beginPath(); c.moveTo(w * .3, h * .72); c.lineTo(w * .22, h * .95); c.lineTo(w * .45, h * .72); c.fill(); c.stroke();
    c.fillStyle = '#fffaf0'; c.fillRect(w * .28, h * .66, w * .2, h * .08);
    c.fillStyle = CORAL; c.textAlign = 'center'; c.textBaseline = 'middle'; c.font = `800 ${h * .36}px Kapak, sans-serif`; c.fillText('agu!', w / 2, h * .4);
  });
  // kalp (karşılık anı)
  dyn.kalp = card(scene, .22, .22, (c, w) => {
    c.fillStyle = CORAL; c.strokeStyle = PLUM; c.lineWidth = w * .06; c.beginPath();
    c.moveTo(w / 2, w * .85); c.bezierCurveTo(w * .05, w * .55, w * .1, w * .12, w / 2, w * .32); c.bezierCurveTo(w * .9, w * .12, w * .95, w * .55, w / 2, w * .85); c.fill(); c.stroke();
  });
  dyn.cam = cameraPath();
  // top atışları: [kalkış zamanı, kimden, kime]
  dyn.throws = [[W('atılmış') - .1, 'bebek', 'anne'], [W('atar') - .25, 'bebek', 'anne'], [W('döner') - .35, 'anne', 'bebek'], [W('bırak') - .2, 'anne', 'bebek'], [W('sende') - .45, 'bebek', 'anne']];
  const cue = (t, type, extra = {}) => CUES.push({ t: +t.toFixed(3), type, ...extra });
  cue(W('Harvard') + .05, 'whoosh'); cue(W('karşılıklı') - .2, 'whoosh'); cue(W('Peki') - .05, 'whoosh');
  cue(W('agu') + .05, 'shimmer'); cue(W('bağlantıları'), 'shimmer'); cue(W('sende') - .1, 'shimmer');
}

// ---------------------------------------------------------------- PER FRAME
const TINT = [1, .99, .97];
function handPos(who) {
  const [x, , z] = POS[who];
  return who === 'anne' ? V(x + .32, .95, z + .12) : V(x - .22, .42, z + .1);
}
function ballAt(t) {
  let held = 'bebek', fly = null;
  for (const [t0, a, b] of dyn.throws) {
    if (t >= t0 + .55) held = b; else if (t >= t0) { fly = [t0, a, b]; break; } else break;
  }
  if (fly) {
    const [t0, a, b] = fly, u = S((t - t0) / .55), p = handPos(a).lerp(handPos(b), u);
    p.y += Math.sin(u * Math.PI) * .55; return { p, spin: u * 8 };
  }
  return { p: handPos(held), spin: 0, held };
}
function pop(m, at, t, pos, base = 1, wob = true) {
  const k = t - at; m.visible = k >= 0; if (!m.visible) return 0;
  const s = .15 + .85 * backOut(Math.min(1, k / .2)); m.scale.setScalar(base * s); m.position.copy(pos);
  if (wob) m.rotation.z = Math.sin(k * 30) * .25 * Math.exp(-k * 7) + Math.sin(k * 2.2) * .04;
  return s;
}
export function frame(t, ctx) {
  const { cam } = ctx;
  const cp = dyn.cam.apply(cam, t);
  const A = (w, n) => W(w, n) - 2 / FPS;
  const bl = (seed, ...swaps) => blinkAt(t, seed, swaps, FPS);
  for (const m of [dyn.agu, dyn.kalp]) { m.visible = false; m.quaternion.copy(cam.quaternion); }
  const ball = ballAt(t);
  dyn.ball.position.copy(ball.p); dyn.ball.rotation.z = -ball.spin;
  // bebek: "agu" anlarında ağzı oynar, top kendisindeyken sevinir
  const B = cast.bebek; B.show(); B.place(...POS.bebek, cam, TINT); B.castFrom(dyn.sunDir, true);
  const aguNow = (t > A('agu') - .05 && t < A('agu') + .5) || (t > A('aguda') - .05 && t < A('aguda') + .5);
  const babyHas = ball.held === 'bebek';
  B.draw({ expr: aguNow || babyHas ? 'grin' : 'surprised', mouth: aguNow ? .4 + .4 * Math.abs(Math.sin(t * 16)) : 0, look: -.55, lookY: .1,
    blink: bl(1, A('agu')), armR: babyHas ? [40, 60] : [110 + 15 * Math.sin(t * 6), 40], armL: babyHas ? [60, 70] : [120 - 15 * Math.sin(t * 6), 40],
    bob: -Math.abs(Math.sin(t * 5)) * (aguNow ? 8 : 3), lit: 1, shade: '#e8dcd4', rim: { color: '#ffe2a8', a: .35 } });
  // anne: dinler, "Bu bir top!" der, sonra susup bekler
  const M = cast.anne; M.show(); M.place(...POS.anne, cam, TINT); M.castFrom(dyn.sunDir, true);
  const says = t > A('bu', 2) - .05 && t < A('gibi') + .1;
  const waits = t > A('sonra') && t < A('mükemmel');
  M.draw({ expr: says ? 'grin' : t > A('göz') ? 'laugh' : 'surprised', mouth: says ? flap(ctx.env, t) : 0, look: .6, lookY: .35,
    brow: waits ? .4 : 0, blink: bl(2, A('göz'), A('sonra')),
    armR: ball.held === 'anne' ? [55, 70] : [100, 60], armL: says ? [140, 20] : [25, 20], tilt: waits ? -6 : 0, lit: 1, shade: '#e0d6e8', rim: { color: '#ffe2a8', a: .3 } });
  // agu balonu bebeğin başının üstünde
  const head = V(POS.bebek[0] + .05, 1.02, POS.bebek[2]);
  if (t > A('agu') - .05 && t < A('minik') + .3) pop(dyn.agu, A('agu') - .05, t, head.clone().add(V(.3, .02, 0)), .8);
  if (t > A('aguda') - .05) pop(dyn.agu, A('aguda') - .05, t, head.clone().add(V(.3, .02, 0)), .8);
  // göz göze geldiklerinde kalp
  if (t > A('göz') && t < A('bu', 1)) pop(dyn.kalp, A('göz') + .2, t, V(0, 1.45, .2), 1);
  return { focus: cam.position.distanceTo(V(0, .9, .1)), coc: 3, range: 2.2, sat: 1.08, lift: [.08, .075, .07], bloom: .45, vignette: .14, contrast: 1.05,
    tint: [1.02, 1.0, .97], blur: cp.moving > .15 ? 6 : 0 };
}

// ---------------------------------------------------------------- OVERLAY (2D kartlar)
function kart(g, W_, H_, { y, h, alpha, scale = 1 }, draw) {
  const w = W_ * .82, x = (W_ - w) / 2;
  g.save(); g.globalAlpha = alpha; g.translate(W_ / 2, y + h / 2); g.scale(scale, scale); g.translate(-W_ / 2, -(y + h / 2));
  g.fillStyle = 'rgba(42,26,44,.25)'; g.beginPath(); g.roundRect(x + 8, y + 12, w, h, 36); g.fill();
  g.fillStyle = CREAM; g.strokeStyle = PLUM; g.lineWidth = 7; g.beginPath(); g.roundRect(x, y, w, h, 36); g.fill(); g.stroke();
  draw(x, y, w, h); g.restore();
}
const inOut = (t, a, b, f = .25) => Math.min(ramp(t, a, a + f), 1 - ramp(t, b - f, b));
export function overlay(g, t, ctx) {
  const Wd = ctx.W, Hd = ctx.H, A = (w, n) => W(w, n) - 2 / FPS;
  kapakYazisi(g, t, Wd, Hd, { ust: 'bebeğin', dev: 'agu', alt: 'aslında bir soru', until: dyn.hookEnd - .2, fade: .3 });
  const F = (sz, wgt = 800) => `${wgt} ${sz}px Kapak, sans-serif`;
  // 1) ver ve al
  { const a = inOut(t, A('Harvard') - .05, A('bebek', 1)); if (a > 0) kart(g, Wd, Hd, { y: Hd * .42, h: Hd * .17, alpha: a, scale: .9 + .1 * backOut(ramp(t, A('Harvard') - .05, A('Harvard') + .3)) }, (x, y, w, h) => {
    g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillStyle = TEAL; g.font = F(h * .36); g.fillText('ver ve al', Wd / 2, y + h * .4);
    g.fillStyle = PLUM; g.font = F(h * .1, 600); g.fillText('Harvard Üniversitesi Çocuk Gelişimi Merkezi', Wd / 2, y + h * .74);
  }); }
  // 2) beyindeki bağlantılar: noktalar birbirine bağlanır
  { const a0 = A('karşılıklı') - .1, a = inOut(t, a0, A('peki')); if (a > 0) kart(g, Wd, Hd, { y: Hd * .4, h: Hd * .22, alpha: a }, (x, y, w, h) => {
    const N = 14, pts = []; for (let i = 0; i < N; i++) { const r = Math.sin(i * 91.7) * .5 + .5, q = Math.sin(i * 37.3) * .5 + .5; pts.push([x + w * (.1 + .8 * r), y + h * (.15 + .5 * q)]); }
    const k = ramp(t, a0 + .2, A('besler') + .2);
    g.lineWidth = 6; g.lineCap = 'round';
    let n = 0; for (let i = 0; i < N; i++) for (let j = i + 1; j < N; j++) { const d = Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]); if (d > w * .28) continue; n++; if (n / 30 > k) continue;
      g.strokeStyle = n % 3 ? TEAL : GOLD; g.globalAlpha = a * (.6 + .4 * Math.sin(t * 6 + n)); g.beginPath(); g.moveTo(...pts[i]); g.lineTo(...pts[j]); g.stroke(); }
    g.globalAlpha = a;
    for (const [px, py] of pts) { g.fillStyle = CORAL; g.strokeStyle = PLUM; g.lineWidth = 4; g.beginPath(); g.arc(px, py, 12, 0, 6.29); g.fill(); g.stroke(); }
    g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillStyle = PLUM; g.font = F(h * .13);
    g.fillText(t > A('üstelik') ? 'dil merkezleri beslenir' : 'bağlantılar güçlenir', Wd / 2, y + h * .86);
  }); }
  // 3) üç ipucu: numaralı, üst üste birikir
  const tips = [[A('bir', 4), 'baktığı şeye sen de bak'], [A('iki'), 'gördüğünün adını söyle'], [A('üç'), 'sus, sırayı ona bırak']];
  const end = A('mükemmel');
  tips.forEach(([t0, txt], i) => {
    const a = inOut(t, t0 - .05, end + .1); if (a <= 0) return;
    const h = Hd * .07, y = Hd * .41 + i * (h + Hd * .015), s = .85 + .15 * backOut(ramp(t, t0 - .05, t0 + .25));
    kart(g, Wd, Hd, { y, h, alpha: a, scale: s }, (x, yy, w, hh) => {
      g.fillStyle = [CORAL, TEAL, GOLD][i]; g.strokeStyle = PLUM; g.lineWidth = 5; g.beginPath(); g.arc(x + hh * .62, yy + hh / 2, hh * .36, 0, 6.29); g.fill(); g.stroke();
      g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = F(hh * .42); g.fillText(String(i + 1), x + hh * .62, yy + hh * .53);
      g.fillStyle = PLUM; g.textAlign = 'left'; g.font = F(hh * .36, 700); g.fillText(txt, x + hh * 1.2, yy + hh * .53);
    });
  });
  // 4) kaynak kartı + pusula
  { const a = inOut(t, A('mükemmel') - .05, A('dahaki') - .1); if (a > 0) kart(g, Wd, Hd, { y: Hd * .46, h: Hd * .12, alpha: a }, (x, y, w, h) => {
    pusula(g, x + h * .55, y + h / 2, h * .32, { a: Math.sin(t * 2) * .3 });
    g.textAlign = 'left'; g.textBaseline = 'middle'; g.fillStyle = PLUM;
    g.font = F(h * .2); g.fillText('Kaynak:', x + h * 1.05, y + h * .3);
    g.font = F(h * .16, 600); g.fillText('Harvard Center on the', x + h * 1.05, y + h * .55); g.fillText('Developing Child, NAEYC', x + h * 1.05, y + h * .76);
  }); }
}
