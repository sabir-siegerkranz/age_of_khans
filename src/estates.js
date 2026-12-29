'use strict';
// ===================== THE ESTATES: ulema, bazaar and the arts — a realm that grows upward, not outward =====================
const EST = {
  ulema: { n: 'The Ulema', d: 'Mullahs, qazis and müdərrises. Their favour keeps the towns quiet and the schools full; their anger empties the mosques of your name.' },
  bazaar: { n: 'The Bazaar', d: 'Merchants, guild masters and caravan-bashis. Their favour swells trade and fits out more caravans, safer and richer.' },
  arts: { n: 'Men of the Pen', d: 'Əhli-qələm: poets, mirzəs, xanəndəs, calligraphers, painters and master builders. A brilliant court brings prestige, loyal courtiers and learned guests.' },
};
const EST_PAY = ['Nothing', 'Modest', 'Generous', 'Lavish'], EST_PAYC = [0, 1, 2.2, 4], EST_PAYT = [0, 12, 26, 40];
function estAll() { if (!G.est) G.est = { ulema: { v: 38, pay: 1 }, bazaar: { v: 38, pay: 1 }, arts: { v: 28, pay: 0 } }; return G.est; }
function estV(k) { return G.player ? estAll()[k].v : 40; }
function estOn(f) { return f === G.player && !!G.player && !GREAT[f]; }
function estUnit(f) { let pop = 0; for (const p of provsOf(f)) pop += G.prov[p].pop; return 5 + pop / 22; } // what one step of patronage costs a season
function estCost(f) { if (!estOn(f)) return 0; const e = estAll(), u = estUnit(f); let c = 0; for (const k in EST) c += EST_PAYC[e[k].pay] * u; return c; }
function estTargetParts(k) {
  const me = G.player, e = estAll(), fs = F(me), out = [['Custom', 20]]; if (e[k].pay) out.push([EST_PAY[e[k].pay] + ' patronage', EST_PAYT[e[k].pay]]);
  const top = provsOf(me).sort((a, b) => G.prov[b].pop - G.prov[a].pop).slice(0, 5); let b = 0;
  if (k === 'ulema') { for (const p of top) b += (G.prov[p].b.faith || 0) * 2 + (G.prov[p].b.school || 0); if (b) out.push(['Mosques and madrasas of the great towns', Math.min(30, b)]); const r = ruler(me); if (r && (r.tr.includes('pious') || r.tr.includes('mystic'))) out.push(['A God-fearing ruler', 8]); if (r && r.tr.includes('drunk')) out.push(['A ruler who drinks', -10]); if (e.arts.v > 70) out.push(['The court is given to frivolity', -6]); }
  if (k === 'bazaar') { for (const p of top) b += (G.prov[p].b.market || 0) * 2 + (G.prov[p].b.port || 0) + (G.prov[p].b.works || 0); if (b) out.push(['Bazaars, harbours and workshops', Math.min(30, b)]); const tx = Math.round(taxAt(TAX_B, fs.tax)); if (tx) out.push([taxName(fs.tax) + ' taxes', tx]); if (enemiesOf(me).length) out.push(['War closes the roads', -6]); if (fs.cap >= 0 && G.prov[fs.cap].b.mint) out.push(['Our own coin', 5]); }
  if (k === 'arts') { b = (fs.cap >= 0 ? (G.prov[fs.cap].b.court || 0) * 5 : 0); for (const p of top) b += (G.prov[p].b.school || 0); if (b) out.push(['The court and the madrasas', Math.min(30, b)]); let po = 0; for (const c of charsOf(me)) if (c.tr.includes('poet') || c.tr.includes('learned')) po++; if (po) out.push(['Poets and learned men at court', Math.min(15, po * 4)]); if (e.ulema.v > 75) out.push(['The ulema frown on poets and painters', -5]); }
  for (const m of modList(me, 'est_' + k)) out.push([m.n, m.v]);
  return out;
}
function estTarget(k) { let t = 0; for (const x of estTargetParts(k)) t += x[1]; return clamp(t, 0, 100); }
function estBump(k, v) { const e = estAll(); e[k].v = clamp(e[k].v + v, 0, 100); }
// what each estate gives
function estOrder(f) { return estOn(f) ? Math.round((estV('ulema') - 40) / 6) : 0; }
function estTrade(f) { return estOn(f) ? (estV('bazaar') - 40) / 200 : 0; }
function estSchool(f) { return estOn(f) ? Math.max(-.2, (estV('ulema') - 40) / 150) : 0; }
function estKnow(f) { return estOn(f) ? Math.max(0, (estV('arts') - 40) / 25) : 0; }
function estPres(f) { return estOn(f) ? Math.max(0, (estV('arts') - 30) / 8) : 0; }
function estLoy(f) { return estOn(f) ? (estV('arts') - 40) / 5 : 0; }
// a realm no larger than its divan can govern is governed well
function compactBonus(f) { if (GREAT[f] || f === 'ind') return 0; return clamp(Math.floor(adminCap(f) - adminLoad(f)), 0, 6); }
// ---------- caravans ----------
const CARAVAN = [ // name, destination province, seasons there and back, profit low, profit high, bazaar favour needed, what it carries
  ['Tiflis', 'Tiflis', 2, .16, .30, 0, 'silk and dyes for Georgian wine and Russian cloth'],
  ['Tabriz', 'Tabriz', 2, .18, .34, 0, 'raw silk and carpets for the great bazaar'],
  ['Astrakhan', 'Astrakhan', 3, .26, .46, 25, 'silk, saffron and neft for iron and sugar'],
  ['Hamadan and Isfahan', 'Hamadan', 4, .38, .64, 40, 'horses and silk for brocade and steel'],
  ['Erzurum and Istanbul', 'Erzurum', 5, .52, .86, 50, 'silk for the looms of Bursa, paid in silver'],
  ['Bandar Abbas and India', 'Hamadan', 8, .9, 1.5, 65, 'silk and madder for indigo, spice and muslin'],
];
function caravanMax() { const me = G.player, fs = F(me); let n = 1 + (fs.cap >= 0 ? G.prov[fs.cap].b.market || 0 : 0), big = 0; for (const p of provsOf(me)) if ((G.prov[p].b.market || 0) >= 2) big++; return n + Math.floor(big / 3) + (estV('bazaar') >= 60 ? 1 : 0) + natV(me, 'cvn'); }
function caravanWhy(i) { const me = G.player, C = CARAVAN[i], o = G.prov[pid(C[1])].o; if (o !== 'ind' && o !== me && atWar(me, o)) return 'We are at war with ' + fname(o); if (estV('bazaar') < C[5]) return 'The merchants will not risk it (Bazaar favour ' + C[5] + ' needed)'; if ((G.cv || []).length >= caravanMax()) return 'No caravan-bashi is free'; return null; }
function caravanRisk(i, guard) { const C = CARAVAN[i]; let r = .05 + C[2] * .035 - estV('bazaar') / 1000 + (enemiesOf(G.player).length ? .08 : 0); if (guard) r *= .45; return clamp(r, .02, .6); }
function caravanGain(i) { const k = 1 + (estV('bazaar') - 40) / 150 + modSum(G.player, 'trade') / 2; return [CARAVAN[i][3] * k, CARAVAN[i][4] * k]; }
function caravanSend(i, gold, guard) { const fs = F(G.player), cost = Math.round(gold * (guard ? 1.1 : 1)); if (caravanWhy(i) || fs.gold < cost) return false; fs.gold -= cost; if (!G.cv) G.cv = []; G.cv.push({ d: i, g: gold, t: CARAVAN[i][2], guard: guard ? 1 : 0 }); (G.cvEv || (G.cvEv = [])).push({ k: 'out', g: gold, guard: guard ? 1 : 0 }); return true; }
function estTick() {
  const me = G.player; if (!estOn(me) || !alive(me)) return; const e = estAll();
  for (const k in EST) { e[k].v += (estTarget(k) - e[k].v) * .12; }
  if (G.cv) for (const c of G.cv.slice()) {
    if (--c.t > 0) continue; G.cv.splice(G.cv.indexOf(c), 1); const C = CARAVAN[c.d], fs = F(me);
    if (rnd() < caravanRisk(c.d, c.guard)) { const lost = Math.round(c.g * (.5 + rnd() * .5)); fs.gold += c.g - lost; estBump('bazaar', -3); (G.cvEv || (G.cvEv = [])).push({ k: 'in', g: c.g, lost: 1 }); G.pend.push({ k: 'news', t: 'A Caravan Plundered', x: `Our caravan to ${C[0]} was set upon on the road. Of ${c.g} gold in goods, ${lost} is lost${c.guard ? ' in spite of its guards' : ' — it travelled without guards'}.` }); continue; }
    const g = caravanGain(c.d), pr = g[0] + rnd() * (g[1] - g[0]), back = Math.round(c.g * (1 + pr)); fs.gold += back; estBump('bazaar', 2); (G.cvEv || (G.cvEv = [])).push({ k: 'in', g: c.g, guard: c.guard });
    let extra = ''; if (C[2] >= 4 && rnd() < .5) { const kn = 10 + C[2] * 3; if (fs.res) { fs.tp[fs.res] = (fs.tp[fs.res] || 0) + kn; checkTech(me, fs.res); } else fs.know += kn; extra = ` The merchants bring books and news from afar (+${kn} Knowledge).`; }
    if (C[2] >= 5) { fs.pres += 3; G.pend.push({ k: 'news', t: 'The Caravan Returns', x: `The caravan from ${C[0]} is home: ${c.g} gold went out, ${back} came back.${extra}` }); } else plog(`The caravan from ${C[0]} is home: ${c.g} gold went out, <b>${back}</b> came back.${extra}`, 'good');
  }
}
