'use strict';
// ===================== AZERBAIJANI LATIN SPELLINGS =====================
// Province keys stay English inside the rules; these are the names shown to the player.
const AZP = {
  Shusha: 'Şuşa', Shahbulag: 'Şahbulaq', Barda: 'Bərdə', Khachen: 'Xaçın', Dizak: 'Dizaq', Jabrayil: 'Cəbrayıl', Kapan: 'Qafan', Zangilan: 'Zəngilan', Ganja: 'Gəncə', Shamkir: 'Şəmkir', Samukh: 'Samux', Dashkasan: 'Daşkəsən', Gulistan: 'Gülüstan',
  Nukha: 'Nuxa', Vartashen: 'Vartaşen', Qutqashen: 'Qutqaşın', Arash: 'Ərəş', Mingachevir: 'Mingəçevir', Ilisu: 'İlisu', Qakh: 'Qax', Tsakhur: 'Saxur', Almalo: 'Almalı', Jar: 'Car', Balakan: 'Balakən', Mukhakh: 'Muxax',
  Shamakhi: 'Şamaxı', Aghsu: 'Ağsu', Lahij: 'Lahıc', Goychay: 'Göyçay', Kurdamir: 'Kürdəmir', Maraza: 'Mərəzə', Navahi: 'Nəvahi', Zardab: 'Zərdab', Khudat: 'Xudat', Mushkur: 'Müşkür', Shabran: 'Şabran', Khinalug: 'Xınalıq', Gilgilchay: 'Gilgilçay',
  Derbent: 'Dərbənd', Baku: 'Bakı', Mashtaga: 'Maştağa', Zira: 'Zirə', Sangachal: 'Səngəçal', Javad: 'Cavad', 'Kura Mouth': 'Kür ağzı', Mughan: 'Muğan', Bilasuvar: 'Biləsuvar', Lankaran: 'Lənkəran', Arkivan: 'Ərkivan', Vargaduz: 'Vərgədüz',
  Nakhchivan: 'Naxçıvan', Sharur: 'Şərur', Julfa: 'Culfa', Alinja: 'Əlincə', Daralayaz: 'Dərələyəz', Sisian: 'Sisyan', Erivan: 'İrəvan', Uchkilsa: 'Üçkilsə', Karbi: 'Kərbi', Shuragel: 'Şörəyel', Goycha: 'Göyçə', Surmali: 'Sürməli', Darachichak: 'Dərəçiçək',
  Borchali: 'Borçalı', Qazakh: 'Qazax', Shamshadil: 'Şəmşəddil', Pambak: 'Pəmbək', Tabriz: 'Təbriz', Shabestar: 'Şəbüstər', Marand: 'Mərənd', Dehkharqan: 'Dehxarqan', Ahar: 'Əhər', Kaleybar: 'Kəleybər', Varzaqan: 'Vərziqan', Horand: 'Hurand',
  Ardabil: 'Ərdəbil', Namin: 'Nəmin', Khalkhal: 'Xalxal', Meshkin: 'Meşkin', Sarab: 'Sərab', Mianeh: 'Miyanə', Hashtrud: 'Həştrud', Maragha: 'Marağa', Ajabshir: 'Əcəbşir', Miandoab: 'Miyandoab', 'Qara Aghaj': 'Qaraağac', 'Sain Qaleh': 'Sayınqala',
  Urmia: 'Urmiya', Anzal: 'Ənzəl', Ushnu: 'Uşnu', 'Sauj Bulaq': 'Soyuqbulaq', Khoy: 'Xoy', Evoghli: 'Eyvoğlu', Chors: 'Çors', Arablar: 'Ərəblər', Chaldiran: 'Çaldıran', Avajiq: 'Avacıq', Zanjan: 'Zəncan', Soltaniyeh: 'Sultaniyyə', Abhar: 'Əbhər', Tarom: 'Tarım', Mahneshan: 'Mahnişan',
  Hamadan: 'Həmədan', Qazvin: 'Qəzvin', Rasht: 'Rəşt', Anzali: 'Ənzəli', Lahijan: 'Lahican', Astarabad: 'Astrabad', Kermanshah: 'Kirmanşah', Sanandaj: 'Sənəndəc', Qom: 'Qum', Kashan: 'Kaşan', Saveh: 'Savə',
  Astrakhan: 'Həştərxan', Kizlyar: 'Qızlar', Erzurum: 'Ərzurum', Kars: 'Qars', Akhaltsikhe: 'Axısqa', Akhalkalaki: 'Axalkələk', Batumi: 'Batum', Diyarbakir: 'Diyarbəkir', Bayazit: 'Bəyazid', Tarki: 'Tarku', Khunzakh: 'Xunzax', Kumukh: 'Qazıqumuq', Akhty: 'Axtı', Kurakh: 'Kürə', Endirey: 'Əndirey', Kutaisi: 'Kutais', Gori: 'Qori', Signagi: 'Sığnaq', Sukhumi: 'Suxum',
};
// words that occur in prose (events, chronicle, campaign texts)
const AZW = Object.assign({
  'Panah Ali Khan': 'Pənahəli xan', 'Panah Ali': 'Pənahəli', 'Ibrahim Khalil Khan': 'İbrahimxəlil xan', 'Ibrahim Khalil': 'İbrahimxəlil', 'Fatali Khan': 'Fətəli xan', 'Fatali': 'Fətəli', 'Javad Khan': 'Cavad xan', 'Haji Chalabi': 'Hacı Çələbi', 'Vagif': 'Vaqif', 'Mustafa Khan': 'Mustafa xan', 'Huseyn Qoli Khan': 'Hüseynqulu xan', 'Fath-Ali Khan Afshar': 'Fətəli xan Əfşar', 'Mehdi Qoli': 'Mehdiqulu', 'Huseyn Khan': 'Hüseyn xan', 'Khadija Bike': 'Xədicə Bikə',
  Javanshir: 'Cavanşir', Ziyadoghlu: 'Ziyadoğlu', Karabakh: 'Qarabağ', Sheki: 'Şəki', Shirvan: 'Şirvan', Talysh: 'Talış', Karadagh: 'Qaradağ', Azerbaijan: 'Azərbaycan', Absheron: 'Abşeron', Shahsevan: 'Şahsevən', Qajar: 'Qacar', Qajars: 'Qacars', Afshar: 'Əfşar', Caravanserai: 'Karvansara', Madrasa: 'Mədrəsə', Kahriz: 'Kəhriz', Bazaar: 'Bazar', Panahabad: 'Pənahabad', Panahabadi: 'Pənahabadi', Khamsa: 'Xəmsə', Aras: 'Araz', Kura: 'Kür', Zangezur: 'Zəngəzur', Gavdushan: 'Gavduşan', Jazayerchi: 'Cəzairçi', Jazayerchis: 'Cəzairçis', Tufangchi: 'Tüfəngçi', Tufangchis: 'Tüfəngçis', Zamburak: 'Zənburək', Zamburaks: 'Zənburəks', Sarbaz: 'Sərbaz', Nokers: 'Nökərs', Noker: 'Nökər', Topchu: 'Topçu', Lezgi: 'Ləzgi', Lezgis: 'Ləzgis', Maktab: 'Məktəb', Divankhana: 'Divanxana', Karvansaray: 'Karvansara', Kurekchay: 'Kürəkçay', Turkmenchay: 'Türkmənçay', Aslanduz: 'Aslandüz',
}, AZP);
const AZ_RX = new RegExp('(^|[^A-Za-zƏəİıÖöÜüĞğÇçŞş])(' + Object.keys(AZW).sort((a, b) => b.length - a.length).map(k => k.replace(/[-.]/g, '\\$&')).join('|') + ')(?![A-Za-zƏəİıÖöÜüĞğÇçŞş])', 'g');
const AZ_OLD = {}; // the English spelling behind a local name: painted portraits are filed under it
const azText = s => typeof s === 'string' ? s.replace(AZ_RX, (m, a, b) => a + AZW[b]) : s;
(() => {
  const FN = { sha: 'Shamkhalate of Tarku', kar: 'Qarabağ Khanate', gan: 'Gəncə Khanate', shk: 'Şəki Khanate', shr: 'Şirvan Khanate', bak: 'Bakı Khanate', der: 'Dərbənd Khanate', jav: 'Cavad Khanate', tal: 'Talış Khanate', nax: 'Naxçıvan Khanate', eri: 'İrəvan Khanate', ili: 'İlisu Sultanate', jar: 'Car-Balakən Communities', tab: 'Təbriz Khanate', urm: 'Urmiya Khanate', khy: 'Xoy Khanate', qdg: 'Qaradağ Khanate', ard: 'Ərdəbil Khanate', sar: 'Sərab Khanate', mar: 'Marağa Khanate', zan: 'Zəncan Khanate', qaj: 'Qacar Realm', znd: 'Zənd Realm', afs: 'Əfşar Remnant' };
  for (const f in FN) FACTIONS[f][0] = FN[f];
  for (const f in FACTIONS) if (FACTIONS[f][3] === 'az' && FACTIONS[f][5] === 'Khan') FACTIONS[f][5] = 'Xan';
  const RN = { kar: 'Pənahəli xan Cavanşir', gan: 'Şahverdi xan Ziyadoğlu', shk: 'Hacı Çələbi xan', shr: 'Hacı Məhəmmədəli xan', qub: 'Hüseynəli xan', bak: 'Mirzə Məhəmməd xan', der: 'Məhəmmədhüseyn xan', jav: 'Tala Həsən xan', tal: 'Cəmaləddin "Qara" xan', nax: 'Heydərqulu xan Kəngərli', eri: 'Mir Mehdi xan Qasımlı', ili: 'Əli Sultan', jar: 'Car ağsaqqalı Əli', tab: 'Əmiraslan xan Əfşar', urm: 'Fətəli xan Əfşar', khy: 'Şahbaz xan Dünbüli', mak: 'Əhməd Sultan Bayat', qdg: 'Kazım xan Qaradağlı', ard: 'Nəzərəli xan Şahsevən', sar: 'Əli xan Şəqaqi', mar: 'Əliqulu xan Müqəddəm', zan: 'Zülfüqar xan Əfşar' };
  const RULERS0 = {}; for (const f in RN) RULERS0[f] = RULERS[f][0];
  for (const f in RN) RULERS[f][0] = RN[f];
  const CN = { 'Ibrahim Khalil Javanshir': 'İbrahimxəlil xan Cavanşir', 'Mehrali Bey Javanshir': 'Mehrəli bəy Cavanşir', 'Molla Panah Vagif': 'Molla Pənah Vaqif', 'Mehdi Qoli Javanshir': 'Mehdiqulu xan Cavanşir', 'Fatali Khan of Quba': 'Fətəli xan Qubalı', 'Ahmad Khan of Quba': 'Əhməd xan Qubalı', 'Sheikh Ali Khan': 'Şeyxəli xan', 'Aghakishi Bey': 'Ağakişi bəy', 'Muhammad Huseyn Khan Mushtaq': 'Məhəmmədhüseyn xan Müştaq', 'Selim Khan': 'Səlim xan', 'Aghasi Khan Sarkar': 'Ağası xan Sərkar', 'Mustafa Khan of Shirvan': 'Mustafa xan Şirvanlı', 'Javad Khan Ziyadoghlu': 'Cavad xan Ziyadoğlu', 'Malik Muhammad Khan': 'Məlik Məhəmməd xan', 'Huseyn Qoli Khan of Baku': 'Hüseynqulu xan Bakılı', 'Mir Mustafa Khan': 'Mir Mustafa xan', 'Kalb Ali Khan Kangarli': 'Kəlbəli xan Kəngərli', 'Ehsan Khan Kangarli': 'Ehsan xan Kəngərli', 'Huseyn Ali Khan Qajar': 'Hüseynəli xan Qacar', 'Muhammad Khan Qajar of Erivan': 'Məhəmməd xan Qacar', 'Huseyn Qoli Khan Sardar': 'Hüseynqulu xan Sərdar', 'Najaf Qoli Khan Dunbuli': 'Nəcəfqulu xan Dünbüli', 'Imam Qoli Khan Afshar': 'İmamqulu xan Əfşar', 'Ahmad Khan Dunbuli': 'Əhməd xan Dünbüli', 'Jafar Qoli Khan Dunbuli': 'Cəfərqulu xan Dünbüli' };
  for (const k in CN) AZ_OLD[CN[k]] = k; for (const f in RN) AZ_OLD[RN[f]] = RULERS0[f];
  for (const c of CHAR_SCRIPT) if (CN[c[2]]) c[2] = CN[c[2]];
  NAMES.az = [['Əli', 'Hüseyn', 'Həsən', 'Məmməd', 'İbrahim', 'Mustafa', 'Əhməd', 'Cəfər', 'Rəhim', 'Abbas', 'Səlim', 'Kazım', 'Uğurlu', 'Əsəd', 'Fərəculla', 'Mehdi', 'Nəcəf', 'Səfər', 'Allahverdi', 'Hacı'], ['bəy', 'xan', 'ağa', 'Sultan', 'qulu bəy', 'bəy Cavanşir', 'bəy Şahsevən', 'ağa Kəngərli', 'bəy Əfşar', 'bəy Dünbüli']];
  NAMES.ir[1] = NAMES.ir[1].map(azText); AZ_OLD[azText(RULERS.qaj[0])] = RULERS.qaj[0]; RULERS.qaj[0] = azText(RULERS.qaj[0]); // one house, one spelling
  Object.assign(UNITS.levy, { n: 'Rəiyyət Levy' }); UNITS.tuf.n = 'Tüfəngçi Musketeers'; UNITS.jaz.n = 'Cəzairçi Marksmen'; UNITS.sarbaz.n = 'Sərbaz New Order Infantry'; UNITS.noker.n = "Khan's Nökərs"; UNITS.zam.n = 'Zənburək Camel Guns'; UNITS.top.n = 'Topçu Cannon'; UNITS.lezgi.n = 'Ləzgi Mercenaries';
  TECH.zamb.n = 'Zənburək Corps'; TECH.kahriz.n = 'Kəhriz Irrigation';
  BUILD.farm.n = ['Irrigation Ditches', 'Kəhriz Network', 'Great Canal']; BUILD.market.n = ['Bazar', 'Karvansara', 'Great Bazar']; BUILD.court.n = ['Divanxana', "Khan's Palace", 'Grand Court']; BUILD.school.n = ['Məktəb', 'Mədrəsə', 'Great Mədrəsə'];
  SCHOOL_NAMES.sh = SCHOOL_NAMES.su = ['Məktəb', 'Mədrəsə', 'Great Mədrəsə'];
  for (const k of ['d']) { for (const t in TECH) TECH[t][k] = azText(TECH[t][k]); for (const u in BUILD) BUILD[u][k] = azText(BUILD[u][k]); }
  for (const e of EVENTS) { for (const k of ['t', 'x']) { const v = e[k]; if (typeof v === 'function') e[k] = b => azText(v(b)); else if (v) e[k] = azText(v); } if (e.ch) for (const o of e.ch.opts) { const v = o[1]; o[0] = azText(o[0]); if (typeof v === 'function') Object.defineProperty(o, 1, { get: () => azText(v()), enumerable: true }); else o[1] = azText(v); } }
  for (const q of QUESTS_ALL) { q[1] = azText(q[1]); q[2] = azText(q[2]); } for (const f in QUESTS) for (const q of QUESTS[f]) { q[1] = azText(q[1]); q[2] = azText(q[2]); }
  for (const f in NATION) for (const x of NATION[f]) { x[0] = azText(x[0]); x[1] = azText(x[1]); }
  for (const c of CAMPAIGNS) { c.title = azText(c.title); c.txt = azText(c.txt); }
  for (const e of FLAVOR) { inOurWords(e, 't'); inOurWords(e, 'x'); for (const o of e.o) { inOurWords(o, 0); inOurWords(o, 1); } }
  for (const e of CEV) { inOurWords(e, 2); inOurWords(e, 3); for (const o of e[4]) { inOurWords(o, 0); inOurWords(o, 1); } }
  for (const k in MAJ_OCC) inOurWords(MAJ_OCC[k], 1);
  inOurWords(TRAITS.lion, 'd');
  { const q = QUESTS_ALL.find(x => x[0] === 'g_coin'), v = q[2]; Object.defineProperty(q, 2, { get: () => G && G.player && !['sh', 'su'].includes(FACTIONS[G.player][2]) ? v.replace('the khutba and the coin', 'the seal and the coin') : v, enumerable: true }); } // no khutba is read for a Christian king
  const ownNames = (k, by) => { let n = BUILD[k].n; Object.defineProperty(BUILD[k], 'n', { get: () => G && G.player && by[FACTIONS[G.player][3]] || n, set: x => { n = x; }, enumerable: true, configurable: true }); }; // what a king, a governor and a pasha call their own houses
  ownNames('court', { ge: ['Royal Court', "King's Palace", 'Grand Court'], ru: ['Chancery', "Governor's Palace", 'Grand Court'], ot: ['Divan', "Pasha's Palace", 'Grand Court'] });
  ownNames('farm', { ge: ['Irrigation Ditches', 'Irrigation Canals', 'Great Canal'], ru: ['Irrigation Ditches', 'Irrigation Canals', 'Great Canal'] });
})();
if (typeof module !== 'undefined') module.exports = {};
