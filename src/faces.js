'use strict';
// ===================== FACES: painted portraits chosen for each man once and for good =====================
// POR = { id: data-url }, PORM = [{ id, people, face, age, role, expr, ruler, name }] come from src/img/por at build time. Where nothing is painted yet, the old drawing stands in.
const EXPR = { cruel: 'proud', drunk: 'merry', pious: 'pious', mystic: 'pious', just: 'firm', schemer: 'sly', greedy: 'sly', ambit: 'proud', lion: 'firm', poet: 'merry', wise: 'tired', learned: 'tired', loyal: 'firm', coward: 'tired' };
const faceHash = s => { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; };
// who he is at a glance: the pious man without a gift for war is a cleric, the trader a merchant; the rest by what each does best
function innateRole(c) { if ((c._age != null ? c._age : age(c)) < 20) return 'heir'; const t = c.tr || [], own = (c.cmd || 0) <= Math.max(c.adm || 0, c.cun || 0); if (own && t.includes('pious')) return 'mullah'; if (own && t.includes('merchant')) return 'merchant'; if (['scribe', 'mullah', 'poet', 'merchant', 'chief'].includes(c.role)) return c.role; const a = c.cmd || 0, b = c.adm || 0, d = c.cun || 0; return a >= b && a >= d ? 'general' : b >= d ? 'scribe' : 'agent'; }
const KIND = { general: ['general', 'chief'], scribe: ['scribe', 'poet'], agent: ['agent', 'courtier'], poet: ['poet'] }; // a man of the sword may wear a chief's shaggy hat, a man of the pen a poet's wound cap
const WAR = ['general', 'chief'];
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
function knownFace(c, f) { // a man history knows has his own face, once he has grown into it
  const yrs = c._age != null ? c._age : G.year - c.born, k = PORM.filter(m => m.name && ofYear(m) && (!m.ruler || m.ruler === f) && (m.name === c.n || m.name === AZ_OLD[c.n] || (m.also || []).includes(c.n))).sort((a, b) => Math.abs(a.age - yrs) - Math.abs(b.age - yrs))[0]; return k && yrs >= 16 && k.age - yrs < 15 ? k : null;
}
const BROTHERS = { p_ir_04: 'p_az_04', p_az_04: 'p_ir_04' }; // two white beards too alike to sit in one court
const GANJA = new Set(['p_az_03', 'p_az_06', 'p_az_09', 'p_az_10', 'p_az_11', 'p_az_12', 'p_az_14', 'p_az_19', 'p_az_20', 'p_az_21', 'p_az_22', 'p_az_24', 'p_az_26', 'p_ir_01', 'p_ir_03', 'p_ir_04', 'p_ir_07', 'p_ir_08', 'p_ir_10', 'p_ir_13', 'p_ir_14', 'p_ir_15']); // Karabakh and Ganja are seen side by side: each has its own faces, these are Ganja's
const PEN = ['p_az_17', 'p_az_04', 'p_az_27', 'p_ir_14', 'p_ir_16']; // a reed pen in the cap: only for a man who lives by writing, and not while he leads an army
const ofYear = (m, y = G && G.year || 1748) => !m.years || y >= m.years[0] && y <= m.years[1]; // a portrait in the dress of certain years is shown only in them
let dealing = false, greying = null, AGE = [0, 300, 900, 6000], TRADE = 1300, HAT4 = 1400; // what it costs to give a face 11 to 15, 16 to 20 or more years off; a face of another trade; a fourth hat of one kind

