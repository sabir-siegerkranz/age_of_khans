'use strict';
// ===================== THE ESTATES: whole classes of people, each with its own wants =====================
// Persons of learning and art are not an estate: they live in culture.js.
const EST = {
  ulema: { n: 'The Ulema', d: 'Men of religion. Content, they keep the towns quiet and the schools full; angered, they preach against the court.', likes: ['faith', 'school'] },
  bazaar: { n: 'The Merchants', d: 'Traders and caravan-bashis. Content, they swell trade and fit out more caravans, safer and richer.', likes: ['market', 'port'] },
  crafts: { n: 'The Craftsmen', d: 'Guilds of weavers, dyers, smiths and potters. Content, the villages that make goods bring more; angered, they bring less.', likes: ['works', 'market'] },
  nobles: { n: 'Beys and Aghas', d: 'The nobility that rides to war. Content, their horsemen come cheaper and the army costs less; angered, they are slow to come and may rise.', likes: ['stable', 'barracks'] },
  others: { n: 'People of Other Faiths', d: 'Those who do not pray as the ruler does. Content, they pay more and bear his rule lightly; angered, they look to his neighbours.', likes: [] },
};
const EST_NAMES = { // what each people calls them
  az: { nobles: 'Beys and Aghas', crafts: 'The Guilds (Əsnaf)', bazaar: 'The Bazaar' }, ir: { nobles: 'Khans of the Tribes', crafts: 'The Guilds (Asnaf)', bazaar: 'The Bazaar' }, ku: { nobles: 'Tribal Aghas', crafts: 'The Guilds', bazaar: 'The Bazaar' },
  ge: { ulema: 'The Church', nobles: 'Princes and Aznaurs', crafts: 'The Amkars (guilds)' }, dg: { nobles: 'Beks and Uzdens', crafts: 'Armourers and Silversmiths' }, nc: { nobles: 'Princes and Uorks', crafts: 'Village Masters' }, st: { nobles: 'Murzas', crafts: 'Masters of the Ulus' },
};
function estName(f, k) { if (f === 'tal' && k === 'nobles') return 'Talysh Beys'; if (f === 'che' && k === 'nobles') return 'Elders of the Teips'; if (f === 'jar' && k === 'nobles') return 'Elders of the Communities'; if (f === 'kal') { if (k === 'ulema') return 'The Lamas'; if (k === 'nobles') return 'Noyons and Zaisangs'; } const N = EST_NAMES[FACTIONS[f][3]]; return (N && N[k]) || EST[k].n; }
const EST_PAY = ['Nothing', 'Modest', 'Generous', 'Lavish'], EST_PAYC = [0, .8, 1.8, 3.4], EST_PAYT = [0, 10, 21, 32];
const LAW = { press: ['Press them', 'Taxes on other faiths, no new churches or mosques of theirs.', -20, 9], leave: ['Leave them be', 'Custom, as it always was.', 0, 0], favour: ['Protect them', 'Charters, their own judges, their own bells or calls to prayer.', 20, -10] };
function estAll() { if (!G.est) G.est = {}; const e = G.est; if (!e.ulema) e.ulema = { v: 38, pay: 1 }; if (!e.bazaar) e.bazaar = { v: 38, pay: 1 }; if (!e.crafts) e.crafts = { v: 40, pay: 0 }; if (!e.nobles) e.nobles = { v: 45, pay: 0 }; if (!e.others) e.others = { v: 36, pay: 0 }; return e; }
const estLaw = () => G.estLaw || 'leave';
function otherShare(f) { let o = 0, n = 0; for (const p of provsOf(f)) { n += G.prov[p].pop; if (W.P[p].rel !== FACTIONS[f][2]) o += G.prov[p].pop; } return n ? o / n : 0; }
function otherFaiths(f) { const c = {}; for (const p of provsOf(f)) if (W.P[p].rel !== FACTIONS[f][2]) c[W.P[p].rel] = (c[W.P[p].rel] || 0) + G.prov[p].pop; return Object.keys(c).sort((a, b) => c[b] - c[a]); }
function estList(f) { return Object.keys(EST).filter(k => k !== 'others' || otherShare(f) > .02); } // no other faiths, no such estate
function estBuilt(f, k) { let b = 0, n = 0; for (const p of provsOf(f)) { n++; const B = G.prov[p].b; b += k === 'ulema' ? (B.faith || 0) * 2 + (B.school || 0) : k === 'bazaar' ? (B.market || 0) * 2 + (B.port || 0) * 1.5 : k === 'crafts' ? (B.works || 0) * 2.5 + (B.market || 0) : k === 'nobles' ? (B.stable || 0) * 2.5 + (B.barracks || 0) * 1.5 : 0; } return n ? Math.min(28, Math.round(b / n * 9)) : 0; }
function estAiNow(f, k) { return 40 + (estBuilt(f, k) - 8) * .5 + (k === 'nobles' && enemiesOf(f).length ? 4 : 0); }
function estSettle() { // the estates of the computer's realms make up their minds once, when a season begins, and hold to it until the next: a question asked meanwhile changes nothing
  G.estAi = {}; for (const f in G.fac) if (alive(f) && f !== 'ind' && !GREAT[f] && f !== G.player) { const v = G.estAi[f] = {}; for (const k in EST) v[k] = estAiNow(f, k); }
}
function estVal(f, k) { // the player's estates have a life of their own; the computer's follow from what it has built. It only reads: looking at a foreign land must not change the game
  if (f === 'ind' || GREAT[f]) return 40; if (f === G.player) return estAll()[k].v; const v = G.estAi && G.estAi[f]; return v ? v[k] : estAiNow(f, k); // a realm born in mid-season and an old save have no opinion yet
}
function estV(k) { return G.player ? estAll()[k].v : 40; }
function estOn(f) { return f === G.player && !!G.player && !GREAT[f]; }
function estUnit(f) { let pop = 0; for (const p of provsOf(f)) pop += G.prov[p].pop; return 4 + pop / 25; } // what one step of payment costs a season
function estCost(f) { if (!estOn(f)) return 0; const e = estAll(), u = estUnit(f); let c = 0; for (const k of estList(f)) c += EST_PAYC[e[k].pay] * u; return c; }
function estTargetParts(k) {
  const me = G.player, e = estAll(), fs = F(me), r = ruler(me), en = enemiesOf(me), out = [['Custom', { ulema: 26, bazaar: 26, crafts: 30, nobles: 32, others: 28 }[k]]], b = estBuilt(me, k), has = t => r && r.tr.includes(t); if (e[k].pay) out.push([EST_PAY[e[k].pay] + ' payment', EST_PAYT[e[k].pay]]);
  if (b) out.push([{ ulema: 'Houses of prayer and schools', bazaar: 'Bazaars and harbours', crafts: 'Workshops and markets', nobles: 'Stud farms and muster fields' }[k], b]);
  const tb = Math.round(taxAt(TAX_B, fs.tax));
  if (k === 'ulema') { if (has('pious') || has('mystic')) out.push(['A God-fearing ruler', 8]); if (has('drunk')) out.push(['A ruler who drinks', -10]); if (typeof cultLvl === 'function' && cultLvl(me) > 65) out.push(['Too much music and wine at court', -6]); if (en.some(x => !sameCreed(FACTIONS[x][2], FACTIONS[me][2]))) out.push(['War against another faith', 6]); if (LAW[estLaw()][3] && otherShare(me) > .02) out.push([estLaw() === 'press' ? 'Other faiths are kept low' : 'Favours to other faiths', LAW[estLaw()][3]]); }
  if (k === 'bazaar') { if (tb) out.push([taxName(fs.tax) + ' taxes', tb]); if (en.length) out.push(['War closes the roads', -8]); const p = partners(me); if (p) out.push(['Trade agreements (' + p + ')', Math.min(12, p * 3)]); if (fs.cap >= 0 && G.prov[fs.cap].b.mint) out.push(['Our own coin', 5]); }
  if (k === 'crafts') { if (tb) out.push([taxName(fs.tax) + ' taxes', Math.round(tb * .7)]); const fg = ['rus', 'ott'].filter(x => trading(me, x)).length; if (fg) out.push(['Cheap foreign goods', -5 * fg]); let lv = 0, n = 0; for (const a of armiesOf(me)) for (const u of a.units) { n++; if (u.t === 'levy') lv++; } if (n && lv / n > .4) out.push(['Craftsmen taken for the levy', -6]); if (n >= 10) out.push(['The army must be shod and armed', 5]); }
  if (k === 'nobles') { let po = 0, rg = 0, n = 0; for (const c of charsOf(me)) if (!c.fam && c.role !== 'ruler' && (c.army || c.gov != null || c.bey)) po++; if (po) out.push(['Commands and governorships given to beys (' + po + ')', Math.min(16, po * 4)]); if (en.length) out.push(['War and the hope of plunder', 7]); else if (G.turn - Math.max(0, fs.lastWar) > 20) out.push(['Long years of peace', -8]); for (const a of armiesOf(me)) for (const u of a.units) { n++; if (u.t === 'sarbaz' || u.t === 'nizam') rg++; } if (n && rg / n > .35) out.push(['Drilled infantry in place of their horsemen', -10]); if (has('hunter') || has('lion')) out.push(['A ruler after their own heart', 6]); if (beysOf(me).some(x => x.chief > G.turn)) out.push(['One of their own governs a beylerbeylik', 5]); }
  if (k === 'others') { const L = LAW[estLaw()]; if (L[2]) out.push([L[0], L[2]]); if (fs.tech.toler) out.push(['Toleration', 10]); if (has('just')) out.push(['A just ruler', 6]); if (has('cruel')) out.push(['A cruel ruler', -8]); const fa = otherFaiths(me); if (en.some(x => fa.includes(FACTIONS[x][2]) || fa.includes('ar') && FACTIONS[x][2] === 'ch')) out.push(['War against their brothers in faith', -10]); if (Object.keys(G.fac).some(x => alive(x) && x !== me && (allied(me, x) || trading(me, x)) && (fa.includes(FACTIONS[x][2]) || fa.includes('ar') && FACTIONS[x][2] === 'ch'))) out.push(['Friendship with a realm of their faith', 6]); if (natV(me, 'faith')) out.push(['An old habit of living together', 10]); }
  for (const m of modList(me, 'est_' + k)) out.push([m.n, m.v]);
  return out;
}
function sameCreed(a, b) { const m = { sh: 'm', su: 'm', ch: 'c', ar: 'c', bu: 'b' }; return m[a] === m[b]; }
function estTarget(k) { let t = 0; for (const x of estTargetParts(k)) t += x[1]; return clamp(t, 0, 100); }
function estWhy(k, f) { // the mood of an estate as it stands: { total, target, parts: [[label, points]] }; without the row marked 'way' the rows add up to the target. f is the player when left out
  f = f || G.player; if (f === 'ind' || GREAT[f]) return { total: 40, target: 40, parts: [['Custom', 40]] };
  if (f === G.player) { const l = estTargetParts(k); return wayParts(l.filter(x => x[1]).map(x => [x[0], x[1]]), estAll()[k].v, l.reduce((a, x) => a + x[1], 0), 'an eighth of the way each season'); }
  const parts = [['Custom', 36]], b = estBuilt(f, k); if (b) parts.push(['What has been built for them', b * .5]); if (k === 'nobles' && enemiesOf(f).length) parts.push(['War and the hope of plunder', 4]); return wayParts(parts, estVal(f, k), estAiNow(f, k), 'they will think again next season');
}
function estBump(k, v) { if (k === 'arts') { if (typeof cultBump === 'function') cultBump(G.player, v * .6); return; } const e = estAll(); e[k].v = clamp(e[k].v + v, 0, 100); }
// ---------- what each estate gives ----------
const GOODS = { silk: 1, saffron: 1, cotton: 1, copper: 1, iron: 1, wine: 1, carpets: 1, madder: 1, wool: 1, timber: 1, crafts: 1, oil: 1, salt: 1 };
function estOrder(f) { return Math.round((estVal(f, 'ulema') - 40) / 6); }
function estTrade(f) { return (estVal(f, 'bazaar') - 40) / 200; }
function estSchool(f) { return Math.max(-.2, (estVal(f, 'ulema') - 40) / 150); }
function estCraft(f, res) { return GOODS[res] ? (estVal(f, 'crafts') - 40) / 160 : 0; }
function estHorse(f) { return -clamp((estVal(f, 'nobles') - 40) / 240, -.25, .22); } // price of horsemen
function estUpkeep(f) { return -clamp((estVal(f, 'nobles') - 40) / 500, -.12, .1); }
function estMarch(f) { return estVal(f, 'nobles') < 20 ? -14 : 0; }
function estBear(f) { return clamp((estVal(f, 'others') - 40) / 80, -.4, .6); } // how much lighter the grievance of other faiths is
function estOtherTax(f) { return (estVal(f, 'others') - 40) / 250; }
function estConsent(f) { const l = estList(f); return [l.filter(k => estVal(f, k) >= 45).length, 2]; }
function estEffects(k) { const f = G.player, p = v => (v >= 0 ? '+' : '−') + Math.abs(Math.round(v * 100)) + '%', n = v => (v >= 0 ? '+' : '−') + Math.abs(v); // the same functions the game counts with
  return k === 'ulema' ? [[n(estOrder(f)) + ' order everywhere', estOrder(f)], [p(estSchool(f)) + ' from schools', estSchool(f)]] : k === 'bazaar' ? [[p(estTrade(f)) + ' trade', estTrade(f)], [caravanMax() + (caravanMax() === 1 ? ' caravan' : ' caravans'), 0]] : k === 'crafts' ? [[p((estVal(f, 'crafts') - 40) / 160) + ' from villages that make goods', estVal(f, 'crafts') - 40]] : k === 'nobles' ? [[p(estHorse(f)) + ' cost of horse', -estHorse(f)], [p(estUpkeep(f)) + ' army upkeep', -estUpkeep(f)]].concat(estMarch(f) ? [['armies march slower', -1]] : []) : [[p(estOtherTax(f)) + ' taxes in their provinces', estOtherTax(f)], [estBear(f) >= 0 ? 'their grievance is ' + Math.round(estBear(f) * 100) + '% lighter' : 'their grievance is ' + Math.round(-estBear(f) * 100) + '% heavier', estBear(f)]]; }
