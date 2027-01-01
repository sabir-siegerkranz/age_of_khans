'use strict';
// ===================== HISTORICAL EVENTS =====================
const NORTH = ['kar', 'gan', 'shk', 'shr', 'qub', 'bak', 'der', 'jav', 'tal', 'nax', 'eri', 'ili', 'jar'];
const SOUTH = ['tab', 'urm', 'khy', 'mak', 'qdg', 'ard', 'sar', 'mar', 'zan', 'gil'];
const AIa = f => alive(f) && isAI(f);
const me = () => G.player;
const meIn = l => !!(G.player && alive(G.player) && l.includes(G.player));
const rep = (t, n) => Array(n).fill(t);
function invade(f, tf, types, gen, until) {
  const ps = provsOf(tf); if (!ps.length || !alive(f)) return null;
  let c = ps.filter(p => W.P[p].adj.some(q => G.prov[q].o === f)); if (!c.length) c = ps.filter(p => p !== F(tf).cap); if (!c.length) c = ps;
  c.sort((a, b) => G.prov[a].pop - G.prov[b].pop); return spawnArmy(f, c[0], types, gen, until);
}
function rusAt(names) { for (const n of names) if (owns('rus', n)) return pid(n); return F('rus').cap; }
const RUS_COL = ['line', 'line', 'line', 'gren', 'jager', 'fart', 'cossack', 'cossack', 'dragoon', 'line', 'gren', 'fart', 'jager', 'cossack'];
const PERS_HOST = ['noker', 'noker', 'elat', 'elat', 'elat', 'elat', 'jaz', 'jaz', 'tuf', 'tuf', 'tuf', 'zam', 'zam', 'top', 'levy', 'levy'];
function sideOpts(end, a, b) {
  return [
    ['Side with ' + evLand(a), `War with ${evLand(b)} until the peace of ${1748 + (end >> 2)}. A subsidy of 250 gold and the lasting gratitude of ${evLand(a)}.`, () => { F(me()).gold += 250; addRel(me(), a, 30, 'We stood with them in the great war'); declareWar(me(), b, { script: end, noCall: 1, sq: 1 }); }],
    ['Side with ' + evLand(b), `War with ${evLand(a)} until ${1748 + (end >> 2)}. A subsidy of 250 gold and the gratitude of ${evLand(b)}.`, () => { F(me()).gold += 250; addRel(me(), b, 30, 'We stood with them in the great war'); declareWar(me(), a, { script: end, noCall: 1, sq: 1 }); }],
    ['Keep out of it', 'Let the empires bleed each other.', () => { }],
  ];
}
function zandWar() { declareWar('znd', me(), { script: yt(1765, 2) }); invade('znd', me(), ['elat', 'elat', 'elat', 'noker', 'tuf', 'tuf', 'jaz', 'zam', 'levy', 'levy'], ['Sardar of the Vakil', 7], yt(1765, 2)); }
function qajarWar(until) { declareWar('qaj', me(), { script: until, sq: 1 }); invade('qaj', me(), PERS_HOST.slice(0, 12), ['Qajar Sardar', 7, ['cavm']], until); }
function russianWar(until, n, gen) { declareWar('rus', me(), { script: until }); invade('rus', me(), RUS_COL.slice(0, n), gen || ['Russian General', 7], until + 4); }