const inTurn = (all, f) => { const place = new Map(all.map((o, i) => [o, o.role === 'ruler' ? -2 : G.fac[f].heir === o.id ? -1 : i])); return [...all].sort((a, b) => Math.min(place.get(a), 0) - Math.min(place.get(b), 0) || (innateRole(b) === 'scribe') - (innateRole(a) === 'scribe') || (b.cmd || 0) - (a.cmd || 0) || place.get(a) - place.get(b)); };
// at sixty a man whose face is still young gets an old one, once: the older picture of the same face, or else an old man of his people and his trade. Khans, men history knows and masters keep theirs. It comes with the season after the one in which his years were first noticed, never while the book is open. face.o: it is done; face.y: the season in which it was noticed, or in which no old face was free
const OLD = 60, youngLook = (m, y) => m.age <= 45 || y >= 70 && m.age < 60; // a face of fifty will do till seventy
function growOld(f) {
  const M = PORM.filter(m => ofYear(m)), seen = o => M.filter(m => !m.ruler && m.people + m.face === o.face.k && m.role === o.face.r).sort((a, b) => b.age - a.age)[0];
  const due = charsOf(f).filter(o => o.face && !o.face.m && !o.face.o && age(o) >= OLD && o.role !== 'ruler' && !o.craft && !knownFace(o, f)).filter(o => { const m = seen(o); if (!m || !youngLook(m, age(o))) return false; if (o.face.y == null) o.face.y = G.turn; return o.face.y < G.turn; }); if (!due.length) return;
  const now = G.turn || 1; let left = 2 - charsOf(f).filter(o => o.face && o.face.o === now).length; // no more than two in a season, or the court would seem to have been changed for another
  dealing = true; try { for (const o of inTurn(due, f)) { if (left <= 0) break; const was = o.face; greying = seen(o); delete o.face; const m = pickFace(o); if (m && !youngLook(m, age(o)) && o.face) { o.face.o = now; left--; } else { o.face = was; was.y = G.turn; } } } finally { dealing = false; greying = null; }
}