const estLikes = b => Object.keys(EST).filter(k => EST[k].likes.includes(b)); // who will be glad of a building
function estAnger() { // an estate long out of favour does something about it
  const me = G.player, fs = F(me); for (const k of estList(me)) { const e = estAll()[k]; if (e.v >= 18 || (e.cool || 0) > G.turn || rnd() > .16) continue; e.cool = G.turn + 10; const n = estName(me, k);
    if (k === 'ulema') { for (const p of provsOf(me)) G.prov[p].order = Math.max(0, G.prov[p].order - 7); G.pend.push({ k: 'news', t: 'Sermons Against the Court', x: `${n}: from every pulpit the people hear that the ruler has forgotten God. Order falls everywhere.` }); }
    else if (k === 'bazaar') { const l = Math.round(Math.min(Math.max(0, fs.gold) * .15, 250)); fs.gold -= l; G.pend.push({ k: 'news', t: 'The Shutters Are Down', x: `${n} has closed its shops for a week. The customs-house stands empty (−${l} gold).` }); }
    else if (k === 'crafts') { addMod(me, 'trade', -.08, 8, 'The guilds hold back their goods'); G.pend.push({ k: 'news', t: 'The Guilds Down Tools', x: `${n} will not work at these prices. Trade suffers for two years.` }); }
    else if (k === 'nobles') { const p = pick(provsOf(me).filter(x => x !== fs.cap)); if (p != null) { G.prov[p].order = Math.max(0, G.prov[p].order - 30); G.pend.push({ k: 'news', t: 'The Horsemen Stay at Home', x: `${n} meet in ${W.P[p].name} and speak openly of another ruler. The district seethes.` }); } }
    else { const ps = provsOf(me).filter(x => W.P[x].rel !== FACTIONS[me][2]); for (const p of ps) G.prov[p].order = Math.max(0, G.prov[p].order - 14); const fr = ps.length && neighborsOf(me).concat(alive('rus') ? ['rus'] : []).find(x => sameCreed(FACTIONS[x][2], W.P[ps[0]].rel) && !sameCreed(FACTIONS[x][2], FACTIONS[me][2])); if (fr) addRel(me, fr, -15, 'Those of their faith under our rule'); G.pend.push({ k: 'news', t: 'Petitions Go Abroad', x: `The people of other faiths have had enough. Their districts are restless${fr ? `, and their letters have reached ${fname(fr)}` : ''}.` }); }
  }
}
// a realm no larger than its divan can govern is governed well
function compactBonus(f) { if (GREAT[f] || f === 'ind') return 0; return clamp(Math.floor(adminCap(f) - adminLoad(f)), 0, 6); }
// ---------- caravans ----------
const CARAVAN = [ // name, destination province, seasons there and back, profit low, profit high, bazaar favour needed, what it carries
  ['Tiflis', 'Tiflis', 2, .16, .30, 0, 'silk and dyes for Georgian wine and Russian cloth'],
  ['Tabriz', 'Tabriz', 2, .18, .34, 0, 'raw silk and carpets for the great bazaar'],
  ['Astrakhan', 'Həştərxan', 3, .26, .46, 25, 'silk, saffron and neft for iron and sugar'],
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
  for (const k of estList(me)) { e[k].v += (estTarget(k) - e[k].v) * .12; } estAnger();
  if (G.cv) for (const c of G.cv.slice()) {
    if (--c.t > 0) continue; G.cv.splice(G.cv.indexOf(c), 1); const C = CARAVAN[c.d], fs = F(me);
    if (rnd() < caravanRisk(c.d, c.guard)) { const lost = Math.round(c.g * (.5 + rnd() * .5)); fs.gold += c.g - lost; estBump('bazaar', -3); (G.cvEv || (G.cvEv = [])).push({ k: 'in', g: c.g, lost: 1 }); G.pend.push({ k: 'news', t: 'A Caravan Plundered', x: `Our caravan to ${C[0]} was set upon on the road. Of ${c.g} gold in goods, ${lost} is lost${c.guard ? ' in spite of its guards' : ' — it travelled without guards'}.` }); continue; }
    const g = caravanGain(c.d), pr = g[0] + rnd() * (g[1] - g[0]), back = Math.round(c.g * (1 + pr)); fs.gold += back; estBump('bazaar', 2); (G.cvEv || (G.cvEv = [])).push({ k: 'in', g: c.g, guard: c.guard });
    let extra = ''; if (C[2] >= 4 && rnd() < .5) { const kn = 10 + C[2] * 3; if (fs.res) { fs.tp[fs.res] = (fs.tp[fs.res] || 0) + kn; checkTech(me, fs.res); } else fs.know += kn; extra = ` The merchants bring books and news from afar (+${kn} Knowledge).`; }
    if (C[2] >= 5) { fs.pres += 3; G.pend.push({ k: 'news', t: 'The Caravan Returns', x: `The caravan from ${C[0]} is home: ${c.g} gold went out, ${back} came back.${extra}` }); } else plog(`The caravan from ${C[0]} is home: ${c.g} gold went out, <b>${back}</b> came back.${extra}`, 'good');
  }
}
