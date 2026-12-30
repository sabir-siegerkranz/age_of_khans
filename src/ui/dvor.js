'use strict';
// ===================== WHAT THE OLDER WINDOWS STILL SHARE: their fit to the screen, the seal, the size of long names =====================
const DVOR_W = 1366, DVOR_H = 768; // the screen the picture was drawn for
const rulerSeal = () => { const r = ruler(G.player); return G.player === 'kar' && r && r.n === RULERS.kar[0]; }; // the seal bears the name of Pənahəli xan and is no one else's
function dvorFit() { const z = Math.min(innerWidth / DVOR_W, innerHeight / DVOR_H), s = $('mbox').style; s.setProperty('--z', z.toFixed(4)); s.setProperty('--iz', Math.max(1, 1 / z).toFixed(4)); } // --iz keeps the long texts readable in a small window
window.addEventListener('resize', dvorFit);
// the size of the letters at which a name stands whole in two lines, or in three of the smallest
const longName = n => { const fits = (w, m) => { let l = 1, x = 0; for (const t of n.split(/(?<=[\s-])/)) { const k = t.trim().length; if (k > w) return false; if (x + k > w) { l++; x = 0; } x += t.length; } return l <= m; }; return fits(11, 2) ? '' : fits(12, 2) ? 'l1' : fits(13, 2) ? 'l2' : 'l3'; };
