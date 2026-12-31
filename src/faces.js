'use strict';
// ===================== FACES: painted portraits chosen for each man once and for good =====================
// POR = { id: data-url }, PORM = [{ id, people, face, age, role, expr, ruler, name }] come from src/img/por at build time. Where nothing is painted yet, the old drawing stands in.
const EXPR = { cruel: 'proud', drunk: 'merry', pious: 'pious', mystic: 'pious', just: 'firm', schemer: 'sly', greedy: 'sly', ambit: 'proud', lion: 'firm', poet: 'merry', wise: 'tired', learned: 'tired', loyal: 'firm', coward: 'tired' };
const faceHash = s => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
function innateRole(c) { if (['scribe', 'mullah', 'poet', 'merchant', 'chief'].includes(c.role)) return c.role; const a = c.cmd || 0, b = c.adm || 0, d = c.cun || 0; return a >= b && a >= d ? 'general' : b >= d ? 'scribe' : 'agent'; }
// a master who comes from afar is known by his dress: the portraits m_<craft>_<n>, whose role in the manifest is the craft. Where none is painted for his craft or his people, he is chosen like any other man
const CRAFT = { dervis: 'dervis', shaykh: 'dervis', asiq: 'asiq', teller: 'asiq', xanende: 'xanende', axund: 'axund', qadi: 'axund', xettat: 'xettat', alim: 'alim', munaccim: 'alim' };
const isMaster = m => m.id.startsWith('m_');
function pickMaster(c) {
  const kind = CRAFT[c.craft], l = PORM.filter(m => isMaster(m) && m.role === kind); if (!l.length || ['ge', 'ru', 'st'].includes(FACTIONS[c.f][3])) return null;
  const own = c.face && l.find(m => m.id === c.face.m); if (own) return own; // his face stays with him
  const all = G.mface || (G.mface = {}); let used = all[kind] || [], left = l.filter(m => !used.includes(m.id)); // one after another, so that no two in a row share a face
  if (!left.length) { const last = used[used.length - 1], here = cultOf(c.f).pro.map(o => o.id !== c.id && o.face && o.face.m), rest = l.filter(m => m.id !== last), free = rest.filter(m => !here.includes(m.id)); used = []; left = free.length ? free : rest.length ? rest : l; }
  const m = left[faceHash(String(c.id) + c.n) % left.length]; all[kind] = used.concat(m.id); c.face = { m: m.id, k: m.people + m.face, r: m.role }; return m;
}
function pickFace(c) { // the entry of the manifest that suits him; later in life the same face, older
  const M = PORM, f = c.f, cul = FACTIONS[f][3], yrs = c._age != null ? c._age : age(c), near = l => l.slice().sort((a, b) => Math.abs(a.age - yrs) - Math.abs(b.age - yrs))[0];
  { const l = M.filter(m => m.name && (m.name === c.n || m.name === AZ_OLD[c.n])); const k = l.length && near(l); if (k && yrs >= 16 && k.age - yrs < 15) return k; } // a man history knows has his own face, once he has grown into it
  if (c.role === 'ruler' || String(c.id).startsWith('menu_') || c.fam) { const l = M.filter(m => m.id === 'r_' + f && c.n === RULERS[f][0]); if (l.length) return near(l); }
  if (c.craft) { const m = pickMaster(c); if (m) return m; }
  if (c.face && yrs >= 16) { const l = M.filter(m => !m.ruler && m.people + m.face === c.face.k && m.role === c.face.r); if (l.length) return near(l); }
  const ex = (c.tr || []).map(t => EXPR[t]).find(Boolean), role = c.fam && yrs < 30 ? 'heir' : innateRole(c), h = faceHash(String(c.id) + c.n); let best = null, bv = -1e9;
  const near2 = { ku: 'ir', nc: 'dg' }[cul], taken = {}; if (yrs < 16) { const l = M.filter(m => m.role === 'child' && (m.people === cul || m.people === near2)); return l.length ? l[h % l.length] : null; } // a boy has a boy's face
  for (const o of charsOf(f)) if (o !== c && o.face) { taken[o.face.k + o.face.r] = 1; taken[o.face.k] = (taken[o.face.k] || 0) + 1; } if (G.cult && G.cult[f]) for (const o of G.cult[f].pro) if (o.id !== c.id && o.face) { taken[o.face.k + o.face.r] = 1; taken[o.face.k] = (taken[o.face.k] || 0) + 1; }
  for (const m of M) { if (m.ruler || m.name || m.role === 'child' || isMaster(m) || (m.people !== cul && m.people !== near2)) continue; const v = (m.people === cul ? 60 : 25) - Math.abs(m.age - yrs) * .9 + (m.role === role ? 14 : 0) + (ex && m.expr === ex ? 9 : 0) - (taken[m.people + m.face + m.role] ? 90 : 0) - (taken[m.people + m.face] || 0) * 28 + (faceHash(m.id + h) % 100) / 9; if (v > bv) { bv = v; best = m; } }
  if (best && c.alive !== undefined) c.face = { k: best.people + best.face, r: best.role }; return best;
}
const drawnPortrait = portrait;
portrait = function (c) { if (typeof PORM !== 'undefined' && PORM.length) { const m = pickFace(c); if (m && POR[m.id]) return POR[m.id]; } return drawnPortrait(c); };
