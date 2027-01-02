'use strict';
// ===================== THE DAY GOING ROUND: morning, noon, a golden evening, blue dusk, a moonlit night with lamps in the windows =====================
// One round takes DAY_LEN seconds of play, most of it daylight; the night is short and bright enough to play by. It stands still when animation is switched off.
const DAY_LEN = 540, DAY = { p: .16, last: 0, fix: null, night: { value: 0 } };
// [moment, height of the sun (rad), its bearing, its colour, its strength, strength of the sky's light, colour of the sky's light, grading, haze, lamps]
const DAY_KEYS = [
  [0, .4, -.75, [1, .82, .6], .82, .95, [.86, .9, 1], [1.05, .99, .92], [.8, .72, .66], .1],
  [.1, .46, -.5, [1, .9, .74], 1, 1, [1, 1, 1], [1.06, .99, .9], [1, .97, .92], 0], // the common light of the game: a warm day, the sun already leaning
  [.33, .46, -.02, [1, .9, .74], 1, 1, [1, 1, 1], [1.06, .99, .9], [1, .97, .92], 0],
  [.37, .6, .07, [1, .96, .88], 1, 1, [1, 1, 1], [1, 1, 1], [1, 1, 1], 0], // noon, short
  [.41, .6, .16, [1, .96, .88], 1, 1, [1, 1, 1], [1, 1, 1], [1, 1, 1], 0],
  [.45, .46, .25, [1, .9, .74], 1, 1, [1, 1, 1], [1.06, .99, .9], [1, .97, .92], 0],
  [.55, .44, .5, [1, .87, .68], 1, .98, [1, .98, .99], [1.06, .99, .9], [1.02, .95, .86], .03],
  [.64, .38, .75, [1, .72, .42], 1.04, .86, [.95, .88, .95], [1.07, .97, .84], [1.15, .82, .55], .25],
  [.72, .3, .95, [1, .52, .36], .6, .82, [.62, .62, 1], [1.02, .94, 1.02], [.85, .6, .7], .8],
  [.765, .3, 1.02, [.7, .4, .5], .04, .72, [.5, .56, .95], [.93, .94, 1.1], [.5, .5, .75], 1],
  [.775, .62, -.6, [.5, .62, 1], .04, .7, [.46, .54, .95], [.92, .94, 1.12], [.45, .5, .75], 1],
  [.83, .66, -.45, [.45, .62, 1], .5, .82, [.32, .46, 1], [.88, .95, 1.16], [.36, .44, .7], 1],
  [.92, .66, -.2, [.45, .62, 1], .46, .82, [.32, .46, 1], [.88, .95, 1.16], [.36, .44, .7], 1],
  [.955, .6, -.1, [.6, .6, .85], .04, .74, [.6, .62, .92], [.95, .95, 1.08], [.6, .56, .66], .7],
  [.962, .3, -.95, [1, .6, .45], .05, .76, [.66, .66, .92], [.98, .95, 1.05], [.75, .62, .62], .6],
  [1, .4, -.75, [1, .82, .6], .82, .95, [.86, .9, 1], [1.05, .99, .93], [.8, .72, .66], .1]];
// over snow the warmth of the day is halved: the light of noon is mixed in, or the snow turns pinkish and grey
const DAY_SNOW = { 1: .4, 3: [1, .93, .82], 7: [1, 1, 1], 8: [1, 1, 1] };
function paleMat(m) { (DAY.pale || (DAY.pale = [])).push(m); return m; }
const DAY_AZ = Math.atan2(.44, -.62);
function dayUpdate(now) {
  const dt = Math.min(.2, Math.max(0, (now - DAY.last) / 1000)); DAY.last = now; if (DAY.fix != null) DAY.p = DAY.fix; else if (GFX.anim) DAY.p = (DAY.p + dt / DAY_LEN) % 1;
  const p = DAY.p, B = GFX.base; if (!B) return; let i = 0; while (i < DAY_KEYS.length - 2 && DAY_KEYS[i + 1][0] <= p) i++;
  const a = DAY_KEYS[i], b = DAY_KEYS[i + 1], t = clamp((p - a[0]) / (b[0] - a[0]), 0, 1), L = k => a[k] + (b[k] - a[k]) * t, cold = TR.uni.uSnow.value * .5 * clamp(Math.min(p / .1, (.64 - p) / .09), 0, 1), V3 = (k, q) => { const v = a[k][q] + (b[k][q] - a[k][q]) * t; return cold && DAY_SNOW[k] ? v + (DAY_SNOW[k][q] - v) * cold : v; };
  const el = L(1) + (DAY_SNOW[1] - L(1)) * cold, az = DAY_AZ + L(2) * .6; SUN_DIR.set(Math.cos(az) * Math.cos(el), Math.sin(el), Math.sin(az) * Math.cos(el));
  const k = L(4), h = L(5); GFX.sun.intensity = B.si * k; GFX.sun.color.setRGB(B.sc.r * V3(3, 0), B.sc.g * V3(3, 1), B.sc.b * V3(3, 2)); GFX.hemi.intensity = B.hi * h; GFX.hemi.color.setRGB(B.hc.r * V3(6, 0), B.hc.g * V3(6, 1), B.hc.b * V3(6, 2)); DAY.night.value = L(9);
  const sky = GFX.scene.background, lum = .25 + .75 * clamp(k * .6 + h * .5, 0, 1); sky.setRGB(B.sky.r * V3(8, 0) * lum, B.sky.g * V3(8, 1) * lum, B.sky.b * V3(8, 2) * lum); GFX.scene.fog.color.copy(sky);
  for (const m of DAY.pale || (DAY.pale = [])) m.color.setScalar(.35 + .65 * clamp(k + h * .2, 0, 1)); // smoke and dust are not lamps: they dim with the light
  TR.waterU.uSunDir.value.copy(SUN_DIR); if (PR.riverU) PR.riverU.uSunDir.value.copy(SUN_DIR); const wl = clamp(.18 + .82 * Math.min(1, k * .75 + h * .25 - .1), .2, 1), T = B.wt; TR.waterU.uTint.value.set(T[0] * wl * V3(8, 0) ** .3, T[1] * wl * V3(8, 1) ** .3, T[2] * wl * V3(8, 2) ** .15); if (PR.riverU) PR.riverU.uTint.value.copy(TR.waterU.uTint.value);
  if (POST.on) { const u = POST.mOut.uniforms; u.uSun.value.copy(SUN_DIR); u.uTone.value.set(B.tone[0] * V3(7, 0), B.tone[1] * V3(7, 1), B.tone[2] * V3(7, 2)); u.uHaze.value.set(B.haze[0] * V3(8, 0) * lum, B.haze[1] * V3(8, 1) * lum, B.haze[2] * V3(8, 2) * lum); u.uGlow.value = .55 + .35 * L(9); }
}
