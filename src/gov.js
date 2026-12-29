'use strict';
// ===================== GOVERNMENT: peoples, taxes, ranks, provinces above provinces =====================
// The people of a district: that of the house which held it in 1748; free districts take after the neighbours they have most of.
function peopleOf(p) {
  if (!W.ppl) {
    const N = W.P.length, a = W.ppl = new Array(N).fill(null); for (let i = 0; i < N; i++) if (W.P[i].o0 !== 'ind') a[i] = FACTIONS[W.P[i].o0][3];
    for (let pass = 0; pass < 12; pass++) { let left = 0; const add = []; for (let i = 0; i < N; i++) { if (a[i]) continue; const n = {}; let best = null; for (const q of W.P[i].adj) if (a[q]) { n[a[q]] = (n[a[q]] || 0) + 1; if (!best || n[a[q]] > n[best]) best = a[q]; } if (best) add.push([i, best]); else left++; } for (const x of add) a[x[0]] = x[1]; if (!left) break; }
    for (let i = 0; i < N; i++) if (!a[i]) a[i] = W.P[i].rel === 'ch' || W.P[i].rel === 'ar' ? 'ge' : 'az';
  }
  return W.ppl[p];
}
// Azerbaijani khanates are one people to each other; so are the two steppe hordes, the Georgian houses, and so on: the code of the people is all that counts.
function ownPeople(f, p) { return peopleOf(p) === FACTIONS[f][3]; }
if (typeof module !== 'undefined') module.exports = {};
