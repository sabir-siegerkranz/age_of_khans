'use strict';
// ===================== PULLING A BUILDING DOWN (many at once: lands.js) =====================
A.demolish = (p, b) => { const P = W.P[p], s = G.prov[p]; modal(`<h2>Pull down the ${bName(b, s.b[b], P.rel)}?</h2><p>The whole building in ${P.name} is demolished, at every level, and its slot becomes free. ${demolishRefund(p, b)} gold is recovered from the materials.</p><p class="dim">${esc(BUILD[b].d)}</p>`, [['Demolish', () => { demolish(p, b); mapDirty = true; }], ['Keep it', null]]); };