function pickFace(c) { // the entry of the manifest that suits him; later in life the same face, older
  const M = PORM.filter(m => ofYear(m)), f = c.f, cul = FACTIONS[f][3], yrs = c._age != null ? c._age : age(c), near = l => l.slice().sort((a, b) => Math.abs(a.age - yrs) - Math.abs(b.age - yrs))[0];
  { const k = knownFace(c, f); if (k) return k; }
  if (c.role === 'ruler' || String(c.id).startsWith('menu_') || c.fam) { const l = M.filter(m => m.id === 'r_' + f && c.n === RULERS[f][0]); if (l.length) return near(l); }
  if (c.craft) { const m = pickMaster(c); if (m) return m; }
  if (c.face && c.alive && !dealing && yrs >= OLD) growOld(f);
  if (c.face && yrs >= 16 && !charsOf(f).some(o => o.id !== c.id && o.face && M.some(m => m.years && m.people + m.face === o.face.k && m.role === o.face.r))) { const d = M.find(m => m.years && !m.ruler && m.people === cul && m.role === c.face.r); if (d) { if (c.alive !== undefined) c.face = { k: d.people + d.face, r: d.role }; return d; } } // the fashion has changed: no wig after 1801
  if (c.face && yrs >= 16) { const l = M.filter(m => !m.ruler && m.people + m.face === c.face.k && m.role === c.face.r); if (l.length) return near(l); }
  const ex = (c.tr || []).map(t => EXPR[t]).find(Boolean), role = c.fam && yrs < 30 ? 'heir' : innateRole(c), h = faceHash(String(c.id) + c.n); let best = null, bv = -1e9;
  const near2 = { az: 'ir', ku: 'ir', nc: 'dg' }[cul], taken = {}; if (yrs < 16) { const step = y => y < 6 ? 0 : y < 13 ? 1 : 2, all = M.filter(m => m.role === 'child' && (m.sex === 'f') === !!c.girl && (m.people === cul || m.people === near2)), now = all.filter(m => step(m.age < 12 ? m.age : 13) === step(yrs)), l = now.length ? now : all; return l.length ? l[h % l.length] : null; } // a boy has a boy's face: an infant's to six, a child's to thirteen, then a youth's
  // the whole court is dealt at once, in an order that never changes: the khan, the heir, then the scribes, for whom there are the fewest faces, then the rest by their command. So a face does not depend on who is shown first
  if (c.alive !== undefined && !dealing) { const all = charsOf(f); if (all.includes(c)) { dealing = true; try { for (const o of inTurn(all, f)) if (!o.face) pickFace(o); } finally { dealing = false; } const l = c.face ? M.filter(m => !m.ruler && m.people + m.face === c.face.k && m.role === c.face.r) : []; if (l.length) return near(l); } }
  const hats = {}, looks = {}, ids = {}, tall = m => ({ brown: 'black', shag: 'furhat' })[m.hat] || m.hat, look = m => tall(m) + m.beard, men = charsOf(f).concat(G.cult && G.cult[f] ? G.cult[f].pro : []);
  for (const o of men) { if (o.id === c.id) continue; const own = knownFace(o, f), w = own || o.face && M.find(m => !m.ruler && (o.face.m ? m.id === o.face.m : m.people + m.face === o.face.k && m.role === o.face.r)); // what the others of this court look like
    const k = own ? own.people + own.face : o.face && o.face.k; if (o.face && !own) taken[k + o.face.r] = 1; if (k) taken[k] = (taken[k] || 0) + 1; if (w) ids[w.id] = 1; if (w && w.hat) { hats[tall(w)] = (hats[tall(w)] || 0) + 1; looks[look(w)] = (looks[look(w)] || 0) + 1; } }
  const az = cul === 'az', fits = m => m.role === role ? 30 : (KIND[role] || []).includes(m.role) ? 24 : m.role === 'mullah' || role === 'mullah' ? -TRADE : role === 'scribe' && ['heir', 'agent'].includes(m.role) ? (m.age < 25 ? -TRADE : m.hat === 'kulah' ? -20 : -60): WAR.includes(role) !== WAR.includes(m.role) ? -45 : 0;
  const may = M.filter(m => !(m.ruler || m.name || m.role === 'child' || isMaster(m) || (m.people !== cul && m.people !== near2)));
  // age comes first: within ten years of the man, or within fifteen when that saves the trade or a fourth hat of one kind; further only when every face nearer is taken. Men of forty leave the younger faces to the young, who have few. Never one face twice in a court, never a face of Karabakh in Ganja, never a grey beard under thirty five
  const never = m => taken[m.people + m.face + m.role] || ids[BROTHERS[m.id]] || yrs < 35 && m.beard === 'grey' || yrs < 20 && m.age > 25 || PEN.includes(m.id) && (c.army || !['scribe', 'merchant', 'poet'].includes(role));
  const alien = m => f === 'gan' && !GANJA.has(m.id) || f === 'kar' && GANJA.has(m.id); // stronger than the rest: when a court has used up its own faces, it still does not borrow its neighbour's
  const tier = m => { const g = Math.abs(m.age - yrs); return g <= 10 ? 0 : g <= 15 ? 1 : g <= 20 ? 2 : 3; };
  for (const m of may) {
    const gap = Math.abs(m.age - yrs), same = taken[m.people + m.face] || 0, v = (m.people === cul ? 60 : az ? 45 : 25) - gap * .9 - (az ? Math.max(0, gap - 16) * 4 : 0) - (never(m) ? 9000 : 0) - (alien(m) ? 20000 : 0) - (taken[m.people + m.face + m.role] ? 9000 : 0) - AGE[tier(m)] - (az && yrs >= 40 && m.age < 40 ? 250 : 0) + (az ? fits(m) : m.role === role ? 14 : 0) + (greying ? (m.age >= 60 ? 100 : 0) + (m.people === greying.people ? 120 : 0) + (tall(m) === tall(greying) ? 90 : 0) + (m.role === greying.role ? 60 : 0) : 0) + (m.years && m.role === role ? 60 : 0) + (ex && m.expr === ex ? 9 : 0) - (taken[m.people + m.face + m.role] ? az ? 260 : 90 : 0) - same * (az ? 60 : 28) - (az && m.hat === 'skull' && m.beard !== 'grey' ? 300 : 0) - (az && m.hat ? (tall(m) === 'black' ? [0, 5, 45, HAT4] : [0, 15, 50, HAT4])[Math.min(3, hats[tall(m)] || 0)] + (looks[look(m)] || 0) * 28 : 0) + (faceHash(m.id + h) % 100) / 9; if (v > bv) { bv = v; best = m; } }
  if (best && c.alive !== undefined) c.face = { k: best.people + best.face, r: best.role }; return best;
}
const drawnPortrait = portrait;
portrait = function (c) { if (typeof PORM !== 'undefined' && PORM.length) { const m = pickFace(c); if (m && POR[m.id]) return POR[m.id]; } return drawnPortrait(c); };
