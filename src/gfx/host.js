'use strict';
// a row of numbers of host.json: written out in letters, or already opened by hostOpen
function hostNums(s, T) { if (typeof s !== 'string') return s; const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new T(u.buffer); }
// the build thins the rows out to two bytes a number and writes what is twice there once (tools/model/pack.py): here they become what they were
function hostOpen(H) {
  const go = o => { for (const k in o) { const v = o[k]; if (!v || typeof v !== 'object') continue; if (v.same) o[k] = v.same.reduce((a, q) => a[q], H); else if (v.q) { const u = hostNums(v.q, Uint16Array), f = new Float32Array(u.length), w = v.lo.length; for (let i = 0; i < u.length; i++) f[i] = v.lo[i % w] + u[i] * v.st[i % w]; o[k] = f; } else go(v); } }; go(H); return H;
}
// ===================== WARRIORS AND THEIR HORSES =====================
// The men and horses of the armies. All men of one fineness are one draw call, all horses another: each figure is a row of numbers (place, step, dress, colours), its limbs are moved in the vertex shader from a table of poses.
// Models: src/model/host.json, made by tools/model/{trot,lod,dress,camel,head,mend}.js from the owner's kit. The horse is "Bay Horse" by vinish.dev, CC BY 4.0.
const HO = { K: .7, on: 0, list: [], cr: {} };
const HO_VS = `
attribute vec4 aSi; attribute vec4 aSw; attribute float aPart; attribute vec3 aCol; attribute vec4 iA; attribute vec4 iB; attribute vec4 iC; attribute vec4 iD; attribute vec4 iE; attribute vec4 iF;
#ifdef HO_BAKED
varying vec3 vMsk;
#ifndef HO_PLAIN
attribute vec3 aMsk;
#endif
#endif
uniform highp sampler2D uAnim; varying float vPart; varying vec3 vCl; varying vec4 vC; varying vec4 vD; varying vec4 vE; varying vec4 vF; varying vec3 vOb;
mat4 hoB(float b, float row) { int x = int(b + .5) * 3, y = int(row + .5); vec4 r0 = texelFetch(uAnim, ivec2(x, y), 0), r1 = texelFetch(uAnim, ivec2(x + 1, y), 0), r2 = texelFetch(uAnim, ivec2(x + 2, y), 0); return mat4(r0.x, r1.x, r2.x, 0., r0.y, r1.y, r2.y, 0., r0.z, r1.z, r2.z, 0., r0.w, r1.w, r2.w, 1.); }
mat4 hoS(float row) { return hoB(aSi.x, row) * aSw.x + hoB(aSi.y, row) * aSw.y + hoB(aSi.z, row) * aSw.z + hoB(aSi.w, row) * aSw.w; }
mat4 hoM() { float f = fract(iA.y) * NF, a = floor(f), b = mod(a + 1., NF), k = f - a; mat4 m = hoS(iA.x * NF + a) * (1. - k) + hoS(iA.x * NF + b) * k; if (iA.w > .001) { float g = fract(iE.w) * NF, c = floor(g), e = g - c; mat4 n = hoS(iA.z * NF + c) * (1. - e) + hoS(iA.z * NF + mod(c + 1., NF)) * e; m = m * (1. - iA.w) + n * iA.w; } return m; }
bool hoBit(float w, float b) { return mod(floor(w / b + .001), 2.) > .5; }
mat3 hoLie() { float a = cos(iE.x), b = sin(iE.x), c = cos(iE.y), d = sin(iE.y); return mat3(1., 0., 0., 0., a, b, 0., -b, a) * mat3(c, d, 0., -d, c, 0., 0., 0., 1.); }
`;
// iA: clip, step, clip it fades to, how far · iB: x y z yaw · iE.w: step of the second clip
// man: iC = hat height, hat width, hat kind (0 papaq, 1 turban, 2 cocked hat, 3 shako, 4 steppe cap), what he wears (bits: 1 beard, 2 musket, 4 cartridge tubes, 8 sabre and dagger, 16 sash, 32 cross-belts, 64 epaulettes, 128 burka) · iD = coat rgb, size · iE = face, hat dye, breeches, · iF = realm's colour, richness
// camel and its pack: iC = shade of the coat · iD = coat rgb, size · iE = pitch, roll of the ground under it
// horse: iC = coat brightness, grey, cloth, - · iD = coat rgb, size · iF = realm's colour, richness
const HO_BIT = { beard: 1, gun: 2, gazyr: 4, arms: 8, sash: 16, belts: 32, epaul: 64, burka: 128 }, HO_HAT = { papaq: 0, turban: 1, tricorn: 2, shako: 3, stcap: 4 };
// the table of poses of a kind and its pictures; a pack moves with the bones of the camel
function hostPoses(kind) {
  const pk = kind.startsWith('pack'), k0 = pk ? 'camel' : kind, D = HOST[k0], K = pk ? 'pack' : kind; if (HO[K]) return HO[K]; if (pk) { const c = hostPoses('camel'); return HO.pack = { an: c.an, t: c.t, a: hostPic(HOST.packs, 1) }; }
  const an = hostNums(D.anim, Float32Array), t = new THREE.DataTexture(an, D.nb * 3, D.clips.length * D.nf, THREE.RGBAFormat, THREE.FloatType); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true;
  return HO[K] = { an, t, a: D.ta && hostPic(D.ta, 1), m: D.tm && hostPic(D.tm), n: D.tn && hostPic(D.tn) };
}
function hostPic(src, srgb) { const x = new THREE.Texture(), im = new Image(); x.colorSpace = srgb ? THREE.SRGBColorSpace : THREE.NoColorSpace; x.anisotropy = 4; HO.wait = (HO.wait || 0) + 1; im.onload = () => { x.image = im; x.needsUpdate = true; HO.wait--; reqDraw(); }; im.src = src; return x; }
function hostCrowd(kind, lv, cap, scene) {
  const pk = kind.startsWith('pack'), beast = pk || kind === 'camel', D = beast ? Object.assign({}, HOST.camel, HOST[kind]) : HOST[kind], baked = lv || beast, sheet = pk && !lv, L = lv ? D.lod[lv - 1] : D, bin = hostNums, g = new THREE.InstancedBufferGeometry(), man = kind === 'man';
  const at = (n, a, w, norm) => g.setAttribute(n, new THREE.BufferAttribute(a, w, norm)); at('position', bin(L.pos, Float32Array), 3); at('normal', bin(L.nor, Int8Array), 3, true); at('aSi', bin(L.si, Uint8Array), 4); at('aSw', bin(L.sw, Uint8Array), 4, true); at('aPart', bin(L.part, Uint8Array), 1); g.setIndex(new THREE.BufferAttribute(bin(L.idx, Uint16Array), 1));
  if (L.col) at('aCol', bin(L.col, Uint8Array), 3, true); else at('aCol', new Uint8Array(D.nv * 3).fill(255), 3, true); if (baked && L.msk) at('aMsk', bin(L.msk, Uint8Array), 3, true); if (!baked || sheet) at('uv', bin(D.uv, Float32Array), 2);
  const A = {}; for (const k of ['iA', 'iB', 'iC', 'iD', 'iE', 'iF']) { A[k] = new THREE.InstancedBufferAttribute(new Float32Array(cap * 4), 4); A[k].setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, A[k]); } g.instanceCount = 0;
  const T = hostPoses(kind);
  const P = s => D.names.indexOf(s) + '.', is = (...n) => n.map(s => 'abs(aPart - ' + P(s) + ') < .5').join(' || '), fis = (...n) => n.map(s => 'abs(vPart - ' + P(s) + ') < .5').join(' || '), un = { uAnim: { value: T.t }, tM: { value: T.m }, tP: { value: T.a } };
  const HX = `float hx = iC.w; bool gone = false; if (${man ? 'false' : is('scloth')}) gone = hx > .5; ${man ? '' : [['shabrack', 1], ['holsters', 1], ['caparison', 2], ['felt', 3], ['arch', 3], ['zin', 4]].map(q => `if (${is(q[0])}) gone = abs(hx - ${q[1]}.) > .5;`).join(' ')} if (gone) p = vec3(0., 13., 0.);`;
  // the cut of the coat, by its place on the pattern: 0 çoxa; 1 the Russian long coat with its skirts turned back; 2 the tail-coat of 1804; 3 the Ottoman jacket over wide şalvar; 4 a robe wrapped to one side (Persia, the steppe)
  const CUT = `float cut = floor(vE.z / 10. + .01), legc = vE.z - 10. * cut, cth = abs(atan(vOb.x, vOb.z - .45)), cth0 = cut < 1.5 ? mix(.3, 1.45, clamp((-.05 - vOb.y) / 3.7, 0., 1.)) : 1.75; bool coat = vPart < .5, skirt = coat && vOb.y < 1.55 && abs(vOb.x) < 3.2;
    if (skirt && (cut > .5 && cut < 2.5 && vOb.y < -.05 && cth < cth0 || cut > 2.5 && cut < 3.5 && vOb.y < .45)) discard;`;
  const pre = beast ? '' : !man ? HX : `float hk = iC.z, wr = iC.w; bool gone = false;
    if (${is('papaq')}) { p.y = mix(8.25, p.y, iC.x); p.x *= iC.y; p.z = .47 + (p.z - .47) * iC.y; gone = hk > .5; } if (${is('turban')}) gone = abs(hk - 1.) > .5; if (${is('tricorn')}) gone = abs(hk - 2.) > .5; if (${is('shako')}) gone = abs(hk - 3.) > .5; if (${is('stcap')}) gone = abs(hk - 4.) > .5;
    if (${is('beard', 'locks')}) gone = !hoBit(wr, 1.); if (aPart > ${D.names.indexOf('stock') - .5} && aPart < ${D.names.indexOf('bands') + .5}) { gone = !hoBit(wr, 2.); p.y *= 1.17; p.xz *= 1.34; } if (${is('gazyr', 'gazcap')}) gone = !hoBit(wr, 4.); if (${is('sheath', 'silver', 'hilt', 'sabre', 'sabmet', 'sabhilt')}) gone = !hoBit(wr, 8.);
    if (${is('sash')}) gone = !hoBit(wr, 16.); if (${is('belts')}) gone = !hoBit(wr, 32.); if (${is('epaul')}) gone = !hoBit(wr, 64.); if (${is('burka')}) gone = !hoBit(wr, 128.);
    if (${is('head', 'beard', 'stache', 'locks')}) { float fv = iE.x, w = 1. + .07 * sin(fv * 2.3); float lowf = smoothstep(7.5, 6.7, p.y) * smoothstep(6.3, 6.7, p.y + (aPart > 7.5 ? 1. : 0.)); p.x *= mix(w, 1. + .13 * sin(fv * 4.1 + 1.), lowf); float ns = smoothstep(.3, .05, abs(p.x)) * smoothstep(1.38, 1.6, p.z) * smoothstep(.45, .1, abs(p.y - 7.5)); p.z += ns * (.05 + .1 * sin(fv * 3.3)); p.y -= ns * .05 * sin(fv * 5.); if (${is('beard', 'locks')}) { float k = smoothstep(7.1, 6.3, p.y), l = .55 + .75 * fract(fv * .377); p.y = mix(p.y, 7.0 + (p.y - 7.0) * l, k); } }
    if (${is('legL', 'legR')}) p -= normal * .3 * smoothstep(-3.6, -2.4, p.y); // the thigh keeps under the skirt of the coat
    { float cut = floor(iE.z / 10. + .01); if ((${is('legL', 'legR')}) && cut > .5 && cut < 3.5) { float sg = p.x < 0. ? -1. : 1.; vec2 ax = vec2(sg * mix(1., 1.6, smoothstep(0., -4., p.y)), .28); float f = cut < 2.5 ? mix(1., 1.75, smoothstep(-2.6, .6, p.y)) * mix(.72, 1., smoothstep(-4.4, -3.3, p.y)) : mix(.85, 2.05, smoothstep(-4.1, -2.4, p.y)); p.xz = ax + (p.xz - ax) * f; } }
    if (gone) p = vec3(0., 5., .2);`;
  const patch = (m, depth) => { m.onBeforeCompile = sh => { Object.assign(sh.uniforms, un); sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\n#define NF ' + D.nf.toFixed(1) + (baked ? '\n#define HO_BAKED' : '') + (L.msk || !baked ? '' : '\n#define HO_PLAIN') + (beast ? '\n#define HO_LIE' : '') + '\n' + HO_VS + (sheet ? 'varying vec2 vSh;\n' : ''))
    .replace('#include <begin_vertex>', `vec3 p = position; ${pre} vOb = p; mat4 hm = hoM(); float hcs = cos(iB.w), hsn = sin(iB.w); vec3 transformed = mat3(hcs, 0., -hsn, 0., 1., 0., hsn, 0., hcs) * (${beast ? 'hoLie() * ' : ''}(hm * vec4(p, 1.)).xyz * iD.w) + iB.xyz; vPart = aPart; vCl = aCol; vC = iC; vD = iD; vE = iE; vF = iF;${sheet ? ' vSh = uv;' : ''}${baked ? L.msk ? ' vMsk = aMsk;' : ' vMsk = vec3(0., .92, 0.);' : ''}`);
    if (depth) { if (man) sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vPart; varying vec4 vE; varying vec3 vOb;').replace('#include <map_fragment>', CUT); return; } sh.vertexShader = sh.vertexShader.replace('#include <beginnormal_vertex>', `float hc0 = cos(iB.w), hs0 = sin(iB.w); vec3 objectNormal = mat3(hc0, 0., -hs0, 0., 1., 0., hs0, 0., hc0) * (${beast ? 'hoLie() * ' : ''}(mat3(hoM()) * normal)) + vec3(0., 1e-3, 0.);`);
    const extra = D.names.indexOf(man ? 'turban' : 'shabrack'), paint = pk ? (sheet ? 'if (vPart > .5) { vec2 q = vSh, dx = vec2(dFdx(q.x), dFdy(q.x)); float bk = floor(q.x / 64. + .25), u = q.x - bk * 64.; vec2 g = vec2((clamp(fract(u), .004, .996) + bk) * .5, 1. - fract(q.y)), gx = dFdx(vSh) * vec2(.5, -1.), gy = dFdy(vSh) * vec2(.5, -1.); diffuseColor.rgb = pow(textureGrad(tP, g, gx, gy).rgb, vec3(1.)); }' : '')
      : beast ? `if (vPart < .5) { vec3 lin = diffuseColor.rgb; float sh = max(.05, dot(lin, vec3(.333)) / .31), so = .6 + .5 * min(sh, 1.6); /* the dark of the hump and the head is a shade on the wool, not black */ diffuseColor.rgb = vD.rgb * so * mix(vec3(1.), lin / .31 / sh, .35) * vC.x * (.93 + .07 * sin(vOb.x * 5.1 + sin(vOb.z * 3.3) * 2.) * sin(vOb.y * 4.3)); }`
      : man ? `float kc = smoothstep(.70, .85, mk.r), kb = smoothstep(.22, .38, mk.r) * (1. - kc); if (vPart > ${extra - .5}) { kc = kb = 0.; }
        ${CUT}
        vec3 trim = mix(vF.rgb, mix(vec3(.60, .42, .15), vec3(.631, .352, .051), vF.w), .35 + .65 * vF.w), over = vec3(0.); float ov = 0., fr = vOb.z > .6 ? 1. : 0., ax = abs(vOb.x);
        if (coat) { if (!hoBit(vC.w, 4.) && vOb.z > .7 && ax > .25 && ax < 1.75 && vOb.y > 3.5 && vOb.y < 5.05) { kc = 1.; kb = 0.; lm = .5; } /* no cartridge tubes: no pockets for them either */
          if (!hoBit(vC.w, 8.) && vOb.y < 3.) lm = mix(lm, .44, smoothstep(.22, .06, lm)); // where the sabre lay the painted cloth is black: without a sabre it is cloth like the rest
          if (skirt) { kb = 0.; kc = 1.; if (vOb.y < -3.7 || ax < .5 && fr > .5) lm = .5; }
          float hem = smoothstep(-3.93, -3.97, vOb.y) * smoothstep(-4.27, -4.23, vOb.y);
          if (cut < .5 && skirt) { ov = max(hem, fr * smoothstep(.07, .1, ax) * smoothstep(.31, .28, ax)); over = trim; if (fr > .5 && ax < .035) { ov = 1.; over = vec3(.02); } }
          else if (cut > .5 && cut < 2.5) { if (skirt && vOb.y < -.05) { float w = cut < 1.5 ? .1 + .75 * clamp((-.05 - vOb.y) / 3.7, 0., 1.) : .12, d = (cth - cth0) * 1.9; ov = smoothstep(w + .03, w - .03, d); over = vec3(.42, .06, .05); } if (ax > 4.0) { ov = 1.; over = vec3(.42, .06, .05); } else if (kb > .5 && vOb.y > 1.5) { ov = 1.; over = vec3(.62, .60, .53) * (lm / .5); } }
          else if (cut < 3.5 && cut > 2.5) { ov = max(smoothstep(.75, .71, vOb.y) * (skirt ? 1. : 0.), smoothstep(4.12, 4.16, ax) * smoothstep(4.5, 4.46, ax)); over = trim; }
          else if (cut > 3.5) { if (vOb.y > 1.5 && fr > .5 && ax < 1.3) { kb = 0.; kc = 1.; lm = .5; } float sx = vOb.y > 1.8 ? mix(1., -.35, clamp((vOb.y - 1.8) / 4.6, 0., 1.)) : 1., e = abs(vOb.x - sx); ov = max(hem, fr * smoothstep(.17, .14, e)); over = trim; if (fr > .5 && vOb.y < 1.8 && abs(vOb.x - sx + .2) < .025) { ov = 1.; over = vec3(.02); } } }
        float wear = .93 + .14 * fract(sin(dot(floor(vOb * 1.7), vec3(12.9, 78.2, 37.7))) * 43758.5) * .5;
        diffuseColor.rgb = mix(diffuseColor.rgb, vD.rgb * (lm / .5) * wear, kc); diffuseColor.rgb = mix(diffuseColor.rgb, vF.rgb * (lm / .5), kb);
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.30, .24, .17) * (lm / .6), kc * .42 * smoothstep(-1.2, -4.6, vOb.y) * (1. - vF.w * .7));
        diffuseColor.rgb = mix(diffuseColor.rgb, over * wear, ov); if (cut > .5 && cut < 2.5 && (${fis('collar')})) diffuseColor.rgb = vec3(.42, .06, .05); if (cut > 2.5 && cut < 3.5 && (${fis('bootL', 'bootR')})) diffuseColor.rgb = vec3(.36, .07, .04) * (.5 + lm * 4.);
        if (${fis('papaq')}) { vec3 dye = vE.y < .5 ? vec3(1.) : vE.y < 1.5 ? vec3(17., 16.2, 15.) : vE.y < 2.5 ? vec3(5.2, 3.6, 2.4) : vec3(9., 8.6, 8.2); diffuseColor.rgb = vE.y < .5 ? diffuseColor.rgb : dye * lm; }
        if (${fis('head', 'handL', 'handR')}) { float t = fract(vE.x * .618); diffuseColor.rgb *= mix(vec3(1.62, 1.72, 1.8), vec3(1.2, 1.2, 1.18), t); }
        if (${fis('beard', 'stache', 'locks')}) { float t = fract(vE.x * .271 + .1); diffuseColor.rgb = t < .5 ? diffuseColor.rgb * .8 : t < .7 ? diffuseColor.rgb * vec3(2.2, 1.7, 1.3) : t < .86 ? vec3(lm * 9.) : diffuseColor.rgb * vec3(4., 1.7, .9); }
        if (${fis('legL', 'legR')}) { if (legc > .5) diffuseColor.rgb = (legc < 1.5 ? vec3(.74, .72, .66) : legc < 2.5 ? vF.rgb * .75 : vec3(.16, .2, .34)) * (.75 + lm * 1.2); }
        if (${fis('burka')}) diffuseColor.rgb *= 1.9;
        if (${fis('stock')}) diffuseColor.rgb = vec3(.30, .15, .065) * (.7 + lm * 3.); if (${fis('barrel')}) diffuseColor.rgb = vec3(.15, .155, .165); if (${fis('bands')}) diffuseColor.rgb = vec3(.34, .27, .15); // a musket must be told from a stick at a glance
        if (${fis('sash')}) diffuseColor.rgb = mix(vF.rgb, vec3(.8, .66, .36), smoothstep(.55, .8, sin(vOb.y * 14. + vOb.x * 3.)) * .5) * (.82 + .18 * sin(vOb.y * 22.));
        if (${fis('turban', 'belts', 'stcap', 'burka')}) diffuseColor.rgb *= .93 + .07 * sin(vOb.x * 19. + vOb.y * 13.) * sin(vOb.z * 17.);`
      : `if (vPart < .5) { vec3 gr = vD.rgb * (.62 + min(lm, .16) * 2.4); float dap = .5 + .5 * sin(vOb.x * 3.1 + sin(vOb.z * 2.3) * 1.7) * sin(vOb.y * 2.9 + sin(vOb.z * 1.9)); gr *= mix(vec3(1.), vec3(.86, .84, .82), smoothstep(.35, .9, dap) * smoothstep(8., 12., vOb.y) * .5); gr = mix(gr, vec3(.52, .43, .32), .5 * smoothstep(6.5, .8, vOb.y)); diffuseColor.rgb = mix(mix(vec3(lm), diffuseColor.rgb, .55) * vD.rgb * vC.x * .75, gr * .8, vC.y); }
        if (${fis('hair')}) diffuseColor.rgb = mix(diffuseColor.rgb * 1.3, vD.rgb * (.30 + lm * 7.), vC.y * .85);
        if (${fis('scloth')}) diffuseColor.rgb = mix(diffuseColor.rgb, vF.rgb * (.55 + lm * 1.5), vC.z);
        if (${fis('arch', 'holsters')}) diffuseColor.rgb = pow(vCl, vec3(2.2));
        if (${fis('shabrack', 'caparison', 'felt', 'zin')}) { float L = ${'abs(vPart - ' + P('felt') + ') < .5 ? 6.8 : 9.2'}, len = vCl.z * 10.2, e = min(min(vCl.x, 1. - vCl.x) * L, (1. - vCl.y) * len); vec2 q = vec2(vCl.x * L, vCl.y * len); vec3 gold = vec3(.62, .43, .15);
          if (${fis('shabrack')}) { diffuseColor.rgb = e < .42 ? vec3(.40, .06, .05) : e < .58 ? vec3(.72, .69, .6) : vec3(.02, .075, .045); }
          else if (${fis('caparison')}) { if ((1. - vCl.y) * len < .4 && sin(q.x * 26.) < -.2) discard; vec2 c = fract(q / 1.25) - .5; float r = length(c), fl = smoothstep(.05, .0, abs(r - .26 - .07 * cos(atan(c.y, c.x) * 6.))); diffuseColor.rgb = e < .4 ? gold : e < .52 ? vec3(.10, .02, .02) : e < 1.05 ? mix(gold, vec3(.05, .14, .22), step(.0, sin((q.x + q.y) * 9.) * sin((q.x - q.y) * 9.))) : e < 1.17 ? gold : mix(vec3(.34, .035, .04), gold, fl); }
          else if (${fis('felt')}) { vec2 c = q - vec2(3.4, floor(q.y / 2.4) * 2.4 + 1.2); float a = atan(c.y, c.x), r = length(c), sp = step(.0, sin(a * 2. + r * 5.)) * step(r, 1.); diffuseColor.rgb = e < .3 ? vec3(.36, .06, .05) : e > .5 && e < .65 ? vec3(.06, .11, .24) : mix(vec3(.58, .52, .42), vec3(.36, .06, .05), sp); }
          else { vec2 c = fract(q / .9 + vec2(step(1., mod(q.y / .9, 2.)) * .5, 0.)) - .5; c.x += c.y * c.y * 1.2; float bt = smoothstep(.24, .2, length(c * vec2(1.5, 1.))); diffuseColor.rgb = e < .16 ? vec3(.05, .05, .08) : e < .5 ? mix(gold, vec3(.40, .05, .05), step(.3, abs(fract((q.x + q.y) * 1.3) - .5) * 1.6)) : e < .62 ? vec3(.05, .05, .08) : mix(vF.rgb * .8, gold, bt); } diffuseColor.rgb *= .92 + .08 * sin(q.x * 40.) * sin(q.y * 40.); }`;
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vPart; varying vec3 vCl; varying vec4 vC; varying vec4 vD; varying vec4 vE; varying vec4 vF; varying vec3 vOb; bool hoBit(float w, float b) { return mod(floor(w / b + .001), 2.) > .5; }' + (baked ? ' varying vec3 vMsk;' + (sheet ? ' varying vec2 vSh; uniform sampler2D tP;' : '') : ' uniform sampler2D tM;'))
      .replace('#include <map_fragment>', (baked ? 'vec3 mk = vMsk; diffuseColor.rgb = pow(vCl, vec3(2.2));' : `#include <map_fragment>\nvec3 mk = texture2D(tM, vMapUv).rgb; if (vPart > ${extra - .5}) { mk = vec3(0., .8, 0.); diffuseColor.rgb = pow(vCl, vec3(2.2)); }`) + ' float lm = dot(diffuseColor.rgb, vec3(.3, .59, .11)); ' + paint)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(mk.g, ' + (man ? '.4' : '.62') + ', 1.);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = mk.b * .3;'); // there is no picture of the sky for metal to mirror, so it must keep a colour of its own
    sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `outgoingLight += reflectedLight.indirectDiffuse * vec3(1.15, 1., .8) * ${beast ? '.9' : man ? `((${fis('head', 'beard', 'stache', 'locks', 'papaq')}) ? .12 : .55)` : '.3'};\n` /* the bright ground throws light back on the shaded side; it goes with the sky, so nights stay dark; faces and sheepskin keep their depth */ + RIM_GLSL(man ? '1.' : `(${fis('hair')}) ? .3 : 1.`) + 'if (!(dot(outgoingLight, vec3(1.)) < 60.)) outgoingLight = diffuseColor.rgb; outgoingLight = clamp(outgoingLight, vec3(0.), vec3(8.));\n#include <opaque_fragment>'); // a hair card seen edge-on has no normal: such a point once glowed white
    }; m.customProgramCacheKey = () => 'host' + (pk ? 'pack' : kind) + (lv ? 1 : 0) + (depth ? 'd' : 'c'); return m; };
  const mat = patch(new THREE.MeshStandardMaterial(baked ? { side: THREE.DoubleSide } : { map: T.a, normalMap: T.n, side: THREE.DoubleSide })); if (!baked) mat.normalScale.set(1.2, 1.2);
  const me = new THREE.Mesh(g, mat); me.customDepthMaterial = patch(new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }), 1); me.castShadow = me.receiveShadow = true; me.frustumCulled = false; me.visible = false; me.matrixAutoUpdate = false; (scene || HO.scene).add(me); return { me, g, A, cap, n: 0, base: 0, D };
}
const hostClip = (kind, c) => HOST[kind.startsWith('pack') ? 'camel' : kind].clips.indexOf(c);
// where a point fixed to a bone comes to, at step ph of a clip (model units): the hand that holds the standard
function hostBone(kind, clip, ph, b, p) { const D = HOST[kind], F = hostPoses(kind).an, NF = D.nf, t = ((ph % 1) + 1) % 1 * NF, f = Math.floor(t), u = t - f, q = [0, 0, 0]; for (const [r, w] of [[f, 1 - u], [(f + 1) % NF, u]]) { const o = ((hostClip(kind, clip) * NF + r) * D.nb + b) * 12; for (let i = 0; i < 3; i++) q[i] += w * (F[o + i * 4] * p[0] + F[o + i * 4 + 1] * p[1] + F[o + i * 4 + 2] * p[2] + F[o + i * 4 + 3]); } return q; }
function hostBegin() { for (const k in HO.cr) HO.cr[k].n = 0; }
function hostAdd(kind, lv, q) { const key = kind + lv; let c = HO.cr[key]; if (!c || c.n >= c.cap) { if (c) { const o = c; HO.scene.remove(o.me); o.g.dispose(); c = HO.cr[key] = hostCrowd(kind, lv, o.cap * 2); for (const k in o.A) c.A[k].array.set(o.A[k].array); c.n = o.n; } else c = HO.cr[key] = hostCrowd(kind, lv, 64); } const i = c.n++ * 4; for (const k in q) { const a = c.A[k].array, v = q[k]; a[i] = v[0]; a[i + 1] = v[1]; a[i + 2] = v[2]; a[i + 3] = v[3]; } }
function hostEnd(armies) { for (const k in HO.cr) { const c = HO.cr[k]; c.g.instanceCount = c.n; if (armies) c.base = c.n; /* the men of the armies come first, those of the roads after them */ c.me.visible = c.n > 0 && (k.slice(-1) !== '0' || !HO.wait); if (c.n) for (const a in c.A) { c.A[a].clearUpdateRanges && c.A[a].clearUpdateRanges(); c.A[a].addUpdateRange && c.A[a].addUpdateRange(0, c.n * 4); c.A[a].needsUpdate = true; } } }
// ---------- who wears what ----------
const HO_COAT = [[1, 1, 1], [.55, .5, .5], [1.5, 1.35, 1.1], [1.25, .95, .7], [.8, .72, .66]];
const HO_BROWN = [0x5a3b2a, 0x76603f, 0x6b4a34, 0x4c4a36, 0x85776a].map(h => new THREE.Color(h));
// what tells one face from another: skin, the colour of the beard, the width of the head and of the jaw, the nose (the same reckoning as in the paint below)
const faceSigns = f => { const t = (f * .271 + .1) % 1; return [2.2 * ((f * .618) % 1), t < .5 ? 0 : t < .7 ? 1 : t < .86 ? 2 : 1.5, .5 * Math.sin(f * 2.3), .6 * Math.sin(f * 4.1 + 1), .4 * Math.sin(f * 3.3)]; }, faceFar = (a, b) => { const p = faceSigns(a), q = faceSigns(b); return Math.hypot(...p.map((v, i) => v - q[i])); };
// three faces for three men who stand together: to the first the two least like him and one another
function hostFaces(a) { const M = HO.fc || (HO.fc = {}); if (M[a]) return M[a]; let best = null, d = -1; for (let b = 0; b < 23; b++) for (let c = 0; c < 23; c++) { const m = Math.min(faceFar(a, b), faceFar(a, c), faceFar(b, c)); if (m > d) { d = m; best = [a, b, c]; } } return M[a] = best; }
// the dress of a man: role lead | bear | man, v picks among his fellows
function hostDress(f, role, v) {
  const key = f + role + v + figWhen(f); if (HO.dr && HO.dr[key]) return HO.dr[key]; const cul = FACTIONS[f][3], era = figEra(), realm = new THREE.Color(FACTIONS[f][1]), B = HO_BIT, lead = role === 'lead', o = { hat: 0, hh: 1, hw: 1, dye: 0, legs: 0, wear: B.beard | B.arms, coat: HO_BROWN[(v * 3 + f.charCodeAt(1)) % HO_BROWN.length].clone(), realm: realm.clone(), rich: lead ? 1 : 0, face: hostFaces((f.charCodeAt(0) * 7 + f.charCodeAt(2) * 3 + v * 5 + 2) % 23)[lead ? 0 : role === 'bear' ? 1 : 2] };
  { const h = {}; o.realm.getHSL(h); o.realm.setHSL(h.h, Math.min(h.s, .46), clamp(h.l, .2, .34)); } // madder, indigo, weld: dyes, not paints
  if (cul === 'ru') { o.hat = era < 3 ? HO_HAT.tricorn : HO_HAT.shako; o.wear = B.belts | (lead ? B.epaul | B.arms : 0); o.coat = new THREE.Color(0x1f4a33); o.realm = new THREE.Color(role === 'man' ? 0x9a2a22 : 0xb8b2a0); o.legs = 1; o.cut = era < 3 ? 1 : 2; o.gear = 1; }
  else if (cul === 'ot') { o.hat = HO_HAT.turban; o.wear |= B.sash; o.coat = lead ? new THREE.Color(0x7a1d1d) : [0x24406a, 0x76603f, 0x3c5a3a].map(h => new THREE.Color(h))[v % 3]; o.legs = 3; o.cut = 3; o.gear = 2; o.realm = new THREE.Color(0x9c7a32); }
  else if (cul === 'ku') { o.hat = HO_HAT.turban; o.wear |= B.sash; o.legs = 2; o.cut = 3; if (lead) o.coat = new THREE.Color(0x6a1a28); }
  else if (cul === 'ir') { o.cut = 4; o.gear = 4; o.hh = 1.75; o.hw = .9; o.wear |= B.sash; if (lead) o.coat = new THREE.Color(0x6a1a28); }
  else if (cul === 'st') { o.cut = 4; o.gear = 3; o.hat = HO_HAT.stcap; o.wear |= B.sash; o.wear &= ~(role === 'lead' ? 0 : B.beard); o.coat = lead ? new THREE.Color(0x27466e) : o.coat; }
  else if (cul === 'ge') { o.hh = .82; o.hw = 1.0; o.dye = lead ? 3 : 0; if (era > 0) o.wear |= B.gazyr; o.coat = lead ? new THREE.Color(0x3a1a2e) : o.coat; }
  else if (cul === 'dg' || cul === 'nc') { o.hh = .95; o.hw = 1.2; o.dye = lead ? 1 : [0, 2, 3][v % 3]; o.wear |= B.gazyr; if (lead || v % 3 === 1) o.wear |= B.burka; o.coat = lead ? new THREE.Color(0xb9ae98) : o.coat; }
  else { o.wear |= B.gazyr; o.dye = lead ? 3 : 0; o.hh = lead ? 1.22 : 1 + (v % 3) * .06; if (lead) o.coat = new THREE.Color(0x5e1219); } // the general in dark madder under a tall grey hat; whose he is, the flag and the vest tell
  if (role === 'man' && figSarbaz(f)) { o.hh = 1.6; o.hw = .92; o.dye = 0; o.wear = B.belts; o.coat = new THREE.Color(0x27406e); o.legs = 1; }
  if (role === 'bear' && cul !== 'ru') { o.coat = new THREE.Color(cul === 'st' ? 0x23402f : cul === 'ot' ? 0x4f3a22 : 0x24344f); if (o.face % 2) o.wear &= ~B.beard; } // the bearer in dark blue; green or brown where the general or the third man may wear blue
  return (HO.dr || (HO.dr = {}))[key] = o;
}
// one figure: x, z in the army's own frame; mounted or on foot; ph the distance gone in model units, mv 0 standing … 1 marching
function hostFigure(U, lv, X, Y, Z, th, k, spec, dist, mv, now) {
  const D = spec.dress, s = k * HO.K, cs = Math.cos(th), sn = Math.sin(th), x = X + spec.x * k * cs + spec.z * k * sn, z = Z - spec.x * k * sn + spec.z * k * cs, y = Y, t = now / 1000 * (GFX.anim ? 1 : 0), idle = t * (spec.horse ? .2 : .16) + spec.ph, go = spec.horse ? 'ht' : 'mc', step = spec.ph + dist / (HOST.stride[spec.horse ? 2 : 0] * HO.K);
  const a = (kind, c, st) => mv < .02 ? [hostClip(kind, st), idle, 0, 0] : [hostClip(kind, c), step, hostClip(kind, st), 1 - mv], up = spec.up ? 'l' : 'r';
  let wear = D.wear | (spec.gun ? HO_BIT.gun : 0); if (spec.horse) wear &= ~HO_BIT.sash | (D.wear & HO_BIT.sash);
  hostAdd('man', lv, { iA: spec.horse ? a('man', up + 't', up + 's') : a('man', 'mc', 'mi'), iB: [x, y, z, th], iC: [D.hh, D.hw, D.hat, wear], iD: [D.coat.r, D.coat.g, D.coat.b, s], iE: [D.face, D.dye, D.legs + 10 * (D.cut || 0), idle], iF: [D.realm.r, D.realm.g, D.realm.b, D.rich] });
  if (spec.horse) { const w = spec.lead, c = w ? [.86, .82, .74] : HO_COAT[spec.coat % HO_COAT.length]; hostAdd('horse', lv, { iA: a('horse', go, 'hs'), iB: [x, y, z, th], iC: [w ? 1 : .8 + (spec.coat % 3) * .15, w ? 1 : 0, .8, D.gear || 0], iD: [c[0], c[1], c[2], s], iE: [0, 0, 0, idle], iF: [D.realm.r, D.realm.g, D.realm.b, D.rich] }); }
  if (spec.up) { const h = HOST.hand, p = hostBone('man', 'lt', step, h.i, h.p), q = hostBone('man', 'ls', idle, h.i, h.p); U.hand = [0, 1, 2].map(i => (p[i] * mv + q[i] * (1 - mv)) * HO.K + [spec.x, 0, spec.z][i]); }
}