// ---------- who is really there: a story names only those who are alive and on the side it gives them ----------
// An event may have pre() — what to remember before its deeds are done; show(b) — false if nothing the story tells has come true (the deeds stand, only the window is not shown); t and x may be functions of b
const evAnd = l => l.length < 2 ? l.join('') : l.slice(0, -1).join(', ') + ' and ' + l[l.length - 1];
const evLand = f => ({ rus: 'Russia', ott: 'the Ottomans' })[f] || landName(f); // a player swears to Russia, not to its Line
const evLands = l => evAnd(l.map(evLand));
const bare = n => n.split(',')[0]; // "Jafar, son of Agha Mohammad" is not Agha Mohammad; the local spelling is the one tested, a save with the old one is turned on loading (migrate)
const evIs = (f, rx) => { const r = ruler(f); return !!r && rx.test(bare(r.n)); };
const evMan = (f, rx, hist) => { const r = alive(f) && ruler(f); return r ? evIs(f, rx) ? hist : r.n.split(/,| \(/)[0] : 'the ruler of ' + landName(f); }; // the man of the chronicles if he sits on that throne, else the one who does
const evFoes = (f, l) => l.filter(x => alive(x) && atWar(x, f));
const evNew = (o, was, l) => l.filter(x => alive(x) && F(x).over === o && !was.includes(x)); // those who have just bent the knee to o
const evS = (l, one, many) => l.length === 1 ? one : many;
const RX = { erekle: /Erekle/, teimuraz: /Teimuraz/, chalabi: /Çələbi/, fatali: /Fətəli xan Qub/, urmfat: /Fətəli xan Əf/, karim: /Kərim/, agha: /Ağa Məhəmməd/, qajmh: /Məhəmmədhəsən/, solomon: /Solomon/, umma: /Umma/, ubashi: /Ubashi/, ibrahim: /İbrahimxəlil/, javad: /Cavad/, giorgi: /Giorgi/, bakhq: /Hüseynqulu/, fathali: /Fath-Ali|Baba/ };
const FATALI = () => evMan('qub', RX.fatali, 'Fatali Khan of Quba'), AGHA = () => evMan('qaj', RX.agha, 'Agha Mohammad Khan'), KARIM = () => evMan('znd', RX.karim, 'Karim Khan');
const FATHALI = () => alive('qaj') && evIs('qaj', RX.fathali) ? 'Fath-Ali Shah' : 'The Shah', ABBAS = () => G.year <= 1805 || alive('qaj') && charsOf('qaj').some(c => /Abbas/.test(c.n)) ? 'Abbas Mirza' : 'The Shah\'s son'; // only while they live

// the summer of 1797: the Shah dies by the hand of his servants, and it is this that brings Baba Khan to the throne (see SUCC in turn.js)
const babaKhan = () => charsOf('qaj').find(c => /^Fath-Ali/.test(c.n));
const shahAtShusha = () => { const o = owner('Shusha'); return o === 'qaj' || friendly('qaj', o) || atWar('qaj', o); }; // he is there as its master, or with his army before its walls

// Prince Tsitsianov commands in Georgia; if he has fallen in a battle of this game, another man writes, marches and receives the keys
const tsiGone = () => { const l = Object.values(G.chars).filter(c => c.f === 'rus' && /Tsitsianov/.test(c.n)); return l.length > 0 && !l.some(c => c.alive); };
const oathWar = o => { const l = G && G.player && alive(o) ? enemiesOf(o).filter(e => e !== 'ind' && e !== G.player && !atWar(e, G.player)) : []; return l.length ? ' Its wars become ours: against ' + evLands(l) + '.' : ''; }; // an oath brings the overlord's wars
const TSI = () => tsiGone() ? 'General Gudovich' : 'Tsitsianov', TSIG = () => tsiGone() ? 'General Gudovich' : 'Prince Tsitsianov';

const EVENTS = [
  { id: 'azad', y: 1749, s: 1, t: 'Azad Khan the Afghan', x: () => 'One of Nadir\'s Afghan generals, Azad Khan, has seized the country between Urmia and Tabriz with a host of veterans' + (alive('urm') ? ', in league with ' + evMan('urm', RX.urmfat, 'Fath-Ali Khan Afshar') : '') + '. No khan south of the Aras sleeps soundly.',
    do() { const fs = F('azd'); fs.alive = true; fs.gold = 1500; G.ally[K('azd', 'urm')] = 1; for (const e of ['tab', 'mar', 'znd', 'qaj', 'sar']) if (alive(e)) declareWar('azd', e, { noCall: 1 }); const a = spawnArmy('azd', 'Maragha', ['afghan', 'afghan', 'afghan', 'afghan', 'elat', 'elat', 'elat', 'tuf', 'tuf', 'zam'], ['Azad Khan Afghan', 8, ['raider']]); if (a.gen) { fs.ruler = a.gen; G.chars[a.gen].role = 'ruler'; G.chars[a.gen].fam = true; } } },
  { id: 'chalabi', y: 1752, s: 0, if: () => alive('shk') && alive('geo') && !friendly('shk', 'geo'), show: () => atWar('geo', 'shk'), t: () => evIs('geo', RX.teimuraz) && charsOf('geo').some(c => RX.erekle.test(bare(c.n))) ? 'The Kings March on Sheki' : meIn(['geo']) ? 'We March on Sheki' : 'Georgia Marches on Sheki', x: () => {
      const two = evIs('geo', RX.teimuraz) && charsOf('geo').some(c => RX.erekle.test(bare(c.n))), led = vassalsOf('geo').filter(f => atWar(f, 'shk')), own = evFoes('shk', ['gan', 'kar', 'nax']).filter(f => !led.includes(f));
      return (two ? 'Teimuraz and Erekle' + (meIn(['geo']) ? '' : ' of Georgia') + ' march' : meIn(['geo']) ? 'Our host marches' : evMan('geo', RX.erekle, 'King Erekle') + ' of Georgia marches') + (led.length ? ' with the men of ' + evLands(led) : '') + ' against ' + (meIn(['shk']) ? 'us, ' : evMan('shk', RX.chalabi, 'Haji Chalabi') + ' of Sheki, ') + (F('shk').over ? 'sworn to ' + (F('shk').over === me() ? 'us' : evLand(F('shk').over)) + '.' : (meIn(['shk']) ? 'who bow to no master.' : 'who refuses every master.')) + (own.length ? ' ' + evLands(own) + evS(own, ' is', ' are') + ' already at war with ' + (meIn(['shk']) ? 'us.' : 'him.') : led.length ? '' : (meIn(['geo']) && !two ? ' No khan has joined us.' : ' No khan has joined them.')) + (F('shk').over && atWar('geo', F('shk').over) ? F('shk').over === me() ? ' The war is ours as well.' : ' ' + evLand(F('shk').over) + ' stands by its vassal.' : '') + (alive('jar') && !atWar('jar', 'shk') ? ' Jar and Dagestani' : ' Dagestani') + ' volunteers flock to ' + (meIn(['shk']) ? 'our' : 'Sheki\'s') + ' banner.';
    },
    do() { declareWar('geo', 'shk', { script: yt(1753, 2) }); const a = mkArmy('shk', F('shk').cap, rep('high', 4)); a.units.forEach(u => u.xp = 2); mergeArmies(F('shk').cap, 'shk'); } },
  { id: 'qajshusha', y: 1757, s: 1, if: () => AIa('qaj') && alive('kar'), show: () => atWar('qaj', 'kar'), t: () => owns('kar', 'Shusha') ? 'The Qajar before Shusha' : 'The Qajar Crosses the Aras', x: () => evMan('qaj', RX.qajmh, 'Muhammad Hasan Khan Qajar') + ', claimant to all Iran, crosses the Aras to bring the new khanate of Karabakh to heel.',
    do() { declareWar('qaj', 'kar', { script: yt(1758, 3), sq: 1 }); invade('qaj', 'kar', PERS_HOST.slice(0, 10), ['Qajar Sardar', 7, ['cavm']], yt(1758, 3)); } },
  { id: 'khresili', y: 1757, s: 3, if: () => alive('ime') && alive('ott'), show: () => atWar('ott', 'ime'), t: 'The Ottomans Invade Imereti', x: () => 'The Pasha of Akhaltsikhe marches to punish ' + evMan('ime', RX.solomon, 'young King Solomon') + ', who has dared to forbid the slave trade. The armies will meet at Khresili.', major: false,
    do() { declareWar('ott', 'ime', { script: yt(1758, 3), sq: 1 }); invade('ott', 'ime', ['jan', 'jan', 'levend', 'levend', 'levend', 'sipahi', 'sipahi'], ['Pasha of Akhaltsikhe', 5], yt(1758, 3)); } },
  { id: 'fathali', y: 1759, s: 1, if: () => AIa('urm') && alive('kar'), show: () => atWar('urm', 'kar'), t: () => evIs('urm', RX.urmfat) ? 'Fath-Ali Khan Afshar Invades' : 'Urmia Invades Karabakh', x: () => evMan('urm', RX.urmfat, 'Fath-Ali Khan Afshar') + ' of Urmia, who means to rule all southern Azerbaijan, demands the submission of Karabakh and sends his host against ' + W.P[F('kar').cap].name + '.',
    do() { declareWar('urm', 'kar', { script: yt(1761, 1), sq: 1 }); invade('urm', 'kar', ['elat', 'elat', 'elat', 'elat', 'tuf', 'tuf', 'zam', 'levy', 'levy', 'noker'], ["Fath-Ali Khan's Vanguard", 7], yt(1761, 1)); } },
  { id: 'karim', y: 1760, s: 0, if: () => AIa('znd'), pre: () => ({ k: evIs('znd', RX.karim), qaj: AIa('qaj'), afs: alive('afs') }), t: b => b.k ? 'Karim Khan, Vakil of the People' : 'The Zands, Masters of Iran', x: b => (b.k ? 'Karim Khan Zand has' : 'The Zands have') + (alive('qaj') && F('qaj').over !== 'znd' ? (meIn(['qaj']) ? ' outlasted every rival but one: ourselves.' : ' outlasted every rival but one: the Qajars still hold out.') : ' outlasted every rival.') + (b.qaj && F('qaj').over === 'znd' ? ' The khan of the Qajars is dead and his tribe has sworn obedience.' : '') + (b.afs && !alive('afs') ? ' The last of Nadir\'s house on this side of Khorasan is swept away.' : '') + (b.k ? ' He takes no royal title — only "Deputy of the People" — and rules from Shiraz.' : ' Their word is law from Shiraz to the edge of the northern provinces.'),
    do() { if (AIa('afs')) annex('afs', 'znd', true); if (AIa('qaj')) { killChar(ruler('qaj'), 'was killed fleeing the Zands'); setVassal('qaj', 'znd'); } F('znd').gold += 500; },
    ch: { who: () => meIn(['afs', 'qaj', 'adl', 'zan', 'gil']), opts: [['Acknowledge the Vakil', () => 'Become a vassal of the Zand Realm.' + oathWar('znd'), () => setVassal(me(), 'znd')], ['Defy him', 'War with the Zands until 1765. Their army is already over our border.', zandWar]] } },
  { id: 'karimaz', y: 1762, s: 2, if: () => AIa('znd'), pre: () => vassalsOf('znd'), show: b => evNew('znd', b, SOUTH.concat(['nax'])).length > 0, t: () => evIs('znd', RX.karim) ? 'The Vakil in Azerbaijan' : 'The Zands in Azerbaijan', x: b => { const l = evNew('znd', b, SOUTH.concat(['nax'])); return (l.includes('urm') ? KARIM() + ' has broken ' + evMan('urm', RX.urmfat, 'Fath-Ali Khan Afshar') + ' before Urmia. ' : KARIM() + ' has come north with his host. ') + 'Every khan of Azerbaijan is summoned to send hostages to Shiraz.' + (l.length ? ' ' + evLands(l) + evS(l, ' has', ' have') + ' obeyed.' : ''); },
    do() { for (const f of SOUTH.concat(['nax'])) if (AIa(f) && !F(f).over) setVassal(f, 'znd'); },
    ch: { who: () => meIn(SOUTH.concat(['kar', 'nax', 'gan', 'eri'])) && F(me()).over !== 'znd', opts: [['Send hostages to Shiraz', () => 'Become a vassal of the Zands. Your ruler goes south as an honoured hostage; his heir rules in his place.' + oathWar('znd'), () => { const r = ruler(me()); setVassal(me(), 'znd'); if (F(me()).heir) killChar(r, 'departs for Shiraz as a hostage of the Vakil, never to return'); }], ['Refuse the Vakil', 'War with the Zand Realm until 1765. Their army is already over our border.', zandWar]] } },
  { id: 'mozdok', y: 1763, s: 1, if: () => alive('rus'), show: () => owns('rus', 'Mozdok'), t: 'A Fortress at Mozdok', x: () => (owns('rus', 'Mozdok') ? 'Russia has raised a fortress at Mozdok on Kabardian pasture.' : 'Russia means to raise a fortress at Mozdok, on our pasture, and asks for the ground.') + (alive('kab') && me() !== 'kab' ? ' The princes of Kabarda protest in vain.' : '') + (owns('rus', 'Mozdok') ? ' The Caucasian Line has begun.' : ' It would be the first stone of a Caucasian Line.'),
    do() { if (isAI(owner('Mozdok')) && owner('Mozdok') !== 'rus') { addRel('kab', 'rus', -30, 'The fortress at Mozdok'); transfer('Mozdok', 'rus'); G.prov[pid('Mozdok')].b.fort = 2; } },
    ch: { who: () => owner('Mozdok') === me(), opts: [['Cede the ground', '+300 gold; +15 relations with Russia.', () => { transfer('Mozdok', 'rus'); F(me()).gold += 300; addRel(me(), 'rus', 15, 'Ground given for Mozdok'); }], ['Refuse', '−35 relations with Russia.', () => addRel(me(), 'rus', -35, 'Ground refused for Mozdok')]] } },
  { id: 'fataliderbent', y: 1765, s: 1, if: () => AIa('qub') && AIa('der'), show: () => atWar('qub', 'der'), t: () => evIs('qub', RX.fatali) ? 'Fatali Khan Claims Derbent' : 'Quba Claims Derbent', x: () => (evIs('qub', RX.fatali) ? 'The young khan of Quba, already the most able ruler in the land,' : evMan('qub', RX.fatali) + ' of Quba') + ' moves on the Gate of Gates' + (evFoes('der', ['kai']).length ? ' with Kaitag at his side.' : '.'), major: false,
    do() { declareWar('qub', 'der'); mkArmy('qub', F('qub').cap, ['elat', 'tuf', 'tuf', 'lezgi']); mergeArmies(F('qub').cap, 'qub'); } },
  { id: 'partition', y: 1767, s: 1, if: () => AIa('qub') && alive('shr') && F('shr').over !== 'qub', show: () => atWar('qub', 'shr'), t: () => atWar('shk', 'shr') ? 'The Partition of Shirvan' : 'Quba Marches on Shirvan', x: () => atWar('shk', 'shr') ? 'Quba and Sheki are both in arms against Shirvan and mean to divide it between them.' : FATALI() + ' has set out to make Shirvan his own.', major: false,
    do() { declareWar('qub', 'shr'); if (AIa('shk') && !friendly('shk', 'shr')) declareWar('shk', 'shr'); } },
  { id: 'bakumarriage', y: 1768, s: 0, if: () => AIa('qub') && AIa('bak') && !F('bak').over, show: () => F('bak').over === 'qub', t: 'A Wedding in Baku', x: () => (evIs('qub', RX.fatali) ? "Fatali Khan's sister Khadija Bike" : 'A daughter of the house of Quba') + ' marries into the house of the khans of Baku. From now on Baku follows Quba.', major: false, do() { setVassal('bak', 'qub'); } },
  { id: 'rtw1', y: 1768, s: 3, if: () => alive('rus') && alive('ott'), t: 'War between the Tsarina and the Sultan', x: () => "The Sublime Porte has declared war on Catherine's Russia." + (AIa('geo') && !atWar('geo', 'rus') && atWar('geo', 'ott') ? ' A Russian corps under Totleben crosses the mountains to join ' + evMan('geo', RX.erekle, 'King Erekle') + '.' : '') + " The Sultan's firmans call every Muslim prince of the Caucasus to arms.",
    do() { const e = yt(1774, 2); declareWar('rus', 'ott', { script: e, noCall: 1, sq: 1 }); if (AIa('geo') && !atWar('geo', 'rus')) { declareWar('geo', 'ott', { script: e, noCall: 1, sq: 1 }); spawnArmy('rus', F('geo').cap, ['line', 'line', 'cossack', 'fart'], ['General Totleben', 5], e); } if (AIa('ime') && !atWar('ime', 'ott')) declareWar('ime', 'ott', { script: e, noCall: 1, sq: 1 }); },
    ch: { who: () => !!me() && alive(me()) && !F(me()).over && !GREAT[me()], opts: sideOpts(yt(1774, 2), 'rus', 'ott') } },
  { id: 'kalmyk', y: 1771, s: 0, if: () => alive('kal'), t: 'The Kalmyk Exodus', x: () => 'Weary of Russian forts and settlers on their pastures, ' + (meIn(['kal']) ? 'the Torghuts speak of going' : 'the Torghuts go') + ' east across the open steppe toward Dzungaria, their ancestral home. ' + (meIn(['kal']) ? 'Most would die on the road. Those left on the western bank would have no khan but the Tsar\'s.' : 'Most will die on the road. Those left on the western bank have lost their khanate.'),
    do() { if (AIa('kal')) annex('kal', 'rus', true); },
    ch: { who: () => meIn(['kal']), opts: [['Lead the people home to Dzungaria', 'The khanate leaves the Volga forever. Your campaign ends with the Great Return.', () => { G.over = 'exodus'; UI.hook('ach', 'kal:exodus'); }], ['Stay on the Volga', 'Half of your warriors ride east without you. You remain — under Russian protection.', () => { for (const a of armiesOf('kal')) a.units = a.units.filter((u, i) => i % 2 === 0); setVassal('kal', 'rus'); G.flags.kalStay = 1; }]] } },
  { id: 'gavdushan', y: 1774, s: 1, if: () => alive('qub') && alive('kai'), show: () => evFoes('qub', ['kai', 'gaz', 'ava']).length > 0, t: () => evFoes('qub', ['kai', 'gaz', 'ava']).length > 1 ? 'The Coalition against Quba' : 'War on the Plain of Gavdushan', x: () => { const l = evFoes('qub', ['kai', 'gaz', 'ava']); return FATALI() + ' has grown too great. ' + evLands(l) + (l.length > 1 ? ' join forces' : ' takes the field') + ' against him on the plain of Gavdushan.'; },
    do() { const e = yt(1775, 3); for (const f of ['kai', 'gaz', 'ava']) if (AIa(f) && !friendly(f, 'qub')) declareWar(f, 'qub', { script: e, noCall: 1 }); invade('kai', 'qub', ['high', 'high', 'high', 'high', 'high', 'uzden', 'uzden', 'tuf'], ['Amir Hamza Utsmi', 7, ['raider']], e); } },
  { id: 'kuchuk', y: 1774, s: 2, if: () => alive('rus'), show: () => alive('ott'), t: 'The Peace of Küçük Kaynarca', x: () => 'The Sultan is beaten. Russia gains Azov and a shore on the Black Sea, and the Crimea is no longer the Sultan\'s' + (alive('kab') && F('kab').over === 'rus' ? ' — and Kabarda is declared Russian.' : alive('kab') ? ', and claims Kabarda as well.' : '.'), do() { if (AIa('kab')) setVassal('kab', 'rus'); } },
  { id: 'karimdies', y: 1779, s: 0, if: () => alive('znd'), pre: () => ({ k: evIs('znd', RX.karim), v: vassalsOf('znd').length, q: alive('qaj') && F('qaj').over === 'znd' }), show: b => b.k || b.v > 0 || AIa('znd'), t: b => b.k ? 'Death of Karim Khan' : 'The Zands Divided', x: b => (b.k ? 'The Vakil is dead in Shiraz, and his kinsmen are' : 'There is no peace in Shiraz: the princes of the Zand house are') + ' already killing one another.' + (AIa('qaj') ? (evIs('qaj', RX.agha) ? b.q ? ' The hostage Agha Mohammad Qajar has galloped north to Mazandaran.' : ' Agha Mohammad Khan Qajar is arming in Mazandaran.' : ' The Qajars are arming in Mazandaran.') : meIn(['qaj']) ? ' The road to the throne of Iran lies open to any house that dares, and ours is the nearest.' : '') + (b.v ? ' Every vassal of the Zands is his own master again.' : ''),
    do() { const r = ruler('znd'); if (r && RX.karim.test(bare(r.n))) killChar(r, 'has died in Shiraz'); for (const v of vassalsOf('znd')) oathOver(v, 'split'); if (AIa('znd')) { for (const a of armiesOf('znd')) a.units = a.units.filter((u, i) => i % 2 === 0); for (const p of provsOf('znd')) G.prov[p].order -= 20; } if (AIa('qaj')) { F('qaj').gold += 800; mkArmy('qaj', F('qaj').cap, PERS_HOST.slice(0, 8)); mergeArmies(F('qaj').cap, 'qaj'); } } },
  { id: 'tabrizquake', y: 1780, s: 0, t: 'The Great Earthquake of Tabriz', x: 'Tabriz, the greatest city of Azerbaijan, has been thrown down in a single night. Tens of thousands lie under the rubble.', major: false,
    do() { const s = G.prov[pid('Tabriz')]; s.pop *= .6; s.order -= 15; for (const b in s.b) if (rnd() < .5) { s.b[b]--; if (s.b[b] <= 0) delete s.b[b]; } } },
  { id: 'georgievsk', y: 1783, s: 2, if: () => alive('geo') && alive('rus') && !atWar('geo', 'rus'), pre: () => F('geo').over, show: () => F('geo').over === 'rus', t: 'The Treaty of Georgievsk', x: b => meIn(['geo']) ? b === 'rus' ? 'What we swore to Russia is now written down and sealed: her protection for Kartli-Kakheti, and an end to all dependence on Persia. The new road through the Darial gorge is open to her regiments.' : 'The Russian crown offers Kartli-Kakheti its protection, if we renounce all dependence on Persia. Two Russian battalions wait at the new road through the Darial gorge.' : evMan('geo', RX.erekle, 'King Erekle') + ' places Kartli-Kakheti under the protection of the Russian crown, renouncing ' + (b && b !== 'rus' && b !== 'qaj' && b !== 'znd' ? 'the oath to ' + (b === me() ? 'us' : evLand(b)) : 'all dependence on Persia') + '. Two Russian battalions march into Tiflis over the new road through the Darial gorge.',
    do() { if (AIa('geo')) setVassal('geo', 'rus'); },
    ch: { who: () => meIn(['geo']) && !F('geo').over, opts: [['Sign the treaty', 'Become a Russian protectorate. Two battalions of regulars join you. Persia and the Porte will not forgive it: −30 relations with each.', () => { setVassal('geo', 'rus'); const a = mkArmy('geo', F('geo').cap, ['line', 'line']); mergeArmies(a.p, 'geo'); for (const f of ['qaj', 'znd', 'ott']) addRel('geo', f, -30, 'The oath at Georgievsk'); }], ['Remain our own masters', '−20 relations with Russia.', () => addRel('geo', 'rus', -20, 'The treaty of Georgievsk refused')]] } },
  { id: 'crimea', y: 1783, s: 3, if: () => alive('nog') && alive('rus'), t: 'The End of the Nogai Steppe', x: () => meIn(['nog']) ? 'Russia has annexed the Crimea. Suvorov is on the Kuban with orders to drive the Nogai hordes from the pastures north of the river.' : 'Russia has annexed the Crimea. Suvorov drives the Nogai hordes from the Kuban; thousands perish at the Kermenchik. The steppe north of the river is now Cossack land.',
    do() { if (AIa('nog')) for (const n of ['Kuban Steppe', 'Yedisan Horde', 'Yedichkul Horde']) if (owns('nog', n)) transfer(n, 'rus'); },
    ch: { who: () => meIn(['nog']), opts: [['Withdraw beyond the Kuban', 'Cede the western pastures to Russia.', () => { for (const n of ['Kuban Steppe', 'Yedisan Horde', 'Yedichkul Horde']) if (owns('nog', n) && nProv('nog') > 1) transfer(n, 'rus'); }], ['Fight for the steppe', 'War with Russia until 1786. Their army is already over our border.', () => russianWar(yt(1786, 0), 9, ['General Suvorov', 10, ['lion', 'night']])]] } },
  { id: 'vladikavkaz', y: 1784, s: 1, if: () => alive('rus'), show: () => owns('rus', 'Dzaudzhikau'), t: 'Vladikavkaz — "Rule the Caucasus"', x: 'A Russian fortress rises at the mouth of the Darial gorge, and a military road is cut through the mountains toward Tiflis.', major: false,
    do() { const o = owner('Dzaudzhikau'); if (o !== 'rus' && isAI(o)) { transfer('Dzaudzhikau', 'rus'); G.prov[pid('Dzaudzhikau')].b.fort = 2; } } },
  { id: 'mansur', y: 1785, s: 1, if: () => alive('che') && alive('rus'), t: 'Sheikh Mansur Preaches Holy War', x: 'A shepherd of Aldy, Ushurma, has taken the name Mansur — "the Victorious" — and calls all the mountain peoples to ghazavat. A Russian column sent to seize him has been annihilated in the forest.',
    do() { if (AIa('che')) { const a = mkArmy('che', F('che').cap, rep('high', 6)); a.units.forEach(u => u.xp = 2); mergeArmies(a.p, 'che'); declareWar('che', 'rus', { script: yt(1791, 2) }); } },
    ch: { who: () => meIn(['che']), opts: [['Proclaim the ghazavat', 'War with Russia until 1791. Six bands of murids join you and the people are united.', () => { const a = mkArmy('che', F('che').cap, rep('high', 6)); a.units.forEach(u => u.xp = 2); mergeArmies(a.p, 'che'); F('che').ob = (F('che').ob || 0) + 15; declareWar('che', 'rus', { script: yt(1791, 2) }); }], ['Restrain the zealots', 'Peace is kept — for now.', () => { F('che').ob = (F('che').ob || 0) - 10; }]] } },
  { id: 'umma', y: 1785, s: 2, if: () => AIa('ava') && alive('geo') && !friendly('ava', 'geo'), show: () => atWar('ava', 'geo'), t: () => evIs('ava', RX.umma) ? 'Umma Khan Descends on Georgia' : 'The Avars Descend on Georgia', x: () => evMan('ava', RX.umma, F('ava').over ? 'Umma Khan of Avaria' : 'Umma Khan of Avaria, to whom half the Caucasus pays protection money,') + (evIs('ava', RX.umma) ? '' : ' of Avaria') + ' leads his Lezgins down into Georgia.', major: false,
    do() { const e = yt(1787, 0); declareWar('ava', 'geo', { script: e, sq: 1 }); invade('ava', 'geo', rep('high', 7).concat(['uzden', 'uzden']), ["Umma Khan's Raiders", 8, ['raider']], e); } },
  { id: 'tehran', y: 1786, s: 0, if: () => AIa('qaj'), t: () => F('qaj').cap === pid('Tehran') ? 'Tehran, Seat of the Qajars' : 'The Qajars Gather Strength', x: () => F('qaj').cap === pid('Tehran') ? AGHA() + ' has made the small town of Tehran his capital. One by one the provinces of the north fall to him.' : AGHA() + ' has gathered the tribes of the north under his banner. He has set his heart on Tehran, but the town is still in other hands.',
    do() { if (AIa('afs')) annex('afs', 'qaj', true); for (const n of ['Tehran', 'Qazvin', 'Karaj', 'Varamin', 'Qom', 'Saveh', 'Siyadehan']) { const o = owner(n); if (o !== 'qaj' && isAI(o) && (o === 'znd' || o === 'ind')) transfer(n, 'qaj'); } if (owns('qaj', 'Tehran')) F('qaj').home = F('qaj').cap = pid('Tehran'); mkArmy('qaj', F('qaj').cap, PERS_HOST.slice(0, 6)); mergeArmies(F('qaj').cap, 'qaj'); } },
  { id: 'rtw2', y: 1787, s: 2, if: () => alive('rus') && alive('ott'), t: 'The Second War of Catherine and the Sultan', x: () => 'The Porte demands the Crimea back' + (alive('geo') && F('geo').over === 'rus' ? meIn(['geo']) ? ', and that Russia abandon our kingdom' : ', and that Russia abandon Georgia' : '') + ". Again the Sultan's agents travel the Caucasus with gold and firmans.",
    do() { declareWar('rus', 'ott', { script: yt(1792, 0), noCall: 1, sq: 1 }); }, ch: { who: () => !!me() && alive(me()) && !F(me()).over && !GREAT[me()], opts: sideOpts(yt(1792, 0), 'rus', 'ott') } },
  { id: 'qajaraz', y: 1791, s: 1, if: () => AIa('qaj'), pre: () => vassalsOf('qaj'), show: b => evNew('qaj', b, SOUTH).length > 0, t: () => evIs('qaj', RX.agha) ? 'Agha Mohammad in Azerbaijan' : 'The Qajars in Azerbaijan', x: b => { const l = evNew('qaj', b, SOUTH); return (evIs('qaj', RX.agha) ? 'The eunuch-king' : AGHA()) + ' crosses the Qaflankuh.' + (l.length ? ' ' + evLands(l) + evS(l, ' hurries', ' hurry') + ' to submit before his horsemen arrive.' : ' His horsemen are a few days away.'); },
    do() { for (const f of SOUTH) if (AIa(f) && (!F(f).over || F(f).over === 'znd')) setVassal(f, 'qaj'); },
    ch: { who: () => meIn(SOUTH) && F(me()).over !== 'qaj', opts: [['Submit to the Qajar', () => 'Become a vassal of the Qajars.' + oathWar('qaj'), () => setVassal(me(), 'qaj')], ['Close the passes', 'War with the Qajars until 1794. Their army is already over our border.', () => qajarWar(yt(1794, 0))]] } },
  { id: 'zandfall', y: 1794, s: 3, if: () => AIa('qaj'), pre: () => AIa('znd'), t: b => b ? 'The Last of the Zands' : alive('znd') ? 'Zand against Qajar' : 'The Master of Iran', x: b => (b ? 'Kerman has fallen. The last prince of the Zands is blinded and sent to Tehran to die. ' : '') + (alive('znd') ? 'The Qajars are masters of the north, and only the Zands still stand against them.' : AGHA() + ' is master of Iran — and now turns his eyes to the lost provinces beyond the Aras.'),
    do() { if (AIa('znd')) annex('znd', 'qaj', true); if (AIa('adl') && !F('adl').over) setVassal('adl', 'qaj'); } },
  { id: 'agha', y: 1795, s: 1, if: () => AIa('qaj'), pre: () => vassalsOf('qaj'), t: 'The Shah Crosses the Aras', x: b => { const l = evNew('qaj', b, ['eri', 'nax', 'gan']); return AGHA() + ' marches north with sixty thousand men to reclaim the Caucasus for Iran.' + (l.length ? ' ' + evLands(l) + evS(l, ' submits.', ' submit.') : '') + (AIa('kar') && atWar('qaj', 'kar') && owns('kar', 'Shusha') ? ' ' + evMan('kar', RX.ibrahim, 'Ibrahim Khalil') + ' shuts the gates of Shusha.' : '') + (AIa('geo') && atWar('qaj', 'geo') && F('geo').over !== 'rus' ? ' ' + evMan('geo', RX.erekle, 'Erekle') + ' of Georgia ' + (F('geo').over && atWar('qaj', F('geo').over) || Object.keys(G.fac).some(f => alive(f) && allied(f, 'geo') && atWar('qaj', f)) ? 'does not stand alone.' : 'looks in vain for help.') : ''); },
    do() { const e = yt(1797, 2); for (const f of ['eri', 'nax', 'gan']) if (AIa(f) && !GREAT[F(f).over] && F(f).over !== me()) setVassal(f, 'qaj'); for (const f of ['kar', 'geo']) if (AIa(f) && !friendly(f, 'qaj')) declareWar('qaj', f, { script: e, sq: 1 }); const t = AIa('kar') ? 'kar' : AIa('geo') ? 'geo' : null; if (t) { const a = invade('qaj', t, PERS_HOST, null, e); const r = ruler('qaj'); if (a && G.armies[a.id] && r) setGeneral(r, a); if (AIa('geo')) invade('qaj', 'geo', PERS_HOST.slice(0, 11), ['Qajar Sardar', 7], e); } },
    ch: { who: () => meIn(NORTH.concat(['geo'])) && F(me()).over !== 'qaj', opts: [['Send tribute and submit', () => 'Become a vassal of the Shah. −200 gold.' + (G && G.player && F(me()).over ? ' Our oath to ' + evLand(F(me()).over) + ' is broken.' : '') + oathWar('qaj'), () => { F(me()).gold -= 200; setVassal(me(), 'qaj'); }], ['Shut the gates', () => 'War with the Qajars until 1797. The royal host itself is already over our border.' + (G && G.player && F(me()).over && !friendly(F(me()).over, 'qaj') ? ' The Shah will be at war with ' + evLand(F(me()).over) + ', our overlord, too.' : ''), () => { const e = yt(1797, 2); declareWar('qaj', me(), { script: e, sq: 1 }); const a = invade('qaj', me(), PERS_HOST, null, e), r = ruler('qaj'); if (a && G.armies[a.id] && r && !r.army) setGeneral(r, a); G.flags.defiedAgha = 1; }]] } },
  { id: 'zubov', y: 1796, s: 1, if: () => alive('rus'), pre: () => alive('qaj') && alive('geo') && atWar('qaj', 'geo'), t: "Zubov's Persian Expedition", x: b => { const l = G.flags.zv.filter(f => alive(f) && F(f).over === 'rus'); return (b ? meIn(['qaj']) ? 'To punish us for our war on Georgia, ' : 'To punish the Shah for his march on Georgia, ' : '') + 'Catherine sends Count Valerian Zubov down the Caspian shore with thirty thousand men.' + (!b && meIn(['qaj']) ? ' Astrabad and its shore are the end of that road, and she counts every prince of Persia her enemy.' : '') + (alive('der') && atWar('rus', 'der') ? ' Derbent is the first to see his guns.' : '') + (l.length ? ' ' + evLands(l) + evS(l, ' has', ' have') + ' handed over the keys.' : ''); },
    do() { const e = yt(1797, 0); G.flags.zubov = 1; G.flags.zv = []; if (alive('qaj')) declareWar('rus', 'qaj', { script: e, noCall: 1, sq: 1 }); for (const f of ['qub', 'bak', 'shr', 'gan', 'jav', 'sha', 'kai']) if (AIa(f) && !F(f).over && !atWar(f, 'rus')) { setVassal(f, 'rus'); G.flags.zv.push(f); } if (AIa('der')) { declareWar('rus', 'der', { script: e }); spawnArmy('rus', F('der').cap, RUS_COL.slice(0, 12), ['Count Valerian Zubov', 7], e); } },
    ch: { who: () => meIn(['der', 'qub', 'bak', 'shr', 'gan', 'jav', 'tal', 'kar', 'shk']) && !F(me()).over, opts: [['Hand over the keys', () => 'A Russian garrison and Russian gifts (+200 gold). You are a Russian vassal while the army stays.' + oathWar('rus'), () => { setVassal(me(), 'rus'); F(me()).gold += 200; G.flags.zv.push(me()); }], ['Resist the Count', 'War with Russia until the army is recalled. Their army is already over our border.', () => russianWar(yt(1797, 0), 12, ['Count Valerian Zubov', 7])]] } },
  { id: 'paul', y: 1797, s: 0, if: () => G.flags.zubov, pre: () => (G.flags.zv || []).filter(f => alive(f) && F(f).over === 'rus'), t: 'The Army Goes Home', x: b => 'Catherine is dead. Emperor Paul, hating everything his mother loved, recalls Zubov at once. ' + (meIn(['rus']) ? 'Our army leaves the Caspian shore as suddenly as it came.' + (b.length ? ' ' + evLands(b) + evS(b, ' is', ' are') + ' released from the oath given to us on the way.' : '') : 'The Russians vanish from the Caspian shore as suddenly as they came.'),
    do() { G.flags.zubov = 0; for (const f of (G.flags.zv || [])) if (alive(f) && F(f).over === 'rus') oathOver(f, 'left'); for (const p of (G.flags.zubovCap || [])) { const s = G.prov[p]; if (s.o === 'rus') transfer(p, s.prevO && s.prevO !== 'rus' && alive(s.prevO) ? s.prevO : 'ind'); } G.flags.zubovCap = []; } },
  { id: 'shusha97', y: 1797, s: 1, pre: () => ({ agha: AIa('qaj') && evIs('qaj', RX.agha) && shahAtShusha(), kar: alive('kar') && owns('kar', 'Shusha'), war: atWar('qaj', 'kar'), own: owner('Shusha') === 'qaj' || friendly('qaj', owner('Shusha')) }), show: b => b.agha, t: 'Murder at Shusha', x: b => (!b.kar ? b.own ? 'The Shah came to Karabakh in triumph.' : 'The Shah pitched his tent in Karabakh.' : F('kar').over === 'qaj' ? 'The Shah came to Shusha as its master.' : atWar('qaj', 'kar') || b.war ? 'The Shah came north again for Shusha, and ' + (meIn(['kar']) ? 'the city is still ours.' : 'the city still holds.') : 'The Shah pitched his tent in Karabakh.') + ' Three nights later two servants he had condemned to die in the morning crept into his tent and stabbed Agha Mohammad Shah to death. His army melts away; ' + (evIs('qaj', RX.fathali) ? 'his nephew Baba Khan must fight for the throne as Fath-Ali Shah.' : ruler('qaj').n.split(/,| \(/)[0] + ' must fight for the throne.'),
    do(b) { if (alive('kar') && owns('kar', 'Shusha') && F('kar').over !== 'qaj') G.flags.shushaHeld = 1; if (alive('geo') && owns('geo', 'Tiflis') && F('geo').over !== 'qaj') G.flags.tiflisHeld = 1; if (AIa('qaj')) { const r = ruler('qaj'), h = babaKhan(); if (evIs('qaj', RX.agha)) { if (h) F('qaj').heir = h.id; if (b.agha) killChar(r, 'was murdered by his own servants at Shusha'); else if (h) killChar(r, 'has died'); } for (const e of enemiesOf('qaj')) if (NORTH.includes(e) || e === 'geo') { delete G.swar[K('qaj', e)]; makePeace('qaj', e, 16); } } } },
  { id: 'geoannex', y: 1801, s: 0, if: () => alive('geo') && F('geo').over === 'rus', pre: () => ruler('geo') ? ruler('geo').n : '', t: 'The Manifesto: Georgia Annexed', x: b => (meIn(['geo']) ? 'By manifesto of the Emperor, Kartli-Kakheti is to become a Russian province. The Bagratid princes are to be escorted north.' : (RX.giorgi.test(b) ? 'King Giorgi XII is dead, and with him the kingdom.' : 'The kingdom has outlived its freedom.') + ' By manifesto of the Emperor, Kartli-Kakheti becomes a Russian province. The Bagratid princes are escorted north. Russia now stands south of the mountains — for good.'),
    do() { if (AIa('geo')) { annex('geo', 'rus'); mkArmy('rus', pid('Tiflis'), RUS_COL.slice(0, 8)); } },
    ch: { who: () => meIn(['geo']), opts: [['Tear up the treaty', 'The Bagratids will not be pensioned off. War with Russia until 1806. Their army is already over our border.', () => { F('geo').over = null; russianWar(yt(1806, 0), 12, ['General Knorring', 6]); }], ['Accept the manifesto', 'The kingdom ends. Your campaign is over.', () => { G.over = 'pension'; }]] } },
  { id: 'tsitsianov', y: 1803, s: 1, if: () => owns('rus', 'Tiflis') && alive('jar'), show: () => atWar('rus', 'jar'), t: 'Prince Tsitsianov', x: () => 'The new commander in Georgia, Prince Pavel Tsitsianov — himself of Georgian blood — means to carry the frontier to the Aras and the Caspian. He begins with ' + (F('jar').over ? 'the communities of Jar and Balakan, sworn to ' + (F('jar').over === me() ? 'us' : evLand(F('jar').over)) : 'the free communities of Jar and Balakan') + '.',
    do() { if (!friendly('jar', 'rus')) { declareWar('rus', 'jar', { script: yt(1804, 2) }); invade('rus', 'jar', RUS_COL.slice(0, 8), ['General Gulyakov', 6], yt(1804, 2)); } for (const f of ['min', 'ime']) if (AIa(f) && !F(f).over) setVassal(f, 'rus'); } },
  { id: 'ganja', y: 1803, s: 3, if: () => owns('rus', 'Tiflis') && alive('gan') && F('gan').over !== 'rus', show: () => atWar('rus', 'gan'), t: 'The Storming of Ganja', x: () => '"Ganja belonged to Georgia in the days of Queen Tamar," writes ' + TSI() + ', and demands the keys.' + (meIn(['gan']) ? ' His guns are a day away.' : ' ' + evMan('gan', RX.javad, 'Javad Khan') + ' answers: "You boast of your cannon — mine are no worse. If you want war, I am ready." ' + (meIn(['rus']) ? 'Our columns stand before the walls.' : 'The Russians storm the walls in the first days of 1804.')),
    do() { if (AIa('gan')) { declareWar('rus', 'gan', { script: yt(1805, 0) }); spawnArmy('rus', F('gan').cap, RUS_COL.slice(0, 11), [TSIG(), 8, ['siegem']], yt(1806, 0)); } },
    ch: { who: () => meIn(['gan']), opts: [['"If you want war, I am ready"', "War with Russia. Tsitsianov's column stands before your walls.", () => { declareWar('rus', 'gan', { script: yt(1805, 0) }); spawnArmy('rus', F('gan').cap, RUS_COL.slice(0, 11), [TSIG(), 8, ['siegem']], yt(1806, 0)); G.flags.javadAnswer = 1; }], ['Surrender the keys', () => 'Become a Russian vassal.' + oathWar('rus'), () => setVassal('gan', 'rus')]] } },
  { id: 'rpw1', y: 1804, s: 1, if: () => alive('rus') && alive('qaj'), show: () => atWar('rus', 'qaj'), t: 'The First Russo-Persian War', x: () => { const l = [['Tiflis', 'Georgia'], ['Ganja', 'Ganja']].filter(x => owns('rus', x[0])).map(x => x[1]); return (meIn(['qaj']) ? (l.length ? 'Persia will not accept the loss of ' + evAnd(l) + ', and the Tsar will not give it back.' : 'Persia cannot suffer Russian regiments so near the Aras.') + ' The war falls on our house.' + (alive('eri') && atWar('eri', 'rus') ? ' ' + TSI() + ' marches on Erivan.' : '') + ' It will last nine years.' : (l.length ? FATHALI() + ' will not accept the loss of ' + evAnd(l) + '.' : 'The Shah will not suffer Russian regiments so near the Aras.') + (ABBAS() === 'Abbas Mirza' ? ' Crown Prince Abbas Mirza' : ' ' + ABBAS()) + ' marches to the frontier' + (alive('eri') && atWar('eri', 'rus') ? '; ' + TSI() + ' marches on Erivan' : '') + '. The war will last nine years.'); },
    do() { const e = yt(1813, 2); declareWar('rus', 'qaj', { script: e, noCall: 1 }); for (const f of ['eri', 'nax']) if (AIa(f) && !F(f).over) setVassal(f, 'qaj'); if (AIa('qaj')) { mkArmy('qaj', F('qaj').cap, PERS_HOST.slice(0, 10)); mergeArmies(F('qaj').cap, 'qaj'); } } },
  { id: 'kurekchay', y: 1805, s: 1, if: () => alive('rus') && (owns('rus', 'Ganja') || owns('rus', 'Tiflis')), pre: () => vassalsOf('rus'), show: b => evNew('rus', b, ['kar', 'shk', 'shr']).length > 0, t: 'The Treaty of Kurekchay', x: b => { const l = evNew('rus', b, ['kar', 'shk', 'shr']); const k = l.filter(f => f !== 'shr'); return (l.length && !k.length ? 'After the oaths on the Kurekchay ' : 'On the banks of the Kurekchay ') + (l.length ? TSI() + ' receives the oath of ' + evLands(k.length ? k : l) + '.' + (k.length && k.length < l.length ? ' ' + landName('shr') + ' swears after them.' : '') + ' ' + evS(l, 'The khan keeps his khanate', 'The khans keep their khanates') + ' — on Russian sufferance.' : TSI() + ' has pitched his tent. He offers a sword, a banner and the protection of the Emperor to any khan who will swear.'); },
    do() { for (const f of ['kar', 'shk', 'shr']) if (AIa(f) && !F(f).over && !atWar(f, 'rus')) setVassal(f, 'rus'); },
    ch: { who: () => meIn(NORTH) && !F(me()).over && !atWar(me(), 'rus'), opts: [['Sign at Kurekchay', () => 'Become a Russian protectorate, bound to the Tsar.' + (oathWar('rus') || ' Safe from Persia.'), () => setVassal(me(), 'rus')], ['Stand with the Shah', 'Become a vassal of the Shah and fight Russia beside him until 1813. If there is no Shah, fight Russia alone until 1813.', () => { if (alive('qaj')) setVassal(me(), 'qaj'); declareWar('rus', me(), { script: yt(1813, 2) }); }], ['Stand alone', () => TSI() + ' will not forget. −30 relations with Russia. Expect a Russian column next year.', () => { addRel(me(), 'rus', -30, 'The treaty of Kurekchay refused'); G.flags.defied = 1; }]] } },
  { id: 'baku1806', y: 1806, s: 0, if: () => alive('rus'), pre: () => { const w = evFoes('rus', ['der', 'qub', 'bak']); return { w, bak: AIa('bak') && F('bak').over !== 'rus' && !w.includes('bak') }; }, show: b => evFoes('rus', ['der', 'qub', 'bak']).some(f => !b.w.includes(f)), t: b => b.bak || meIn(['bak']) ? 'Death at the Gates of Baku' : 'The Russians on the Caspian Shore', x: b => { const l = evFoes('rus', ['der', 'qub', 'bak']).filter(f => !b.w.includes(f)); return meIn(['bak']) && F('bak').over !== 'rus' ? TSI() + ' rides up to the walls of Baku with a small escort and asks for the keys. The gunners look to you.' : (b.bak ? TSI() + ' rode up to the walls of Baku to receive the keys from ' + evMan('bak', RX.bakhq, 'Huseyn Qoli Khan') + '. He was shot dead on the spot and his head sent to ' + (meIn(['qaj']) ? 'us' : 'the Shah') + '. In revenge ' + (meIn(['rus']) ? 'we' : 'the Russians') + ' march' : meIn(['rus']) ? 'We mean to have the whole Caspian shore. Our columns march' : 'The Russians mean to have the whole Caspian shore. They march') + ' on ' + evLands(l) + '.'; },
    do() { const e = yt(1807, 2); for (const f of ['bak', 'qub', 'der']) if (AIa(f) && F(f).over !== 'rus' && !atWar(f, 'rus')) { declareWar('rus', f, { script: e }); spawnArmy('rus', F(f).cap, RUS_COL.slice(0, 8), [pick(['General Bulgakov', 'General Glazenap', 'General Zavalishin']), 6], e + 4); } if (G.flags.defied && meIn(NORTH) && !['bak'].includes(me()) && !F(me()).over && !atWar(me(), 'rus')) russianWar(yt(1813, 2), 10, ['General Nebolsin', 7]); },
    ch: { who: () => meIn(['bak']) && F('bak').over !== 'rus', opts: [['Shoot him down', 'Tsitsianov dies at your gate (+25 prestige). War with Russia until 1807 — hold the walls!', () => { F('bak').pres += 25; G.flags.tsitsianov = 1; declareWar('rus', 'bak', { script: yt(1807, 2) }); spawnArmy('rus', F('bak').cap, RUS_COL.slice(0, 9), null, yt(1808, 2)); }], ['Hand over the keys', () => 'Become a Russian vassal.' + oathWar('rus'), () => setVassal('bak', 'rus')]] } },
  { id: 'rtw3', y: 1806, s: 3, if: () => alive('rus') && alive('ott'), t: 'Russia and the Porte at War Again', x: "With Napoleon's encouragement the Sultan declares war. On the Caucasian front the fighting will be for the fortresses of the Black Sea coast and the Kura.", major: false,
    do() { declareWar('rus', 'ott', { script: yt(1812, 1), noCall: 1, sq: 1 }); }, ch: { who: () => !!me() && alive(me()) && !F(me()).over && !GREAT[me()], opts: sideOpts(yt(1812, 1), 'rus', 'ott') } },
  { id: 'west1810', y: 1810, s: 0, if: () => owns('rus', 'Tiflis'), pre: () => ({ v: vassalsOf('rus'), ime: AIa('ime') ? ruler('ime').n : '' }), show: b => (!!b.ime && !alive('ime')) || evNew('rus', b.v, ['abk', 'tal', 'min']).length > 0, t: b => b.ime && !alive('ime') ? 'The End of Imereti' : 'Under the Russian Eagle', x: b => { const l = evNew('rus', b.v, ['abk', 'tal', 'min']); return (b.ime && !alive('ime') ? (/Solomon II/.test(b.ime) ? 'King Solomon II' + (alive('geo') ? '' : ', last of the reigning Bagratids,') : b.ime.split(/,| \(/)[0]) + ' is driven from Kutaisi, and Imereti is annexed.' : '') + (l.length ? (b.ime && !alive('ime') ? ' ' : '') + evLands(l) + evS(l, ' accepts', ' accept') + ' Russian protection.' : ''); }, major: false,
    do() { if (AIa('ime')) annex('ime', 'rus'); for (const f of ['abk', 'tal', 'min']) if (AIa(f) && !F(f).over && !atWar(f, 'rus')) setVassal(f, 'rus'); } },
  { id: 'aslanduz', y: 1812, s: 2, if: () => atWar('rus', 'qaj'), t: 'Aslanduz', x: () => (meIn(['qaj']) ? 'With Napoleon in Moscow, we had hoped for victory. But General Kotlyarevsky has gathered two thousand picked men at the fords of Aslanduz, and he likes to cross a river by night.' : "With Napoleon in Moscow, Persia hopes for victory. But General Kotlyarevsky crosses the Aras by night with two thousand men and destroys the Shah's new European-drilled army at Aslanduz.") + (!friendly('rus', owner('Lankaran')) && owner('Lankaran') !== 'rus' ? ' Next he will march on Lankaran.' : ''),
    do() { const p = friendly('rus', owner('Shusha')) || owns('rus', 'Shusha') ? pid('Shusha') : rusAt(['Ganja', 'Tiflis']); spawnArmy('rus', p, ['gren', 'gren', 'gren', 'jager', 'jager', 'fart', 'dragoon', 'cossack'], ['General Kotlyarevsky', 9, ['night', 'siegem']], yt(1813, 3)); } },
  { id: 'gulistan', y: 1813, s: 2, show: () => alive('rus') && alive('qaj'), t: 'The Treaty of Gulistan', x: () => {
      const far = [['Tiflis', 'Georgia'], ['Shusha', 'Karabakh'], ['Ganja', 'Ganja'], ['Nukha', 'Sheki'], ['Shamakhi', 'Shirvan'], ['Derbent', 'Derbent'], ['Quba', 'Quba'], ['Baku', 'Baku'], ['Lankaran', 'Talysh']].filter(x => !friendly('qaj', owner(x[0]))).map(x => x[1]), left = [['Erivan', 'Erivan'], ['Nakhchivan', 'Nakhchivan']].filter(x => friendly('qaj', owner(x[0]))).map(x => x[1]);
      return 'In the village of Gulistan in Karabakh, Persia signs away her claims to ' + (far.length ? evAnd(far) : 'the lands beyond the mountains') + '.' + (left.length ? ' ' + evAnd(left) + evS(left, ' remains', ' remain') + (meIn(['qaj']) ? ' to us' : ' to the Shah') + ' north of the Aras.' : '') + ' Whoever still holds his own ground today, holds it against the map of Europe.';
    }, do() { G.flags.gulistan = 1; } },
  { id: 'yermolov', y: 1817, s: 1, if: () => alive('rus') && alive('che'), show: () => atWar('rus', 'che'), t: 'Yermolov and the Caucasian War', x: '"I desire that the terror of my name shall guard our frontiers more potently than chains or fortresses." General Yermolov moves the Line forward to the Sunzha, burning villages and cutting roads through the forest. The mountain war has begun; it will last half a century.',
    do() { if (!friendly('che', 'rus')) { declareWar('rus', 'che', { script: yt(1826, 0) }); invade('rus', 'che', RUS_COL.slice(0, 9), ['General Yermolov', 8, ['cruel', 'mtnfox']], yt(1826, 0)); } } },
  { id: 'abolish1', y: 1819, s: 0, if: () => alive('rus'), pre: () => alive('shk'), show: b => b && !alive('shk'), t: 'A Khanate Abolished', x: () => 'Yermolov has no patience with vassal khans. Sheki is abolished on the death of its khan.' + ['shr', 'kar'].filter(f => AIa(f) && F(f).over === 'rus').map(f => ' ' + landName(f) + ' will be next.').slice(0, 1).join(''),
    do() { if (AIa('shk') && F('shk').over === 'rus') annex('shk', 'rus'); } },
  { id: 'abolish2', y: 1820, s: 0, if: () => alive('rus'), do() { if (AIa('shr') && F('shr').over === 'rus') annex('shr', 'rus'); if (owns('rus', 'Derbent')) { for (const f of ['gaz', 'kai']) if (AIa(f)) annex(f, 'rus'); for (const f of ['ava', 'sha']) if (AIa(f) && !F(f).over && !atWar(f, 'rus')) setVassal(f, 'rus'); } } },
  { id: 'opw', y: 1821, s: 1, if: () => alive('ott') && alive('qaj'), show: () => atWar('qaj', 'ott'), t: 'Persia against the Ottomans', x: () => meIn(['qaj']) ? 'The pashas of Erzurum have given shelter to the tribes that raid our pastures, and the quarrel has grown into war with the Sultan. Cholera is on the roads, and neither side will be able to keep an army in the field for long.' : ABBAS() + ', armed with his new regiments, invades eastern Anatolia and beats the Ottomans before Erzurum. Cholera, not the Sultan, will stop him.', major: false, do() { declareWar('qaj', 'ott', { script: yt(1823, 2), noCall: 1, sq: 1 }); } },
  { id: 'abolish3', y: 1822, s: 0, if: () => alive('rus'), do() { if (AIa('kar') && F('kar').over === 'rus') annex('kar', 'rus'); if (AIa('tal') && F('tal').over === 'rus') annex('tal', 'rus'); },
    pre: () => ['kar', 'tal'].filter(alive), show: b => b.some(f => !alive(f)),
    t: () => me() && alive(me()) && F(me()).over === 'rus' ? 'A Letter from Yermolov' : 'The Khans Pensioned Off', x: b => { const l = b.filter(f => !alive(f)); return !l.length || (me() && alive(me()) && F(me()).over === 'rus') ? 'The general informs you that the Emperor has no further need of khans. You are offered a pension and a house in the capital of the province that was your country.' : 'The Emperor has no further need of khans. ' + evLands(l) + evS(l, ' is made a Russian province; its khan has', ' are made Russian provinces; their khans have') + ' fled across the Aras.'; },
    ch: { who: () => !!me() && alive(me()) && F(me()).over === 'rus', opts: [['Flee across the Aras and raise the banner', 'Vassalage ends. War with Russia until 1828. If the Qajars still stand, they send 400 gold.', () => { F(me()).over = null; declareWar('rus', me(), { script: yt(1828, 0) }); if (alive('qaj')) { F(me()).gold += 400; G.ally[K(me(), 'qaj')] = 1; addRel(me(), 'qaj', 30, 'We rose against the Tsar beside them'); } }], ['Accept the pension', 'Your khanate ends. The campaign is over.', () => { G.over = 'pension'; }]] } },
  { id: 'rpw2', y: 1826, s: 2, if: () => alive('rus') && alive('qaj'), pre: () => ['gan', 'shr', 'shk', 'tal', 'kar', 'bak', 'qub'].filter(f => !alive(f)), show: () => atWar('rus', 'qaj'), t: 'The Second Russo-Persian War', x: b => { const l = b.filter(f => alive(f) && F(f).over === 'qaj'); return (meIn(['qaj']) ? 'The mullahs preach the holy war, and no one waits for a declaration: we are at war with the Tsar again.' : ABBAS() + ' crosses the Aras without a declaration of war.') + (l.length ? ' ' + evLands(l) + evS(l, ' rises; the exiled khan rides', ' rise; the exiled khans ride') + ' ' + (meIn(['qaj']) ? 'home and call us to their side.' : 'home behind the Persian army.') : '') + ' For one summer it seems that all Persia has lost may be won back.'; },
    do() { const e = yt(1828, 0); declareWar('qaj', 'rus', { script: e, noCall: 1 }); for (const [f, c] of [['gan', 'Ganja'], ['shr', 'Shamakhi'], ['shk', 'Nukha'], ['tal', 'Lankaran'], ['kar', 'Shusha'], ['bak', 'Baku'], ['qub', 'Quba']]) if (!alive(f) && owns('rus', c) && f !== G.player) { respawn(f, c, START_ARMY.az.slice(0, 6)); setVassal(f, 'qaj'); } if (AIa('qaj')) { let t = null; for (const n of ['Shusha', 'Jabrayil', 'Lankaran', 'Ganja', 'Erivan']) if (owns('rus', n)) { t = pid(n); break; } const a = spawnArmy('qaj', t == null ? F('qaj').cap : t, PERS_HOST.concat(['sarbaz', 'sarbaz', 'sarbaz', 'top']).slice(0, 18), null, e); const c = charsOf('qaj').find(x => x.n.includes('Abbas')); if (c && G.armies[a.id]) setGeneral(c, a); } },
    ch: { who: () => !!me() && alive(me()) && !F(me()).over && !GREAT[me()] && me() !== 'qaj', opts: sideOpts(yt(1828, 0), 'qaj', 'rus') } },
  { id: 'paskevich', y: 1826, s: 3, if: () => atWar('rus', 'qaj'), t: 'Paskevich', x: () => (meIn(['qaj']) ? '' : 'The Persian vanguard is routed at Shamkir by a force far smaller than itself. ') + 'The Tsar\'s favourite, General Paskevich, takes command and marches on ' + evAnd(['Erivan', 'Tabriz'].filter(n => friendly('qaj', owner(n))).concat(['the Aras']).slice(0, 2)) + '.', major: false,
    do() { spawnArmy('rus', rusAt(['Ganja', 'Tiflis', 'Shusha']), RUS_COL.slice(0, 13), ['General Paskevich', 9, ['siegem', 'gunner']], yt(1829, 3)); } },
  { id: 'turkmenchay', y: 1828, s: 0, pre: () => ['eri', 'nax'].filter(alive), show: () => alive('rus') && alive('qaj'), t: 'The Treaty of Turkmenchay', x: b => { const l = b.filter(f => !alive(f)); return (owns('rus', 'Tabriz') ? 'With Tabriz in Russian hands, Persia' : 'Persia') + ' signs at Turkmenchay.' + (l.length ? ' ' + evLands(l) + evS(l, ' passes', ' pass') + ' to Russia,' : '') + ' ' + (meIn(['qaj']) ? (l.length ? 'and on' : 'On') : (l.length ? 'the' : 'The') + ' Shah pays twenty million roubles, and on') + ' the maps of Europe the Aras becomes the border that divides Azerbaijan in two.'; },
    do() { G.flags.turkmenchay = 1; if (AIa('rus')) for (const f of ['eri', 'nax']) if (AIa(f) && (F(f).over === 'qaj' || !F(f).over) && neighborsOf(f).includes('rus')) annex(f, 'rus'); if (AIa('qaj')) F('qaj').gold = Math.max(0, F('qaj').gold - 500); } },
  { id: 'rtw4', y: 1828, s: 1, if: () => alive('rus') && alive('ott'), t: 'The Last War of the Age', x: () => { const l = ['Kars', 'Akhaltsikhe', 'Erzurum'].filter(n => owns('ott', n)); return 'Paskevich turns on the Ottomans' + (l.length ? ': ' + evAnd(l) + evS(l, ' is his objective.', ' are his objectives.') : '.'); }, major: false,
    do() { declareWar('rus', 'ott', { script: yt(1829, 2), noCall: 1, sq: 1 }); if (owns('rus', 'Tiflis')) spawnArmy('rus', pid('Tiflis'), RUS_COL.slice(0, 12), ['General Paskevich', 9, ['siegem', 'gunner']], yt(1829, 3)); }, ch: { who: () => !!me() && alive(me()) && !F(me()).over && !GREAT[me()], opts: sideOpts(yt(1829, 2), 'rus', 'ott') } },
  { id: 'adrianople', y: 1829, s: 2, if: () => alive('rus'), pre: () => ['Akhaltsikhe', 'Akhalkalaki', 'Poti'].filter(n => owns('ott', n)), t: () => alive('ott') ? 'The Treaty of Adrianople' : 'The End of an Age', x: b => { const l = b.filter(n => owns('rus', n)); return (alive('ott') ? 'The Sultan ' + (l.length ? 'cedes ' + evAnd(l) + ' to Russia and ' : '') + 'recognises everything Russia holds in the Caucasus. ' : '') + 'The age of the khanates is over. What remains on the map is what you made of it.'; },
    do() { if (AIa('rus')) for (const n of ['Akhaltsikhe', 'Akhalkalaki', 'Poti']) if (owns('ott', n) && W.P[pid(n)].adj.some(q => G.prov[q].o === 'rus')) transfer(n, 'rus'); } },
];

// ===================== QUESTS / CHRONICLE =====================
// [id, title, text, condition, reward, fromYear, byYear]
const QUESTS_ALL = [
  ['g_coin', 'A Coin in Your Name', 'Sovereignty is the khutba and the coin. Build a Mint.', { b: ['*', 'mint', 1] }, { pres: 10, gold: 100 }],
  ['g_learn', 'The Borrowed Arts', 'Master ten technologies by study, trade, theft or treaty.', { techs: 10 }, { pres: 15, know: 40 }],
  ['g_guns', 'Thunder of the Topkhana', 'Field your own cannon: learn the Gun Foundry.', { tech: 'foundry' }, { pres: 15, unit: ['top', 1] }],
  ['g_neworder', 'A New Order', 'Raise regiments in the European manner: learn the New Order Army.', { tech: 'nizam' }, { pres: 30, unit: ['sarbaz', 2] }],
  ['g_trade', 'Crossroads of Caravans', 'Hold trade agreements with six states.', { trade: 6 }, { gold: 250, pres: 10 }],
  ['g_1813', 'Gulistan Ignored', 'Be independent, with ten provinces, when the Treaty of Gulistan is signed.', { flag: 'gulistan', indep: 1, n: 10 }, { pres: 40 }, 0, 1813],
  ['g_1830', 'Still Standing', 'Reach 1830 as an independent ruler.', { year: 1830, indep: 1 }, { pres: 60 }],
];
const QUESTS = {
  kar: [
    ['k1', 'The Fortress on the Rock', 'Bayat was too exposed, Shahbulag too small. Panah Ali Khan needs an eagle\'s nest no army can take. Raise a Fortress at Shusha — Panahabad.', { b: ['Shusha', 'fort', 2] }, { gold: 150, pres: 10 }, 0, 1757],
    ['k2', 'Panahabadi', 'Strike silver coin in the name of Panahabad.', { b: ['Shusha', 'mint', 1] }, { pres: 12, gold: 150 }],
    ['k3', 'The Five Melikdoms', 'The Armenian meliks of Khamsa must be the khan\'s men. Hold Khachen, Dizak and Gulistan, and guarantee their faith (Tolerance of Faiths).', { own: ['Khachen', 'Dizak', 'Gulistan'], tech: 'toler' }, { order: 10, pres: 15 }],
    ['k4', 'Lord of Both Banks', 'Ibrahim Khalil made Ganja, Nakhchivan and Karadagh do his bidding. Make each your vassal — or take their capitals.', { sub: ['gan', 'nax', 'qdg'] }, { gold: 400, pres: 30 }],
    ['k5', 'Thirty-Three Days', 'When the Shah comes, do not submit — and still hold Shusha when he lies dead.', { flag: 'shushaHeld' }, { pres: 50, trait: 'defend' }, 1795, 1797],
    ['k6', "Vagif's Divan", 'A court worthy of the vizier-poet: build the Grand Court at Shusha.', { b: ['Shusha', 'court', 3] }, { know: 80, pres: 20 }],
    ['k7', 'The Khanate Endures', 'In 1830, rule an independent Karabakh of fourteen provinces from Shusha.', { year: 1830, indep: 1, own: ['Shusha'], n: 14 }, { pres: 100 }],
  ],
  qub: [
    ['q1', 'Gate of Gates', 'Derbent bars the road between the mountains and the sea. Take it.', { own: ['Derbent'] }, { gold: 250, pres: 20 }, 0, 1770],
    ['q2', 'The Fisheries of Salyan', 'Hold Salyan and its sturgeon weirs on the Kura.', { own: ['Salyan'] }, { gold: 200, pres: 10 }],
    ['q3', 'The Baku Marriage', 'Bind Baku to Quba — as vassal or ally.', { ally: 'bak' }, { pres: 15, gold: 100 }],
    ['q4', 'Master of Shirvan', 'Rule in Shamakhi.', { own: ['Shamakhi'] }, { pres: 25, gold: 300 }],
    ['q5', 'Gavdushan Avenged', 'Defeat the Utsmi of Kaitag in battle.', { winsVs: ['kai', 1] }, { pres: 20, trait: 'vict' }],
    ['q6', 'A Friend in St Petersburg', 'Fatali Khan courted the Empress without ever becoming her subject. Reach relations of 60 with Russia while independent.', { rel: ['rus', 60], indep: 1 }, { gold: 300, know: 60 }],
    ['q7', 'The North-Eastern Union', 'Hold Quba, Derbent, Shamakhi and Salyan, with Baku yours or your vassal\'s, and twenty-five provinces in all.', { own: ['Quba', 'Derbent', 'Shamakhi', 'Salyan'], sub: ['bak'], n: 25 }, { pres: 100 }],
  ],
  shk: [
    ['s1', 'Gələrsən-Görərsən', '"Come and you will see," Haji Chalabi answered when Nadir demanded his surrender. Raise a Fortress at Nukha.', { b: ['Nukha', 'fort', 2] }, { pres: 12, gold: 100 }, 0, 1756],
    ['s2', 'The Kings Humbled', 'Defeat the Georgian kings in battle.', { winsVs: ['geo', 1] }, { pres: 30, trait: 'vict' }],
    ['s3', 'Silk of Nukha', 'Build the Great Works at Nukha.', { b: ['Nukha', 'works', 3] }, { gold: 300, pres: 15 }],
    ['s4', 'Sheki, Arash and Qabala', 'Hold Arash and Qutqashen and add Goychay to them.', { own: ['Arash', 'Qutqashen', 'Goychay'] }, { pres: 15, gold: 150 }],
    ['s5', 'The Palace of the Khans', "Build the Khan's Palace at Nukha, with its windows of shebeke glass.", { b: ['Nukha', 'court', 2] }, { pres: 25, know: 40 }],
    ['s6', 'Friends beyond the Mountains', 'Keep Jar-Balakan as ally or vassal and win five battles.', { ally: 'jar', wins: 5 }, { pres: 20, unit: ['lezgi', 2] }],
    ['s7', 'No Master', 'In 1830, rule an independent Sheki of twelve provinces.', { year: 1830, indep: 1, own: ['Nukha'], n: 12 }, { pres: 100 }],
  ],
  shr: [
    ['h1', 'One Shamakhi', 'Old city and new must have one master and one wall. Build a Fortress at Shamakhi.', { b: ['Shamakhi', 'fort', 2] }, { pres: 12, gold: 100 }],
    ['h2', 'The Silk Road North', 'Shirvan silk goes to Astrakhan. Trade with Russia and build the Grand Bazaar at Shamakhi.', { tradeWith: 'rus', b: ['Shamakhi', 'market', 3] }, { gold: 400, pres: 15 }],
    ['h3', 'No Partition', 'In 1770, still rule Shamakhi and Aghsu as an independent khan.', { year: 1770, indep: 1, own: ['Shamakhi', 'Aghsu'] }, { pres: 30, gold: 200 }, 0, 1771],
    ['h4', 'Masters of the Kura', 'Hold Javad, Salyan and Zardab.', { own: ['Javad', 'Salyan', 'Zardab'] }, { gold: 300, pres: 20 }],
    ['h5', 'Fit-dagh', 'Mustafa Khan kept his treasury on a mountain no cannon could reach. Build a Citadel at Lahij.', { b: ['Lahij', 'fort', 3] }, { pres: 20, trait: 'defend' }],
    ['h6', 'Shirvanshah', 'Hold Shamakhi, Baku, Quba and twenty provinces — the old realm of the Shirvanshahs.', { own: ['Shamakhi', 'Baku', 'Quba'], n: 20 }, { pres: 100 }],
  ],
  gan: [
    ['n1', 'The Walls of Ganja', 'Build a Citadel at Ganja.', { b: ['Ganja', 'fort', 3] }, { pres: 20, gold: 100 }],
    ['n2', 'Shamshadil and Qazakh', 'The sultanates on the Georgian march belong to Ganja. Hold both.', { own: ['Shamshadil', 'Qazakh'] }, { pres: 20, gold: 200 }],
    ['n3', 'Between Two Masters', 'In 1790, rule Ganja as vassal of no one.', { year: 1790, indep: 1, own: ['Ganja'] }, { pres: 30 }, 0, 1791],
    ['n4', "Javad Khan's Answer", 'Defeat a Russian army in battle.', { winsVs: ['rus', 1] }, { pres: 40, trait: 'lion' }],
    ['n5', 'The Lion of Ganja', 'Hold Ganja, independent, in 1810.', { year: 1810, indep: 1, own: ['Ganja'] }, { pres: 60 }, 1800, 1811],
    ['n6', 'House of Ziyadoghlu', 'Hold Ganja, Shamkir, Barda, Qazakh and twelve provinces.', { own: ['Ganja', 'Shamkir', 'Barda', 'Qazakh'], n: 12 }, { pres: 60 }],
  ],
  geo: [
    ['e1', 'One Crown', 'Build the Palace at Tiflis and unite Kartli and Kakheti under one sceptre.', { b: ['Tiflis', 'court', 2] }, { pres: 20, order: 8 }, 0, 1765],
    ['e2', 'Lekianoba Ended', 'End the Lezgin raids: make Jar-Balakan your vassal or take Jar.', { sub: ['jar'] }, { pres: 25, gold: 200 }],
    ['e3', 'The Khans Pay Tribute', 'Make Ganja and Erivan your vassals, or take their capitals.', { sub: ['gan', 'eri'] }, { gold: 400, pres: 30 }],
    ['e4', 'Aspindza', 'Defeat an Ottoman army in battle.', { winsVs: ['ott', 1] }, { pres: 30, trait: 'vict' }],
    ['e5', 'Krtsanisi Reversed', 'Do not submit to the Shah, and hold Tiflis when he dies.', { flag: 'tiflisHeld' }, { pres: 60 }, 1795, 1797],
    ['e6', 'All Georgia', 'Hold Tiflis, Kutaisi and Akhaltsikhe.', { own: ['Tiflis', 'Kutaisi', 'Akhaltsikhe'] }, { pres: 60, gold: 300 }],
    ['e7', 'Neither Shah nor Tsar', 'In 1830, an independent Georgian king still reigns in Tiflis.', { year: 1830, indep: 1, own: ['Tiflis'] }, { pres: 120 }],
  ],
  qaj: [
    ['j1', 'Mazandaran and the Capital', 'Hold Astarabad, Sari and Tehran.', { own: ['Astarabad', 'Sari', 'Tehran'] }, { gold: 300, pres: 20 }],
    ['j2', 'The End of the Zands', 'Destroy or subject the Zand Realm.', { sub: ['znd'] }, { pres: 40, gold: 400 }],
    ['j3', 'Iraq-i Ajam', 'Hold Qazvin, Qom, Hamadan and Kashan.', { own: ['Qazvin', 'Qom', 'Hamadan', 'Kashan'] }, { pres: 30, gold: 300 }],
    ['j4', 'Azerbaijan Submits', 'Hold Tabriz and have five vassals.', { own: ['Tabriz'], vassals: 5 }, { pres: 30 }],
    ['j5', 'Shusha and Tiflis', 'Take both cities that defied Agha Mohammad.', { own: ['Shusha', 'Tiflis'] }, { pres: 80 }],
    ['j6', 'Nizam-i Jadid', "Abbas Mirza's dream: learn the New Order Army.", { tech: 'nizam' }, { pres: 30, unit: ['sarbaz', 3] }],
    ['j7', 'The Aras Is Not a Border', 'In 1830 hold Erivan, Nakhchivan, Shusha, Ganja and Baku.', { year: 1830, own: ['Erivan', 'Nakhchivan', 'Shusha', 'Ganja', 'Baku'] }, { pres: 150 }],
  ],
  znd: [
    ['z1', 'Vakil of the People', 'Hold Qazvin, Tehran, Qom and Kashan.', { own: ['Qazvin', 'Tehran', 'Qom', 'Kashan'] }, { pres: 30, gold: 300 }],
    ['z2', 'The Qajars Tamed', 'Destroy or subject the Qajars.', { sub: ['qaj'] }, { pres: 40, gold: 300 }],
    ['z3', 'Hostages at Court', 'Have six vassals.', { vassals: 6 }, { pres: 40 }],
    ['z4', 'The Bazaar of the Vakil', 'Build the Grand Bazaar at Hamadan.', { b: ['Hamadan', 'market', 3] }, { gold: 400, pres: 15 }],
    ['z5', 'A House that Lasts', 'In 1800 the Zands still rule thirty provinces.', { year: 1800, n: 30 }, { pres: 100 }, 0, 1801],
  ],
  eri: [
    ['r1', 'The Fortress of the Sardar', 'Build a Barracks beside the citadel of Erivan.', { b: ['Erivan', 'barracks', 2] }, { pres: 12, gold: 100 }],
    ['r2', 'Uchkilsa', 'Guarantee the See of Echmiadzin: learn Tolerance of Faiths and hold Uchkilsa.', { tech: 'toler', own: ['Uchkilsa'] }, { order: 10, gold: 200 }],
    ['r3', 'Erekle Refused', 'In 1785 pay tribute to no one.', { year: 1785, indep: 1, own: ['Erivan'] }, { pres: 30 }, 0, 1786],
    ['r4', 'Tsitsianov Repulsed', 'Defeat a Russian army in battle.', { winsVs: ['rus', 1] }, { pres: 40, trait: 'defend' }],
    ['r5', 'The Last Khanate', 'Hold Erivan in 1830.', { year: 1830, own: ['Erivan'] }, { pres: 100 }],
  ],
  nax: [
    ['x1', 'Salt of Nakhchivan', 'Build Manufactures on the salt mines of Nakhchivan.', { b: ['Nakhchivan', 'works', 2] }, { gold: 200, pres: 10 }],
    ['x2', 'Kangarli Horse', 'Build a Stud Farm and field twelve units.', { b: ['*', 'stable', 2], units: 12 }, { pres: 15, unit: ['noker', 1] }],
    ['x3', 'Zangezur', 'Hold Sisian, Gorus and Kapan.', { own: ['Sisian', 'Gorus', 'Kapan'] }, { pres: 25, gold: 200 }],
    ['x4', 'Both Sides of the River', 'Hold Nakhchivan in 1830.', { year: 1830, own: ['Nakhchivan'] }, { pres: 80 }],
  ],
  bak: [
    ['b1', 'Black Gold, White Salt', 'Build Manufactures on the naphtha wells of Baku and learn Naphtha & Salt Works.', { b: ['Baku', 'works', 2], tech: 'naphtha' }, { gold: 250, pres: 10 }],
    ['b2', 'The Best Harbour on the Caspian', 'Build a Harbour at Baku and trade with Russia.', { b: ['Baku', 'port', 2], tradeWith: 'rus' }, { gold: 300, pres: 15 }],
    ['b3', 'Absheron and Beyond', 'Hold eight provinces.', { n: 8 }, { pres: 25 }],
    ['b4', 'The Keys Stay Here', 'Hold Baku, independent, in 1810.', { year: 1810, indep: 1, own: ['Baku'] }, { pres: 80 }, 1800, 1811],
  ],
  der: [
    ['d1', 'Naryn-Kala', 'Raise a Barracks beside the citadel of Derbent.', { b: ['Derbent', 'barracks', 2] }, { pres: 10, gold: 100 }],
    ['d2', 'Not Quba\'s', 'In 1770 Derbent is still its own khanate.', { year: 1770, indep: 1, own: ['Derbent'] }, { pres: 40 }, 0, 1771],
    ['d3', 'The Madder Fields', 'Build Manufactures at Derbent and learn Sericulture.', { b: ['Derbent', 'works', 2], tech: 'seri' }, { gold: 250 }],
    ['d4', 'Lord of the Pass', 'Hold Derbent, Quba and Tarki.', { own: ['Derbent', 'Quba', 'Tarki'] }, { pres: 80 }],
  ],
  jav: [
    ['v1', 'Where the Rivers Meet', 'Build a Fortress at Javad.', { b: ['Javad', 'fort', 2] }, { pres: 12 }],
    ['v2', 'Caviar for the Tsar', 'Build a Fishing Wharf at Salyan and trade with Russia.', { b: ['Salyan', 'port', 1], tradeWith: 'rus' }, { gold: 250 }],
    ['v3', 'The Shahsevan Pastures', 'Hold Mughan, Germi and Bilasuvar.', { own: ['Mughan', 'Germi', 'Bilasuvar'] }, { pres: 20, unit: ['elat', 2] }],
    ['v4', 'Nobody\'s Vassal', 'Reach 1800 independent, with eight provinces.', { year: 1800, indep: 1, n: 8 }, { pres: 80 }],
  ],
  tal: [
    ['t1', 'The Forest Fastness', 'Build a Fortress at Lankaran.', { b: ['Lankaran', 'fort', 2] }, { pres: 12, gold: 100 }],
    ['t2', 'Rice and Silk', 'Build a Kahriz Network at Lankaran.', { b: ['Lankaran', 'farm', 2] }, { gold: 200 }],
    ['t3', 'Gilan Humbled', 'Take Hashtpar from Gilan.', { own: ['Hashtpar'] }, { pres: 25, gold: 200 }],
    ['t4', 'Between the Bear and the Lion', 'Hold Lankaran, independent, in 1813.', { year: 1813, indep: 1, own: ['Lankaran'] }, { pres: 80 }, 1800, 1814],
  ],
  ili: [
    ['i1', 'The Sultan\'s Tower', 'Build a Fortress at Ilisu.', { b: ['Ilisu', 'fort', 2] }, { pres: 12 }],
    ['i2', 'The Tsakhur Valleys', 'Hold Rutul and Akhty.', { own: ['Rutul', 'Akhty'] }, { pres: 20, unit: ['high', 2] }],
    ['i3', 'Lord of the Alazani', 'Hold ten provinces.', { n: 10 }, { pres: 60 }],
  ],
  jar: [
    ['a1', 'The Free Communities', 'Win three battles.', { wins: 3 }, { pres: 15, unit: ['high', 2] }],
    ['a2', 'Kakheti Pays', 'The raiders mean to stay this time. Take Signagi.', { own: ['Signagi'] }, { gold: 300, pres: 25 }],
    ['a3', 'Jar Unconquered', 'Hold Jar, independent, in 1810.', { year: 1810, indep: 1, own: ['Jar'] }, { pres: 80 }, 1800, 1811],
  ],
  tab: [
    ['ta1', 'The Greatest Bazaar', 'Build the Grand Bazaar at Tabriz.', { b: ['Tabriz', 'market', 3] }, { gold: 400, pres: 15 }],
    ['ta2', 'After the Earthquake', 'In 1790 Tabriz again holds 25,000 souls.', { year: 1790, pop: ['Tabriz', 25] }, { pres: 30 }, 1780, 1795],
    ['ta3', 'Seat of Azerbaijan', 'Hold Tabriz, Maragha, Khoy and Ardabil.', { own: ['Tabriz', 'Maragha', 'Khoy', 'Ardabil'] }, { pres: 80 }],
  ],
  urm: [
    ['u1', 'Heir of Nadir', 'Fath-Ali Khan Afshar means to rule all Azerbaijan. Hold Urmia, Tabriz and Maragha.', { own: ['Urmia', 'Tabriz', 'Maragha'] }, { pres: 40, gold: 300 }, 0, 1765],
    ['u2', 'Shusha Must Fall', 'Take Shusha.', { own: ['Shusha'] }, { pres: 60 }],
    ['u3', 'The Vakil Defied', 'Defeat the Zands in battle.', { winsVs: ['znd', 1] }, { pres: 40, trait: 'vict' }],
    ['u4', 'Afshar Azerbaijan', 'Hold twenty-five provinces.', { n: 25 }, { pres: 80 }],
  ],
  khy: [
    ['y1', 'House of Dunbuli', 'Build the Khan\'s Palace at Khoy.', { b: ['Khoy', 'court', 2] }, { pres: 20 }],
    ['y2', 'The Road to Erzurum', 'Trade with the Ottomans and build a Caravanserai at Khoy.', { tradeWith: 'ott', b: ['Khoy', 'market', 2] }, { gold: 300 }],
    ['y3', 'Tabriz for the Dunbulis', 'Hold Tabriz.', { own: ['Tabriz'] }, { pres: 60 }],
  ],
  mak: [
    ['m1', 'The Castle in the Cliff', 'Build a Citadel at Maku.', { b: ['Maku', 'fort', 3] }, { pres: 25 }],
    ['m2', 'Guardian of the March', 'Hold Bayazit.', { own: ['Bayazit'] }, { pres: 30, gold: 200 }],
    ['m3', 'The Khanate that Outlived Them All', 'Hold Maku, independent, in 1830.', { year: 1830, indep: 1, own: ['Maku'] }, { pres: 100 }],
  ],
  qdg: [
    ['g1', 'Copper of Karadagh', 'Build Manufactures at Ahar.', { b: ['Ahar', 'works', 2] }, { gold: 200 }],
    ['g2', 'The Aras Fords', 'Hold Ordubad and Jabrayil.', { own: ['Ordubad', 'Jabrayil'] }, { pres: 30 }],
    ['g3', 'The Black Mountain Free', 'Reach 1800 independent, with eight provinces.', { year: 1800, indep: 1, n: 8 }, { pres: 80 }],
  ],
  ard: [
    ['ar1', 'Shrine of the Safavids', 'Build a Great Madrasa at Ardabil.', { b: ['Ardabil', 'school', 3] }, { pres: 25, know: 40 }],
    ['ar2', 'Shahsevan Confederacy', 'Hold Mughan, Germi and Meshkin and build a Stud Farm.', { own: ['Mughan', 'Germi', 'Meshkin'], b: ['*', 'stable', 2] }, { pres: 20, unit: ['noker', 2] }],
    ['ar3', 'The Road to the Sea', 'Take Astara and reach the Caspian.', { own: ['Astara'] }, { pres: 40, gold: 200 }],
  ],
  sar: [
    ['sa1', 'Shaqaqi Riders', 'Field twelve units.', { units: 12 }, { pres: 15 }],
    ['sa2', 'Kingmakers', 'Sadeq Khan Shaqaqi once seized the crown jewels and bid for the throne. Hold Tabriz and Ardabil.', { own: ['Tabriz', 'Ardabil'] }, { pres: 80 }],
    ['sa3', 'The Qaflankuh Pass', 'Hold Mianeh and Zanjan.', { own: ['Mianeh', 'Zanjan'] }, { pres: 30, gold: 200 }],
  ],
  mar: [
    ['ma1', 'The Observatory City', 'Build a Madrasa at Maragha.', { b: ['Maragha', 'school', 2] }, { know: 50, pres: 10 }],
    ['ma2', 'Orchards of the Lake', 'Build Manufactures at Maragha.', { b: ['Maragha', 'works', 2] }, { gold: 200 }],
    ['ma3', 'Muqaddam Ascendant', 'Hold Maragha, Urmia and Sauj Bulaq.', { own: ['Maragha', 'Urmia', 'Sauj Bulaq'] }, { pres: 80 }],
  ],
  zan: [
    ['zn1', 'Blades of Zanjan', 'Build Manufactures at Zanjan.', { b: ['Zanjan', 'works', 2] }, { gold: 200, pres: 10 }],
    ['zn2', 'Zulfaqar\'s Ambition', 'Hold Qazvin.', { own: ['Qazvin'] }, { pres: 40, gold: 300 }],
    ['zn3', 'The Dome of Soltaniyeh', 'Hold twelve provinces.', { n: 12 }, { pres: 60 }],
  ],
  gil: [
    ['gi1', 'Silk for Astrakhan', 'Build the Great Works at Rasht and trade with Russia.', { b: ['Rasht', 'works', 3], tradeWith: 'rus' }, { gold: 500, pres: 15 }],
    ['gi2', 'The Port of Anzali', 'Build a Harbour at Anzali.', { b: ['Anzali', 'port', 2] }, { gold: 250 }],
    ['gi3', 'Hedayatollah\'s Independence', 'Hold Rasht, independent, in 1790.', { year: 1790, indep: 1, own: ['Rasht'] }, { pres: 80 }, 0, 1791],
  ],
  ime: [
    ['im1', 'Khresili', 'Defeat an Ottoman army in battle.', { winsVs: ['ott', 1] }, { pres: 40, trait: 'vict' }, 0, 1770],
    ['im2', 'No More Slave Ships', 'Take Poti from the Ottomans.', { own: ['Poti'] }, { pres: 30, gold: 200 }],
    ['im3', 'Lord of the West', 'Make Mingrelia your vassal or take Zugdidi; hold Ozurgeti.', { sub: ['min'], own: ['Ozurgeti'] }, { pres: 40 }],
    ['im4', 'The Last Bagratid Throne', 'Hold Kutaisi, independent, in 1815.', { year: 1815, indep: 1, own: ['Kutaisi'] }, { pres: 100 }, 1800, 1816],
  ],
  min: [
    ['mi1', 'House of Dadiani', 'Build a Palace at Zugdidi.', { b: ['Zugdidi', 'court', 2] }, { pres: 20 }],
    ['mi2', 'The Coast is Ours', 'Hold Poti and Anaklia.', { own: ['Poti', 'Anaklia'] }, { pres: 30, gold: 200 }],
    ['mi3', 'Odishi and Svaneti', 'Hold Mestia and eight provinces.', { own: ['Mestia'], n: 8 }, { pres: 60 }],
  ],
  abk: [
    ['ab1', 'Sukhum-Kale', 'Build a Fortress at Sukhumi.', { b: ['Sukhumi', 'fort', 2] }, { pres: 15 }],
    ['ab2', 'Between Porte and Tsar', 'Trade with the Ottomans and reach relations of 20 with Russia.', { tradeWith: 'ott', rel: ['rus', 20] }, { gold: 300 }],
    ['ab3', 'From Gagra to the Inguri', 'Hold Zugdidi.', { own: ['Zugdidi'] }, { pres: 60 }],
  ],
  sha: [
    ['sh1', 'Shamkhal, Wali of Dagestan', 'Hold Tarki, Endirey and Bashly.', { own: ['Tarki', 'Endirey', 'Bashly'] }, { pres: 30 }],
    ['sh2', 'Salt Lakes of Tarki', 'Build Manufactures at Tarki and trade with Russia.', { b: ['Tarki', 'works', 2], tradeWith: 'rus' }, { gold: 300 }],
    ['sh3', 'The Old Title Made Real', 'Hold twelve provinces.', { n: 12 }, { pres: 80 }],
  ],
  ava: [
    ['av1', 'Protection Money', 'Umma Khan took tribute from Georgia, Sheki, Quba and Karabakh alike. Have three vassals.', { vassals: 3 }, { gold: 500, pres: 40 }],
    ['av2', 'The Road to Kakheti', 'Take Telavi.', { own: ['Telavi'] }, { pres: 40, gold: 300 }],
    ['av3', 'Khunzakh Unbowed', 'Build a Citadel at Khunzakh.', { b: ['Khunzakh', 'fort', 3] }, { pres: 25 }],
    ['av4', 'Nutsal of All the Mountains', 'Hold Khunzakh, Kumukh and Akusha.', { own: ['Khunzakh', 'Kumukh', 'Akusha'] }, { pres: 80 }],
  ],
  gaz: [
    ['gz1', 'The Claim on Shirvan', 'The house of Surkhay once ruled Shamakhi. Take it back.', { own: ['Shamakhi'] }, { pres: 60, gold: 300 }],
    ['gz2', 'The Kura Plain', 'Hold Kurakh, Akhty and Rutul.', { own: ['Kurakh', 'Akhty', 'Rutul'] }, { pres: 25 }],
    ['gz3', 'Surkhay the Indomitable', 'Defeat a Russian army in battle.', { winsVs: ['rus', 1] }, { pres: 50, trait: 'mtnfox' }],
  ],
  kai: [
    ['ka1', 'The Armourers of Kubachi', 'Build Manufactures at Kubachi.', { b: ['Kubachi', 'works', 2] }, { gold: 200, pres: 10 }],
    ['ka2', 'Gavdushan', 'Defeat Quba in battle.', { winsVs: ['qub', 1] }, { pres: 30, trait: 'vict' }],
    ['ka3', 'Utsmi at the Gate', 'Take Derbent.', { own: ['Derbent'] }, { pres: 70 }],
  ],
  kab: [
    ['kb1', 'The Princes United', 'Build a Palace at Baksan where the princes can meet under one roof.', { b: ['Baksan', 'court', 2] }, { pres: 20 }],
    ['kb2', 'Mozdok Returned', 'Hold Mozdok in 1770.', { year: 1770, own: ['Mozdok'] }, { pres: 40 }, 1763, 1771],
    ['kb3', 'Masters of the Passes', 'Hold Dzaudzhikau and Alagir.', { own: ['Dzaudzhikau', 'Alagir'] }, { pres: 30, gold: 200 }],
    ['kb4', 'Free Kabarda', 'Reach 1810 independent.', { year: 1810, indep: 1 }, { pres: 80 }],
  ],
  che: [
    ['c1', 'The Teips in Council', 'Keep a Muster Field at Aldy.', { b: ['Aldy', 'barracks', 1] }, { pres: 10 }],
    ['c2', 'The Victorious', 'Defeat a Russian army in battle.', { winsVs: ['rus', 1] }, { pres: 50, trait: 'vict' }],
    ['c3', 'Kizlyar Burns', 'Take Kizlyar.', { own: ['Kizlyar'] }, { pres: 60, gold: 300 }],
    ['c4', 'The Forest Holds', 'Hold Aldy and Vedeno, independent, in 1826.', { year: 1826, indep: 1, own: ['Aldy', 'Vedeno'] }, { pres: 100 }],
  ],
  cir: [
    ['ci1', 'Adyghe Khabze', 'Win three battles.', { wins: 3 }, { pres: 15 }],
    ['ci2', 'The Kuban Shore', 'Hold Kuban Steppe and Karachay.', { own: ['Kuban Steppe', 'Karachay'] }, { pres: 30 }],
    ['ci3', 'Free Circassia', 'Reach 1830 independent, with eight provinces.', { year: 1830, indep: 1, n: 8 }, { pres: 100 }],
  ],
  nog: [
    ['no1', 'The Hordes Gathered', 'Field twelve units.', { units: 12 }, { pres: 15 }],
    ['no2', 'Old Scores', 'Defeat the Kalmyks in battle.', { winsVs: ['kal', 1] }, { pres: 30 }],
    ['no3', 'The Steppe Kept', 'In 1790 still hold Kuban Steppe and Kuma Steppe.', { year: 1790, own: ['Kuban Steppe', 'Kuma Steppe'] }, { pres: 100 }, 0, 1791],
  ],
  kal: [
    ['kl1', 'The Khan\'s Urga', 'Build a School of Tsanid for your lamas.', { b: ['*', 'school', 2] }, { pres: 15, know: 30 }],
    ['kl2', 'Guardians of the Tsar\'s Steppe', 'Defeat the Nogai in battle and reach relations of 50 with Russia.', { winsVs: ['nog', 1], rel: ['rus', 50] }, { gold: 300, pres: 20 }],
    ['kl3', 'The Khanate that Stayed', 'Choose to remain on the Volga — and still rule seven provinces in 1800.', { flag: 'kalStay', year: 1800, n: 7 }, { pres: 100 }, 0, 1800],
  ],
  adl: [
    ['ad1', 'The Walis of Senna', 'Build the Khan\'s Palace at Sanandaj.', { b: ['Sanandaj', 'court', 2] }, { pres: 20 }],
    ['ad2', 'Baban Rivalry', 'Take Sulaymaniyah from the Baban pashas.', { own: ['Sulaymaniyah'] }, { pres: 40, gold: 300 }],
    ['ad3', 'Kermanshah', 'Hold Kermanshah.', { own: ['Kermanshah'] }, { pres: 40, gold: 300 }],
    ['ad4', 'The Oldest House', 'Reach 1830 holding Sanandaj.', { year: 1830, own: ['Sanandaj'] }, { pres: 80 }],
  ],
  afs: [
    ['af1', 'A Throne Worth Having', 'Hold Qazvin, Tehran and Hamadan in 1755.', { year: 1755, own: ['Qazvin', 'Tehran', 'Hamadan'] }, { pres: 50 }, 0, 1756],
    ['af2', 'Rivals Crushed', 'Destroy or subject both Zands and Qajars.', { sub: ['znd', 'qaj'] }, { pres: 100 }],
    ['af3', 'Nadir\'s Empire Restored', 'Hold forty provinces.', { n: 40 }, { pres: 150 }],
  ],
};

// ===================== FEATURED CAMPAIGNS =====================
const CAMPAIGNS = [
  { f: 'kar', title: "The Eagle's Nest", diff: 'Hard', txt: "1748. Nadir Shah was murdered last summer, and his empire is carrion. Panah Ali of the Javanshir has gathered the tribes of Karabakh and declared himself khan — but he has no capital worth the name. Build Shusha on its rock, bend the five Armenian melikdoms, and survive the Qajar, the Afshar, the Zand and at last the Russian." },
  { f: 'qub', title: 'The Gatherer of Lands', diff: 'Normal', txt: "Quba is a small khanate in the foothills, but its heir Fatali, still a boy, will be the cleverest prince in the Caucasus. Derbent, Baku, Shamakhi, Salyan: unite the north-east by marriage, gold and the sword, court the Empress without becoming her servant, and survive the coalition that must come." },
  { f: 'shk', title: 'Come and You Will See', diff: 'Hard', txt: "Haji Chalabi rose against Nadir himself and lived. Now the kings of Georgia and every neighbouring khan mean to finish what the Shah could not. Sheki has silk, mountains at its back, and the swords of Jar. It will need all three." },
  { f: 'shr', title: 'The Silk Realm', diff: 'Normal', txt: "Shirvan is the richest land between the mountains and the Kura — and therefore everybody's prey. Two cities named Shamakhi, two rival houses, and Quba and Sheki already sharpening their knives. Reunite it, make it rich, and make it dangerous." },
  { f: 'gan', title: 'The Lion of Ganja', diff: 'Very Hard', txt: "The Ziyadoghlu Qajars have held Ganja for two centuries. Georgia claims it, Karabakh covets it, and one winter a Russian prince will stand before the walls demanding the keys. History remembers Javad Khan's answer. Give it — and this time, win." },
  { f: 'geo', title: 'Neither Shah nor Tsar', diff: 'Normal', txt: "Teimuraz holds Kartli, his son Erekle holds Kakheti. Make the two kingdoms one. Lezgin raiders bleed the land every summer; the Ottomans hold the west; Persia will return. Russia will offer protection. Protection has a price: the kingdom itself." },
  { f: 'qaj', title: 'The Peacock Throne', diff: 'Normal', txt: "The Qajars hold Astarabad and little else. But the tribe is fierce, Mazandaran is rich, and a boy named Agha Mohammad is growing up at court. Destroy the Zands, take Tehran, and bring the lost provinces of the Caucasus back to Iran before Russia arrives." },
  { f: 'eri', title: 'The Last Khanate', diff: 'Hard', txt: "Erivan's citadel on the Zangi is the strongest in the land, and three empires want it. Georgian kings demand tribute, Ottoman pashas watch from Kars, and Russia will besiege you twice. In history Erivan falls last of all the khanates, in 1827. Make it not fall at all." },
  { f: 'tal', title: 'Between the Bear and the Lion', diff: 'Hard', txt: "A strip of rice fields and rainforest between the mountains and the Caspian. Gilan presses from the south, the Shah demands obedience, and one day the Russian fleet will anchor off Lankaran. A small khanate must choose its protectors carefully." },
  { f: 'urm', title: 'Heir of Nadir', diff: 'Normal', txt: "Fath-Ali Khan Afshar commands the best army in Azerbaijan and means to rule it all, from Tabriz to Shusha. Two things will stand in his way: an eagle's nest not yet built in Karabakh, and a quiet man named Karim Khan." },
];
if (typeof module !== 'undefined') module.exports = {};
