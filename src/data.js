'use strict';
// ===================== MAP & STATIC DATA =====================
const MAP = { lon0: 39.3, lon1: 54.8, lat0: 33.6, lat1: 47.4, S: 130, KX: 0.77 };
MAP.W = Math.round((MAP.lon1 - MAP.lon0) * MAP.KX * MAP.S);
MAP.H = Math.round((MAP.lat1 - MAP.lat0) * MAP.S);
const LX = lon => (lon - MAP.lon0) * MAP.KX * MAP.S;
const LY = lat => (MAP.lat1 - lat) * MAP.S;

// id: [name, color, religion, culture, capital, ruler title, aggression]
const FACTIONS = {
  kar: ['Karabakh Khanate', '#d1495b', 'sh', 'az', 'Shusha', 'Khan', .55],
  gan: ['Ganja Khanate', '#e08a2b', 'sh', 'az', 'Ganja', 'Khan', .4],
  shk: ['Sheki Khanate', '#5fa84e', 'su', 'az', 'Nukha', 'Khan', .5],
  shr: ['Shirvan Khanate', '#3f7fbf', 'su', 'az', 'Shamakhi', 'Khan', .45],
  qub: ['Quba Khanate', '#9461c2', 'su', 'az', 'Quba', 'Khan', .65],
  bak: ['Baku Khanate', '#d9b93f', 'sh', 'az', 'Baku', 'Khan', .25],
  der: ['Derbent Khanate', '#4aa8a8', 'sh', 'az', 'Derbent', 'Khan', .3],
  jav: ['Javad Khanate', '#a5855a', 'sh', 'az', 'Javad', 'Khan', .25],
  tal: ['Talysh Khanate', '#2f9470', 'sh', 'az', 'Lankaran', 'Khan', .3],
  nax: ['Nakhchivan Khanate', '#c9709f', 'sh', 'az', 'Nakhchivan', 'Khan', .35],
  eri: ['Erivan Khanate', '#7c72d6', 'sh', 'az', 'Erivan', 'Khan', .35],
  ili: ['Ilisu Sultanate', '#a9b74e', 'su', 'dg', 'Ilisu', 'Sultan', .35],
  jar: ['Jar-Balakan Communities', '#6f953c', 'su', 'dg', 'Jar', 'Elder', .5],
  tab: ['Tabriz Khanate', '#d4643f', 'sh', 'az', 'Tabriz', 'Khan', .4],
  urm: ['Urmia Khanate', '#b83d72', 'sh', 'az', 'Urmia', 'Khan', .75],
  khy: ['Khoy Khanate', '#6494dc', 'sh', 'az', 'Khoy', 'Khan', .45],
  mak: ['Maku Khanate', '#93b8dd', 'sh', 'az', 'Maku', 'Khan', .25],
  qdg: ['Karadagh Khanate', '#9b653d', 'sh', 'az', 'Ahar', 'Khan', .35],
  ard: ['Ardabil Khanate', '#40b594', 'sh', 'az', 'Ardabil', 'Khan', .35],
  sar: ['Sarab Khanate', '#cfa660', 'sh', 'az', 'Sarab', 'Khan', .35],
  mar: ['Maragha Khanate', '#82a563', 'sh', 'az', 'Maragha', 'Khan', .3],
  zan: ['Zanjan Khanate', '#ad63a5', 'sh', 'ir', 'Zanjan', 'Khan', .4],
  gil: ['Gilan Khanate', '#3fa353', 'sh', 'ir', 'Rasht', 'Khan', .35],
  geo: ['Kingdom of Kartli-Kakheti', '#e6d3a3', 'ch', 'ge', 'Tiflis', 'King', .5],
  ime: ['Kingdom of Imereti', '#cfa9dc', 'ch', 'ge', 'Kutaisi', 'King', .35],
  min: ['Principality of Mingrelia', '#a3cfb5', 'ch', 'ge', 'Zugdidi', 'Prince', .3],
  abk: ['Principality of Abkhazia', '#82b88e', 'su', 'ge', 'Sukhumi', 'Prince', .3],
  sha: ['Shamkhalate of Tarki', '#5f74b8', 'su', 'dg', 'Tarki', 'Shamkhal', .35],
  ava: ['Avar Khanate', '#8f5353', 'su', 'dg', 'Khunzakh', 'Nutsal', .65],
  gaz: ['Gazikumukh Khanate', '#b58f3d', 'su', 'dg', 'Kumukh', 'Khan', .55],
  kai: ['Kaitag Utsmiate', '#528f8f', 'su', 'dg', 'Majalis', 'Utsmi', .45],
  kab: ['Kabarda', '#b8a870', 'su', 'nc', 'Baksan', 'Grand Prince', .35],
  che: ['Chechen Lands', '#70945f', 'su', 'nc', 'Aldy', 'Elder', .4],
  cir: ['Circassia', '#94a87f', 'su', 'nc', 'Temirgoy', 'Prince', .35],
  nog: ['Nogai Horde', '#c7b785', 'su', 'st', 'Kuma Steppe', 'Murza', .4],
  kal: ['Kalmyk Khanate', '#e5bd4e', 'bu', 'st', 'Torghut Ulus', 'Khan', .45],
  adl: ['Ardalan', '#a85333', 'su', 'ku', 'Sanandaj', 'Vali', .4],
  znd: ['Zand Realm', '#52a3c4', 'sh', 'ir', 'Hamadan', 'Vakil', .7],
  qaj: ['Qajar Realm', '#7a3fa6', 'sh', 'ir', 'Astarabad', 'Khan', .75],
  afs: ['Afsharid Remnant', '#84849f', 'sh', 'ir', 'Qazvin', 'Shah', .3],
  rus: ['Russian Empire', '#3d6e49', 'ch', 'ru', 'Astrakhan', 'Governor', 0],
  ott: ['Ottoman Empire', '#a53f3f', 'su', 'ot', 'Erzurum', 'Serasker', 0],
  azd: ["Azad Khan's Afghans", '#5c5c5c', 'su', 'ir', '', 'Khan', 1],
  ind: ['Independent', '#8c8474', 'su', 'dg', '', '', 0],
};
const NONPLAY = { rus: 1, ott: 1, azd: 1, ind: 1 };
const GREAT = { rus: 1, ott: 1 };
// Two habits of the AI, to be undone here. RICH: gold above `keep` is not hoarded: the dear third level is built, and each season `share` of the rest goes on the court and on gifts (a neighbour thinks better of us by `rel`).
const RICH = { keep: 2000, share: .5, rel: 4 };
// EARLY: until the year `until` a realm of `provs` provinces or fewer is a less tempting prey (`less` off the score of a war), and with `kneel` an AI that takes the last town of an AI realm gets a vassal, not the town.
// share: 0 turns RICH off; less: 0 and kneel: 0 turn EARLY off
const EARLY = { until: 1758, provs: 2, less: .5, kneel: 1 };
const REL_NAME = { sh: 'Shia', su: 'Sunni', ch: 'Orthodox', ar: 'Armenian', bu: 'Buddhist' };
const TER_NAME = { p: 'Plains', h: 'Hills', m: 'Mountains', s: 'Steppe', f: 'Forest', d: 'Arid' };
const SEASONS = ['Spring', 'Summer', 'Autumn', 'Winter'];

// name|lon|lat|owner|terrain|pop(k)|resource|religion(optional)
const PROV_TXT = `
Shusha|46.75|39.76|kar|m|10|carpets
Shahbulag|46.95|40.0|kar|p|8|horses
Barda|47.13|40.37|kar|p|9|silk
Khachen|46.53|40.03|kar|m|6|copper|ar
Dizak|47.03|39.55|kar|h|6|wine|ar
Jabrayil|47.05|39.32|kar|h|5|wool
Gorus|46.34|39.51|kar|m|5|iron|ar
Kapan|46.4|39.2|kar|m|4|copper|ar
Bayat|47.45|40.1|kar|p|6|grain
Zangilan|46.68|39.08|kar|h|4|silk
Ganja|46.36|40.68|gan|p|14|silk
Shamkir|46.02|40.83|gan|p|7|wine
Samukh|46.45|40.95|gan|s|4|horses
Goranboy|46.79|40.61|gan|p|6|cotton
Dashkasan|46.08|40.5|gan|m|4|iron
Gulistan|46.6|40.38|gan|m|4|timber|ar
Nukha|47.17|41.2|shk|h|12|silk
Vartashen|47.46|41.07|shk|h|5|fruit
Qutqashen|47.85|40.98|shk|h|6|fruit
Arash|47.47|40.65|shk|p|7|silk
Mingachevir|47.05|40.78|shk|p|4|fish
Ilisu|47.1|41.5|ili|m|4|wool
Qakh|46.9|41.38|ili|h|5|fruit
Tsakhur|47.0|41.7|ili|m|3|wool
Almalo|46.78|41.24|ili|p|3|grain
Jar|46.62|41.66|jar|m|6|silk
Balakan|46.4|41.72|jar|h|5|fruit
Tala|46.58|41.48|jar|p|5|grain
Mukhakh|46.8|41.56|jar|h|4|wool
Shamakhi|48.64|40.63|shr|h|14|silk
Aghsu|48.4|40.55|shr|p|9|cotton
Lahij|48.38|40.85|shr|m|5|copper
Basqal|48.1|40.8|shr|h|5|wine
Goychay|47.75|40.65|shr|p|7|fruit
Kurdamir|48.16|40.34|shr|s|6|grain
Maraza|48.93|40.53|shr|h|4|wool
Navahi|48.93|40.05|shr|s|4|salt
Zardab|47.71|40.22|shr|p|5|fish
Quba|48.51|41.36|qub|h|10|carpets
Khudat|48.68|41.63|qub|p|6|grain
Mushkur|48.85|41.42|qub|p|5|madder
Shabran|48.99|41.21|qub|p|5|madder
Khinalug|48.13|41.18|qub|m|3|wool
Gilgilchay|49.12|41.03|qub|p|4|fish
Derbent|48.29|42.06|der|h|10|madder
Ulus|48.42|41.9|der|p|4|grain
Tabasaran|47.97|41.95|der|m|5|carpets|su
Samur|48.5|41.76|der|f|3|timber|su
Baku|49.85|40.4|bak|d|10|oil
Mashtaga|50.2|40.53|bak|d|4|saffron
Zira|50.3|40.39|bak|d|2|fish
Saray|49.6|40.56|bak|d|3|wool
Sangachal|49.38|40.18|bak|d|2|salt
Javad|48.45|40.0|jav|s|5|fish
Salyan|48.98|39.6|jav|p|7|fish
Kura Mouth|49.22|39.4|jav|s|2|oil
Mughan|48.0|39.65|jav|s|4|horses
Bilasuvar|48.55|39.46|jav|s|4|grain
Lankaran|48.85|38.75|tal|f|8|rice
Astara|48.85|38.45|tal|f|5|timber
Zuvand|48.41|38.77|tal|m|4|wool
Arkivan|48.67|39.03|tal|f|5|fish
Vargaduz|48.24|38.9|tal|m|3|wool
Nakhchivan|45.41|39.21|nax|h|9|salt
Ordubad|46.03|38.9|nax|m|6|silk
Sharur|44.98|39.55|nax|p|6|cotton
Julfa|45.63|38.95|nax|h|4|wine|ar
Alinja|45.65|39.4|nax|m|3|copper
Daralayaz|45.33|39.76|nax|m|4|wool|ar
Sisian|46.0|39.52|nax|m|4|iron|ar
Erivan|44.51|40.18|eri|p|14|cotton
Uchkilsa|44.27|40.17|eri|p|8|wine|ar
Karbi|44.0|40.1|eri|p|6|grain
Shuragel|43.85|40.79|eri|h|5|grain|ar
Abaran|44.36|40.6|eri|m|4|wool|ar
Goycha|45.02|40.42|eri|m|5|fish
Vedibasar|44.75|39.93|eri|p|5|fruit
Surmali|44.05|39.88|eri|p|5|salt
Darachichak|44.75|40.55|eri|m|4|timber|ar
Tiflis|44.8|41.7|geo|h|20|crafts
Gori|44.11|41.98|geo|p|8|grain
Dusheti|44.7|42.08|geo|h|5|wool
Telavi|45.47|41.92|geo|h|10|wine
Signagi|45.92|41.62|geo|h|7|wine
Kvareli|45.82|41.95|geo|h|5|fruit
Tianeti|44.97|42.11|geo|m|3|timber
Khevi|44.64|42.66|geo|m|3|wool
Tskhinvali|43.97|42.23|geo|h|5|fruit
Surami|43.55|42.02|geo|h|4|timber
Borchali|44.55|41.42|geo|p|6|horses|su
Qazakh|45.37|41.09|geo|p|7|horses|su
Shamshadil|45.65|40.98|geo|h|5|wool|su
Lori|44.45|41.0|geo|m|5|copper|ar
Pambak|44.15|40.82|geo|m|4|wool|ar
Kutaisi|42.7|42.27|ime|h|10|wine
Oni|43.44|42.58|ime|m|4|iron
Shorapani|43.08|42.1|ime|h|5|timber
Tsageri|42.77|42.65|ime|m|3|wool
Khoni|42.45|42.18|ime|p|5|silk
Zugdidi|41.87|42.51|min|f|8|fruit
Senaki|42.07|42.27|min|f|5|grain
Martvili|42.33|42.5|min|h|4|wine
Anaklia|41.6|42.4|min|f|3|fish
Ozurgeti|42.0|41.93|ind|f|5|fruit|ch
Mestia|42.73|43.05|ind|m|3|wool|ch
Sukhumi|41.03|43.03|abk|f|6|timber
Lykhny|40.65|43.14|abk|f|4|fruit
Gagra|40.3|43.34|abk|f|3|timber
Ochamchire|41.5|42.74|abk|f|4|fish
Akhaltsikhe|43.0|41.64|ott|h|9|fruit
Akhalkalaki|43.48|41.4|ott|m|4|grain|ch
Ardahan|42.7|41.1|ott|m|5|wool
Kars|43.1|40.6|ott|m|9|grain
Batumi|41.72|41.62|ott|f|5|fish
Artvin|41.82|41.18|ott|m|4|copper
Poti|41.74|42.15|ott|f|3|fish
Rize|40.5|40.96|ott|f|5|timber
Trabzon|39.75|40.92|ott|f|12|crafts
Bayburt|40.23|40.26|ott|m|5|copper
Erzurum|41.27|39.9|ott|m|18|crafts
Ispir|41.0|40.48|ott|m|3|wool
Oltu|41.99|40.55|ott|m|4|salt
Kagizman|43.13|40.15|ott|m|4|fruit
Bayazit|44.08|39.55|ott|m|6|wool
Hinis|41.7|39.36|ott|m|3|wool
Erzincan|39.6|39.75|ott|p|8|cotton
Mush|41.5|38.75|ott|p|6|grain|ar
Bitlis|42.1|38.4|ott|m|7|wool
Van|43.42|38.5|ott|h|10|crafts|ar
Malazgirt|42.54|39.15|ott|h|4|grain
Ercis|43.36|39.05|ott|h|4|fish
Chapakchur|40.5|38.88|ott|m|3|wool
Diyarbakir|40.2|37.92|ott|p|14|copper
Mardin|40.73|37.31|ott|h|8|grain
Siirt|41.94|37.93|ott|m|5|fruit
Mosul|43.13|36.34|ott|p|14|grain
Erbil|44.0|36.19|ott|p|8|grain
Kirkuk|44.4|35.47|ott|p|9|oil
Sulaymaniyah|45.43|35.56|ott|m|6|wool
Zohab|45.85|34.47|ott|h|3|grain
Khanaqin|45.38|34.2|ott|p|4|grain
Sinjar|41.87|36.32|ott|d|3|wool
Tikrit|43.68|34.6|ott|d|4|grain
Nusaybin|41.22|37.07|ott|p|4|cotton
Hakkari|43.74|37.57|ind|m|5|wool
Cizre|42.19|37.33|ind|h|5|wool
Rawanduz|44.52|36.61|ind|m|4|wool
Amadiya|43.49|37.09|ind|m|4|fruit
Astrakhan|48.03|46.35|rus|s|16|fish
Krasny Yar|48.5|46.62|rus|s|3|salt
Yenotayevsk|47.25|47.03|rus|s|3|fish
Kizlyar|46.71|43.85|rus|s|6|wine
Chervlyonnaya|46.0|43.6|rus|s|3|grain
Cherkassk|40.1|47.2|rus|s|8|grain
Azov|39.5|47.0|rus|s|4|fish
Torghut Ulus|45.4|46.2|kal|s|5|horses
Derbet Ulus|43.9|46.5|kal|s|4|horses
Khoshut Ulus|46.5|46.9|kal|s|3|wool
Erketen Ulus|46.3|45.4|kal|s|3|salt
Yandyk Ulus|47.1|45.85|kal|s|3|fish
Manych|42.9|46.2|kal|s|3|salt
Sarpa|44.7|47.1|kal|s|3|wool
Kuma Steppe|44.7|44.8|nog|s|4|horses
Karanogay|45.9|44.4|nog|s|3|wool
Kalaus|43.3|45.3|nog|s|3|wool
Yedisan Horde|41.8|45.4|nog|s|4|horses
Kuban Steppe|40.4|45.7|nog|s|4|grain
Yedichkul Horde|41.2|46.6|nog|s|3|horses
Temirgoy|40.2|44.9|cir|h|5|horses
Abadzekh|40.15|44.3|cir|m|5|timber
Besleney|41.3|44.4|cir|h|4|horses
Shapsug|39.55|44.6|cir|m|5|timber
Ubykh|39.85|43.8|cir|f|3|fruit
Karachay|41.9|43.75|ind|m|3|wool
Abazinia|42.2|44.3|ind|h|3|horses
Baksan|43.53|43.68|kab|h|7|horses
Cherek|43.75|43.35|kab|m|4|wool
Lesser Kabarda|44.35|43.5|kab|p|5|grain
Pyatigorye|43.05|44.05|kab|h|4|horses
Mozdok|44.65|43.78|kab|s|3|grain
Malka|43.6|44.0|kab|h|4|horses
Alagir|44.2|43.02|ind|m|4|iron|ch
Dzaudzhikau|44.68|42.98|ind|m|3|wool|ch
Angusht|44.8|43.25|ind|h|3|grain
Aldy|45.65|43.3|che|p|6|grain
Shatoy|45.69|42.87|che|m|4|wool
Vedeno|46.1|42.97|che|m|4|timber
Braguny|46.1|43.38|che|p|4|oil
Aukh|46.42|43.12|che|h|4|horses
Achkhoy|45.25|43.18|che|h|3|fruit
Tarki|47.5|42.95|sha|h|8|salt
Shura|47.12|42.82|sha|h|5|grain
Karabudakhkent|47.56|42.71|sha|h|4|fruit
Kostek|46.85|43.36|sha|p|4|fish
Endirey|46.72|43.18|sha|p|6|horses
Khunzakh|46.71|42.54|ava|m|7|wool
Botlikh|46.22|42.67|ava|m|4|fruit
Tlyarata|46.35|42.1|ava|m|3|wool
Gunib|46.96|42.39|ava|m|4|iron
Koisubu|46.87|42.7|ava|m|4|fruit
Dido|45.85|42.28|ind|m|3|wool
Akusha|47.33|42.27|ind|m|6|wool
Kumukh|47.12|42.17|gaz|m|6|copper
Kuli|47.28|42.0|gaz|m|3|wool
Kurakh|47.78|41.58|gaz|m|4|wool
Agul|47.58|41.82|gaz|m|3|wool
Majalis|47.83|42.12|kai|h|5|grain
Bashly|47.87|42.28|kai|h|5|fruit
Kubachi|47.6|42.09|kai|m|4|iron
Utamysh|47.75|42.5|kai|h|3|grain
Akhty|47.74|41.46|ind|m|5|wool
Rutul|47.42|41.54|ind|m|3|wool
Tabriz|46.29|38.08|tab|p|25|crafts
Shabestar|45.72|38.27|tab|p|6|fruit
Marand|45.77|38.47|tab|h|6|grain
Dehkharqan|45.98|37.77|tab|p|5|fruit
Bostanabad|46.83|37.85|tab|h|4|wool
Ahar|47.07|38.48|qdg|m|7|copper
Kaleybar|47.04|38.87|qdg|m|4|timber
Varzaqan|46.65|38.51|qdg|m|4|iron
Horand|47.37|38.86|qdg|m|3|wool
Dizmar|46.4|38.8|qdg|m|3|silk
Ardabil|48.29|38.25|ard|h|12|carpets
Namin|48.5|38.42|ard|h|4|grain
Khalkhal|48.53|37.62|ard|m|5|wool
Germi|47.95|39.05|ard|h|4|grain
Meshkin|47.67|38.4|ard|h|5|horses
Sarab|47.54|37.94|sar|h|7|grain
Mianeh|47.72|37.42|sar|h|6|cotton
Hashtrud|47.05|37.48|sar|h|4|wool
Nir|48.0|38.03|sar|m|3|wool
Maragha|46.24|37.39|mar|h|10|fruit
Ajabshir|45.9|37.48|mar|p|4|salt
Miandoab|46.1|36.97|mar|p|5|grain
Qara Aghaj|47.0|37.13|mar|m|4|wool
Sain Qaleh|46.57|36.68|mar|h|4|horses
Urmia|45.07|37.55|urm|p|14|fruit
Anzal|44.95|37.9|urm|p|4|grain
Ushnu|45.1|37.04|urm|m|4|wool|su
Sulduz|45.4|36.93|urm|p|4|grain
Sauj Bulaq|45.72|36.76|urm|h|6|wool|su
Khoy|44.95|38.55|khy|p|11|cotton
Salmas|44.77|38.2|khy|p|6|fruit
Qotur|44.4|38.47|khy|m|3|wool|su
Evoghli|45.2|38.72|khy|p|4|grain
Chors|44.75|38.86|khy|h|3|horses
Maku|44.5|39.29|mak|m|6|wool
Arablar|45.07|39.33|mak|p|4|grain
Chaldiran|44.38|39.06|mak|m|3|horses
Avajiq|44.15|39.33|mak|m|3|wool
Zanjan|48.48|36.67|zan|h|10|copper
Soltaniyeh|48.8|36.43|zan|p|5|grain
Abhar|49.22|36.15|zan|p|5|fruit
Tarom|48.95|36.95|zan|m|4|fruit
Mahneshan|47.67|36.74|zan|m|3|iron
Qeydar|48.59|36.12|zan|h|4|wool
Rasht|49.59|37.28|gil|f|14|silk
Anzali|49.47|37.46|gil|f|5|fish
Fuman|49.31|37.22|gil|f|6|rice
Lahijan|50.0|37.2|gil|f|8|silk
Hashtpar|48.9|37.8|gil|f|4|timber
Rudbar|49.4|36.82|gil|m|4|fruit
Langarud|50.25|37.08|gil|f|4|rice
Sanandaj|47.0|35.31|adl|m|10|carpets
Saqqez|46.27|36.25|adl|m|5|wool
Baneh|45.88|36.0|adl|m|4|timber
Marivan|46.18|35.52|adl|m|4|wool
Divandarreh|47.03|35.91|adl|m|3|horses
Kamyaran|46.94|34.8|adl|m|3|grain
Qorveh|47.8|35.17|adl|h|4|grain
Bijar|47.6|35.87|adl|h|5|carpets
Kermanshah|47.07|34.31|ind|p|12|grain|sh
Sonqor|47.6|34.78|ind|h|4|wool|sh
Qasr-e Shirin|45.6|34.75|ind|h|3|grain
Hamadan|48.51|34.8|znd|h|14|crafts
Malayer|48.82|34.3|znd|h|7|fruit
Nahavand|48.37|34.19|znd|h|6|grain
Tuyserkan|48.2|34.5|znd|m|4|fruit
Kangavar|47.85|34.45|znd|h|4|grain
Borujerd|48.75|33.9|znd|p|8|horses
Asadabad|48.12|34.85|znd|h|3|grain
Qazvin|50.0|36.27|afs|p|14|grain
Tehran|51.39|35.69|afs|p|8|fruit
Karaj|50.97|35.85|afs|h|3|fruit
Varamin|51.65|35.32|afs|p|5|grain
Qom|50.88|34.64|afs|d|9|carpets
Saveh|50.36|35.02|afs|d|5|fruit
Siyadehan|49.7|36.05|afs|p|4|wine
Razan|49.03|35.39|afs|h|3|grain
Farahan|49.7|34.1|afs|p|5|carpets
Tafresh|50.0|34.7|afs|m|4|fruit
Alamut|50.58|36.44|afs|m|3|wool
Damavand|52.06|35.72|afs|m|4|fruit
Khar|52.34|35.22|afs|d|3|salt
Semnan|53.39|35.57|afs|d|6|cotton
Firuzkuh|52.77|35.76|afs|m|3|wool
Damghan|54.34|36.17|afs|d|5|fruit
Kashan|51.4|34.0|afs|d|10|carpets
Astarabad|54.43|36.84|qaj|p|10|horses
Ashraf|53.55|36.68|qaj|f|5|rice
Sari|53.06|36.57|qaj|f|9|rice
Barforush|52.68|36.54|qaj|f|10|silk
Amol|52.35|36.47|qaj|f|7|timber
Chalus|51.42|36.62|qaj|f|4|timber
Tonekabon|50.87|36.8|qaj|f|4|rice
Savadkuh|52.9|36.1|qaj|m|3|iron
Yomut Steppe|54.3|37.3|ind|s|3|horses
`;

// Seas & lakes (lon,lat polygons)
const SEA_CASPIAN = [[47.6,45.7],[48.2,45.75],[48.9,45.85],[49.3,46.15],[49.9,46.5],[50.8,46.85],[52.0,46.95],[53.0,46.85],[53.2,46.3],[53.0,45.4],[51.3,45.35],[50.9,45.1],[50.2,44.6],[50.3,44.2],[51.1,43.6],[51.3,43.2],[52.0,42.8],[52.5,41.7],[52.9,41.1],[52.8,40.6],[53.0,40.0],[52.9,39.5],[53.6,39.2],[53.9,38.5],[53.8,37.6],[54.0,37.3],[54.02,36.95],[53.5,36.86],[53.0,36.78],[52.65,36.73],[52.0,36.66],[51.4,36.75],[50.9,36.93],[50.5,37.03],[50.3,37.27],[50.0,37.43],[49.5,37.53],[49.1,37.65],[49.0,37.9],[48.96,38.4],[48.96,38.8],[49.05,39.02],[49.12,39.15],[49.48,39.28],[49.42,39.6],[49.5,39.95],[49.52,40.2],[49.75,40.32],[49.95,40.33],[50.15,40.3],[50.47,40.3],[50.48,40.43],[50.3,40.62],[50.0,40.65],[49.72,40.64],[49.5,40.85],[49.3,41.1],[49.1,41.4],[48.95,41.6],[48.7,41.85],[48.55,41.95],[48.39,42.08],[48.1,42.4],[47.9,42.6],[47.72,42.85],[47.6,43.0],[47.52,43.3],[47.47,43.6],[47.7,43.9],[47.5,44.0],[47.2,44.2],[46.95,44.5],[46.8,44.9],[47.1,45.2],[47.4,45.5]];
const SEA_BLACK = [[38.5,41.02],[39.75,41.0],[40.5,41.05],[41.2,41.35],[41.6,41.6],[41.63,41.9],[41.62,42.15],[41.5,42.4],[41.4,42.7],[41.0,42.95],[40.6,43.06],[40.25,43.26],[39.9,43.42],[39.6,43.65],[39.1,44.1],[38.5,44.4]];
const LAKES = [[45.35, 40.36, .22, .16, 'Sevan'], [42.9, 38.65, .45, .27, 'Van'], [45.5, 37.7, .3, .58, 'Urmia']]; // lon,lat,rx,ry
const RIVERS = [
  [[42.7,41.1],[43.0,41.6],[43.4,41.84],[44.1,41.95],[44.8,41.68],[45.1,41.45],[46.2,41.1],[47.05,40.77],[47.3,40.5],[47.7,40.25],[48.45,40.0],[48.98,39.6],[49.4,39.33]],
  [[41.8,39.95],[43.1,40.12],[44.0,40.0],[44.6,39.8],[45.2,39.3],[45.63,38.93],[46.05,38.86],[46.9,39.15],[47.5,39.5],[48.45,40.0]],
  [[44.6,42.7],[44.67,43.05],[44.65,43.74],[45.7,43.6],[46.7,43.87],[47.45,43.85]],
  [[46.4,47.4],[47.0,47.1],[47.6,46.8],[48.03,46.35],[48.3,45.85]],
  [[43.3,44.75],[44.5,44.9],[45.8,44.75],[46.9,44.75]],
  [[47.2,36.3],[47.72,37.4],[48.6,37.1],[49.4,36.78],[49.95,37.44]],
  [[47.0,41.65],[47.7,41.5],[48.3,41.7],[48.6,41.9]],
  [[41.5,45.0],[40.5,45.05],[39.8,45.2],[39.3,45.25]],
  [[45.1,42.1],[45.6,41.75],[46.3,41.45],[46.9,41.05],[47.05,40.8]],
  [[39.6,39.72],[40.5,39.8],[41.2,39.85]],
];

// resources: name, base value
const RES = {
  silk: ['Silk', 9], oil: ['Naphtha', 6], salt: ['Salt', 5], saffron: ['Saffron', 8], grain: ['Grain', 3], cotton: ['Cotton', 5],
  horses: ['Horses', 5], copper: ['Copper', 6], iron: ['Iron', 6], wine: ['Wine', 5], fish: ['Fish & Caviar', 5], carpets: ['Carpets', 8],
  madder: ['Madder Dye', 7], rice: ['Rice', 4], timber: ['Timber', 3], wool: ['Wool', 3], fruit: ['Fruit & Nuts', 4], crafts: ['Crafts', 8],
};

// ===================== UNITS =====================
// id: {n, c:class inf/cav/art, m:melee, f:fire, ch:charge, d:def, mo:morale, sg:siege, cost, up, b:[building,lvl], t:tech}
const UNITS = {
  levy: { n: 'Rayat Levy', c: 'inf', m: 3, f: 1, ch: 0, d: 2, mo: 3, cost: 45, up: 3 },
  tuf: { n: 'Tufangchi Musketeers', c: 'inf', m: 3, f: 5, ch: 0, d: 3, mo: 5, cost: 90, up: 6, b: ['barracks', 1] },
  jaz: { n: 'Jazayerchi Marksmen', c: 'inf', m: 3, f: 7, ch: 0, d: 4, mo: 6, cost: 150, up: 10, b: ['barracks', 2], t: 'flint' },
  sarbaz: { n: 'Sarbaz New Order Infantry', c: 'inf', m: 6, f: 8, ch: 0, d: 6, mo: 8, cost: 220, up: 14, b: ['barracks', 2], t: 'nizam' },
  elat: { n: 'Elat Tribal Horse', c: 'cav', m: 5, f: 1, ch: 5, d: 3, mo: 5, cost: 100, up: 7 },
  noker: { n: "Khan's Nokers", c: 'cav', m: 7, f: 2, ch: 7, d: 5, mo: 8, cost: 180, up: 13, b: ['stable', 1], t: 'guard' },
  kurd: { n: 'Kurdish Horse', c: 'cav', m: 6, f: 1, ch: 7, d: 3, mo: 6, cost: 110, up: 8 },
  zam: { n: 'Zamburak Camel Guns', c: 'art', m: 1, f: 7, ch: 0, d: 2, mo: 5, sg: 1, cost: 170, up: 11, b: ['barracks', 2], t: 'zamb' },
  top: { n: 'Topchi Cannon', c: 'art', m: 1, f: 10, ch: 0, d: 2, mo: 5, sg: 6, cost: 260, up: 17, b: ['barracks', 3], t: 'foundry' },
  hart: { n: 'Horse Artillery', c: 'art', m: 1, f: 11, ch: 0, d: 3, mo: 6, sg: 4, cost: 300, up: 19, b: ['barracks', 3], t: 'hartil' },
  lezgi: { n: 'Lezgin Mercenaries', c: 'inf', m: 7, f: 4, ch: 2, d: 4, mo: 7, cost: 150, up: 14, merc: 1 },
  high: { n: 'Highland Warriors', c: 'inf', m: 7, f: 3, ch: 2, d: 4, mo: 8, cost: 80, up: 5 },
  uzden: { n: 'Uzden Noble Cavalry', c: 'cav', m: 8, f: 2, ch: 8, d: 5, mo: 8, cost: 170, up: 12, b: ['stable', 1] },
  mount: { n: 'Georgian Mountaineers', c: 'inf', m: 7, f: 3, ch: 1, d: 5, mo: 8, cost: 95, up: 6 },
  tavadi: { n: 'Tavadi Noble Cavalry', c: 'cav', m: 7, f: 2, ch: 7, d: 5, mo: 7, cost: 170, up: 12, b: ['stable', 1] },
  kalm: { n: 'Steppe Horse Archers', c: 'cav', m: 4, f: 5, ch: 3, d: 3, mo: 6, cost: 105, up: 7 },
  lancer: { n: 'Steppe Lancers', c: 'cav', m: 6, f: 1, ch: 7, d: 3, mo: 6, cost: 120, up: 8, b: ['stable', 1] },
  line: { n: 'Line Musketeers', c: 'inf', m: 6, f: 8, ch: 0, d: 6, mo: 8, cost: 200, up: 12, b: ['barracks', 1] },
  gren: { n: 'Grenadiers', c: 'inf', m: 8, f: 8, ch: 1, d: 7, mo: 9, cost: 260, up: 15, b: ['barracks', 2] },
  jager: { n: 'Jägers', c: 'inf', m: 5, f: 10, ch: 0, d: 5, mo: 8, cost: 240, up: 14, b: ['barracks', 2] },
  cossack: { n: 'Cossacks', c: 'cav', m: 6, f: 3, ch: 6, d: 4, mo: 6, cost: 130, up: 8 },
  dragoon: { n: 'Dragoons', c: 'cav', m: 7, f: 4, ch: 7, d: 5, mo: 7, cost: 210, up: 13, b: ['stable', 1] },
  fart: { n: 'Field Artillery', c: 'art', m: 1, f: 12, ch: 0, d: 3, mo: 7, sg: 8, cost: 320, up: 20, b: ['barracks', 2] },
  levend: { n: 'Levend Irregulars', c: 'inf', m: 4, f: 4, ch: 0, d: 3, mo: 4, cost: 70, up: 5 },
  jan: { n: 'Janissaries', c: 'inf', m: 7, f: 6, ch: 1, d: 5, mo: 7, cost: 170, up: 11, b: ['barracks', 1] },
  sipahi: { n: 'Sipahi Cavalry', c: 'cav', m: 7, f: 1, ch: 7, d: 5, mo: 7, cost: 170, up: 12 },
  ocan: { n: 'Ottoman Cannon', c: 'art', m: 1, f: 10, ch: 0, d: 2, mo: 5, sg: 7, cost: 270, up: 17, b: ['barracks', 2] },
  nizam: { n: 'Nizam-ı Cedid Infantry', c: 'inf', m: 6, f: 8, ch: 0, d: 6, mo: 7, cost: 220, up: 14, b: ['barracks', 2], t: 'nizam' },
  afghan: { n: 'Afghan Veterans', c: 'cav', m: 8, f: 3, ch: 8, d: 5, mo: 9, cost: 999, up: 0, special: 1 },
};
const ROSTER = {
  az: ['levy', 'tuf', 'jaz', 'sarbaz', 'elat', 'noker', 'zam', 'top', 'hart', 'lezgi'],
  ir: ['levy', 'tuf', 'jaz', 'sarbaz', 'elat', 'noker', 'zam', 'top', 'hart'],
  ku: ['levy', 'tuf', 'jaz', 'sarbaz', 'kurd', 'noker', 'zam', 'top'],
  ge: ['levy', 'mount', 'tuf', 'sarbaz', 'tavadi', 'top', 'hart', 'lezgi'],
  dg: ['high', 'tuf', 'jaz', 'uzden', 'top'],
  nc: ['high', 'tuf', 'uzden', 'top'],
  st: ['kalm', 'lancer', 'tuf', 'top'],
  ru: ['line', 'gren', 'jager', 'cossack', 'dragoon', 'fart'],
  ot: ['levend', 'jan', 'nizam', 'sipahi', 'kurd', 'ocan'],
};
// starting army templates per culture (cycled)
const START_ARMY = {
  az: ['elat', 'levy', 'tuf', 'elat', 'levy', 'tuf', 'elat', 'tuf', 'levy', 'elat'],
  ir: ['elat', 'tuf', 'levy', 'elat', 'tuf', 'zam', 'elat', 'tuf', 'levy', 'elat'],
  ku: ['kurd', 'levy', 'tuf', 'kurd', 'levy', 'kurd', 'tuf', 'kurd'],
  ge: ['mount', 'tavadi', 'levy', 'tuf', 'mount', 'tavadi', 'levy', 'tuf', 'mount'],
  dg: ['high', 'high', 'tuf', 'high', 'uzden', 'high', 'tuf', 'high'],
  nc: ['high', 'uzden', 'high', 'uzden', 'high', 'tuf', 'uzden'],
  st: ['kalm', 'lancer', 'kalm', 'kalm', 'lancer', 'kalm', 'kalm'],
  ru: ['line', 'cossack', 'line', 'gren', 'fart', 'cossack', 'line', 'dragoon', 'jager', 'line'],
  ot: ['jan', 'levend', 'sipahi', 'levend', 'jan', 'ocan', 'sipahi', 'kurd', 'levend', 'jan'],
};

// ===================== BUILDINGS =====================
const BUILD = {
  farm: { n: ['Irrigation Ditches', 'Kahriz Network', 'Great Canal'], cost: [110, 260, 560], time: [2, 3, 5], t: [null, null, 'kahriz'], d: 'More taxes, faster growth, room for more people; larger armies can be supplied.' },
  market: { n: ['Bazaar', 'Caravanserai', 'Grand Bazaar'], cost: [140, 330, 700], time: [2, 3, 5], t: [null, null, 'guilds'], d: 'Trade income; grows with every trade partner. Room for more people.' },
  works: { n: ['Workshops', 'Manufactures', 'Great Works'], cost: [130, 310, 680], time: [2, 3, 5], t: [null, null, 'manuf'], d: "Multiplies income from the villages. Room for more people." },
  fort: { n: ['Watchtowers', 'Fortress', 'Citadel'], cost: [130, 340, 780], time: [2, 4, 6], t: [null, null, 'bastion'], d: 'Garrison, walls and longer sieges.' },
  barracks: { n: ['Muster Field', 'Barracks', 'Arsenal'], cost: [130, 320, 740], time: [2, 3, 5], t: [null, null, 'foundry'], d: 'Unlocks better troops; more recruits per season in this town. An Arsenal sends out seasoned men.' },
  stable: { n: ['Pastures', 'Stud Farm'], cost: [150, 380], time: [2, 4], t: [null, null], d: 'Unlocks elite cavalry; horsemen cost 15% less in this town.' },
  faith: { n: ['House of Prayer', 'Great Temple', 'Holy Shrine'], cost: [110, 280, 600], time: [2, 3, 5], t: [null, null, 'tribal'], d: 'Public order.' },
  school: { n: ['Maktab', 'Madrasa', 'Great Madrasa'], cost: [130, 320, 680], time: [2, 4, 6], t: [null, null, 'courts'], d: 'Knowledge: +1.2 / +2.6 / +4.5 a season. Teachers, books and students speed every study.' },
  court: { n: ['Divankhana', "Khan's Palace", 'Grand Court'], cost: [200, 480, 950], time: [3, 4, 6], t: [null, 'divan', 'poets'], cap: 1, d: 'Capital only. Tax efficiency, Knowledge, prestige, order in the capital, administrative reach, more courtiers and protégés.' },
  lib: { n: ['Library', 'Great Library'], cost: [180, 420], time: [3, 4], t: [null, 'poets'], cap: 1, d: 'Capital only. Draws poets, scribes and scholars; one more place for a protégé at each level.' },
  mint: { n: ['Mint'], cost: [420], time: [4], t: ['coin'], cap: 1, d: 'Capital only. +12% to the income of every province; strike your own coin.' },
  port: { n: ['Fishing Wharf', 'Harbour'], cost: [140, 400], time: [2, 4], t: [null, 'ship'], coast: 1, d: 'Coastal only. Sea trade, especially with Astrakhan. Room for more people.' },
  mission: { n: ['Foreign Quarter'], cost: [450], time: [4], t: ['embassy'], cap: 1, d: 'Capital only. Resident foreigners: +3 Knowledge a season and a permanent source for foreign technologies.' },
};
// The third level may be built one of two ways: the one named above, or this one, dearer. With this one the building counts as its second level for what it gave before, and brings something else.
const THIRD = {
  farm: { n: 'Granaries', cost: 2600, d: 'Taxes and bread as a Kahriz Network; the town holds out 2 seasons longer under siege.', short: 'holds out 2 seasons longer', siege: 2 },
  barracks: { n: "Soldiers' Quarter", cost: 1600, d: 'Recruits as Barracks, and none come seasoned; the upkeep of the whole army is 5% less (four Quarters count at most).', short: 'army upkeep 5% less', upkeep: .05, max: 4 },
  faith: { n: 'Charitable Foundation', cost: 3000, d: 'Order as the second level; the town grows faster and has room for more people.', short: 'faster growth, more room', growth: .25, room: .3 },
  school: { n: "Poets' Academy", cost: 3200, d: 'Knowledge as a Madrasa; +4 prestige a year.', short: '+4 prestige a year', pres: 4 },
};
const FAITH_NAMES = { sh: ['Mosque', 'Friday Mosque', 'Shrine'], su: ['Mosque', 'Friday Mosque', 'Great Mosque'], ch: ['Church', 'Cathedral', 'Monastery'], bu: ['Khurul', 'Great Khurul', 'Monastery'] };
const SCHOOL_NAMES = { sh: ['Maktab', 'Madrasa', 'Great Madrasa'], su: ['Maktab', 'Madrasa', 'Great Madrasa'], ch: ['Parish School', 'Seminary', 'Academy'], bu: ['Monks\' School', 'School of Tsanid', 'Great School'] };

// ===================== TECHNOLOGIES =====================
// tier 1: native. tier 2: slow (x0.6) without a foreign source. tier 3: very slow (x0.25) without a source.
const TECH = {
  // --- Arms ---
  levies: { n: 'Tribal Registers', br: 'mil', cost: 40, tier: 1, d: 'Muster rolls for the elat tribes. Units cost 10% less.' },
  flint: { n: 'Flintlock Muskets', br: 'mil', cost: 70, tier: 2, d: 'Replaces the matchlock. +10% infantry firepower; unlocks Jazayerchi.' },
  zamb: { n: 'Zamburak Corps', br: 'mil', cost: 70, tier: 1, req: ['levies'], d: 'Swivel guns on camels, in the manner of Nadir Shah. Unlocks Zamburaks.' },
  merc: { n: 'Highland Contracts', br: 'mil', cost: 60, tier: 1, d: 'Standing agreements with Dagestani captains. Mercenaries 30% cheaper and available everywhere.' },
  guard: { n: 'Standing Guard', br: 'mil', cost: 90, tier: 1, req: ['levies'], d: "A paid household corps. Unlocks the Nokers of the household; -10% upkeep." },
  bastion: { n: 'Fortress Engineering', br: 'mil', cost: 110, tier: 2, d: 'Thick walls and flanking towers. Unlocks Citadels; +20% wall strength, and our own walls hold one season longer.' },
  foundry: { n: 'Gun Foundry', br: 'mil', cost: 140, tier: 2, req: ['flint'], d: 'Casting your own cannon. Unlocks Arsenals and Topchu Cannon.' },
  mining: { n: 'Siege Mining', br: 'mil', cost: 110, tier: 2, req: ['bastion'], d: 'Sappers and mines. Sieges end 2 seasons sooner.' },
  drill: { n: 'Drill & Volley Fire', br: 'mil', cost: 170, tier: 3, req: ['flint'], d: 'European drill. +15% infantry firepower, +1 morale.' },
  hartil: { n: 'Horse Artillery', br: 'mil', cost: 190, tier: 3, req: ['foundry'], d: 'Light guns that keep pace with cavalry. Unlocks Horse Artillery.' },
  nizam: { n: 'New Order Army', br: 'mil', cost: 230, tier: 3, req: ['drill'], d: 'Nizam-i Jadid: regular regiments in the European manner. Unlocks Sarbaz infantry.' },
  staff: { n: 'Staff & Field Maps', br: 'mil', cost: 220, tier: 3, req: ['drill'], d: 'All generals +1 Command; +10 to the march of every army.' },
  // --- Trade & Crafts ---
  kahriz: { n: 'Kahriz Irrigation', br: 'eco', cost: 45, tier: 1, d: 'Underground channels. Unlocks Great Canals; +15% growth, and room for more people in every town.' },
  seri: { n: 'Sericulture', br: 'eco', cost: 60, tier: 1, d: 'Better mulberry groves and reeling. +30% income from silk, cotton and madder.' },
  caravan: { n: 'Caravan Guards', br: 'eco', cost: 60, tier: 1, d: 'Safe roads. +20% income from bazaars.' },
  coin: { n: 'Own Coinage', br: 'eco', cost: 90, tier: 1, req: ['caravan'], d: 'Strike abbasi in your own name. Unlocks the Mint.' },
  naphtha: { n: 'Naphtha & Salt Works', br: 'eco', cost: 80, tier: 1, d: 'Deeper wells and pans. +40% income from naphtha, salt, copper and iron.' },
  guilds: { n: 'Merchant Guilds', br: 'eco', cost: 110, tier: 2, req: ['caravan'], d: 'Armenian, Indian and Persian trading houses. Unlocks the Great Bazaar.' },
  ship: { n: 'Caspian Shipping', br: 'eco', cost: 110, tier: 2, d: 'Kirzhims and busses. Unlocks Harbours; ports earn 50% more.' },
  survey: { n: 'Land Survey', br: 'eco', cost: 120, tier: 2, req: ['coin'], d: 'A proper cadastre. +12% tax income.' },
  charter: { n: 'Astrakhan Charter', br: 'eco', cost: 130, tier: 2, req: ['ship'], d: 'Privileges for your merchants in foreign marts. Each trade partner is worth 40% more.' },
  manuf: { n: 'Manufactories', br: 'eco', cost: 190, tier: 3, req: ['guilds'], d: 'Large workshops with hired labour. Unlocks Great Works.' },
  medic: { n: 'Quarantine & Medicine', br: 'eco', cost: 170, tier: 3, d: 'Plague cordons and trained physicians. Plague carries off half as many; +10% growth, and room for more people in every town.' },
  bank: { n: 'Bills of Exchange', br: 'eco', cost: 210, tier: 3, req: ['guilds', 'survey'], d: 'Credit across borders. +15% income from bazaars; buildings cost 10% less.' },
  // --- Court & Law ---
  divan: { n: 'Divan Chancery', br: 'sta', cost: 45, tier: 1, d: 'Scribes and a vizier. Unlocks the Palace; +2 administrative reach.' },
  tribal: { n: 'Tribal Diplomacy', br: 'sta', cost: 60, tier: 1, d: 'Gifts and marriages among the elat. Unlocks the Holy Shrine; +5 public order everywhere.' },
  courts: { n: 'Courts of Law', br: 'sta', cost: 80, tier: 1, req: ['divan'], d: 'Qadis and customary judges. Unlocks the Great Madrasa; +5 order.' },
  spies: { n: 'Network of Informers', br: 'sta', cost: 80, tier: 1, d: 'Ears in every caravanserai. Agent missions +20% success; foreign plots fail more often.' },
  marry: { n: 'Dynastic Marriages', br: 'sta', cost: 70, tier: 1, req: ['tribal'], d: 'Diplomatic proposals are accepted more readily.' },
  toler: { n: 'Tolerance of Faiths', br: 'sta', cost: 100, tier: 1, req: ['courts'], d: 'Guarantees to meliks, catholicoi and jamaats. No unrest from foreign faiths.' },
  naibs: { n: 'Provincial Naibs', br: 'sta', cost: 120, tier: 2, req: ['divan'], d: 'Appointed deputies in every mahal. +5 administrative reach.' },
  poets: { n: 'Court Chroniclers', br: 'sta', cost: 110, tier: 1, req: ['divan'], d: 'Poets and historians at court. Unlocks the Grand Court and the Great Library; +2 prestige each year.' },
  embassy: { n: 'Permanent Embassies', br: 'sta', cost: 160, tier: 2, req: ['marry'], d: 'Resident envoys. Unlocks the Foreign Quarter.' },
  taxcode: { n: 'Codified Taxation', br: 'sta', cost: 170, tier: 2, req: ['naibs'], d: 'Fixed dues instead of arbitrary levies. +8% taxes, +5 order.' },
  press: { n: 'Printing Press', br: 'sta', cost: 220, tier: 3, req: ['embassy'], d: 'Books in your own tongue. +3 Knowledge per season.' },
  reform: { n: 'State Council', br: 'sta', cost: 240, tier: 3, req: ['taxcode'], d: 'Ministries after the European fashion. +6 administrative reach, -15% corruption.' },
};
const START_TECH = {
  az: ['levies'], ir: ['levies', 'zamb', 'divan', 'caravan'], ku: ['levies'], ge: ['divan', 'courts', 'flint'], dg: ['merc'], nc: [], st: ['levies'],
  ru: ['levies', 'flint', 'guard', 'bastion', 'foundry', 'mining', 'drill', 'hartil', 'staff', 'kahriz', 'caravan', 'coin', 'naphtha', 'guilds', 'ship', 'survey', 'charter', 'manuf', 'medic', 'bank', 'divan', 'courts', 'spies', 'naibs', 'embassy', 'taxcode', 'press', 'reform', 'poets', 'marry'],
  ot: ['levies', 'flint', 'guard', 'bastion', 'foundry', 'mining', 'zamb', 'kahriz', 'caravan', 'coin', 'guilds', 'ship', 'survey', 'divan', 'courts', 'spies', 'naibs', 'embassy', 'poets', 'marry', 'tribal', 'seri'],
};

// ===================== TRAITS / SKILLS =====================
// eff keys: cmd adm cun mor cav inf art mtn def atk siege loot order tax loy pres raid
const TRAITS = {
  cavm: { n: 'Master of Horse', d: '+15% cavalry strength', e: { cav: .15 }, g: 1 },
  gunner: { n: 'Master Gunner', d: '+20% artillery, +8% musket fire', e: { art: .2, fire: .08 }, g: 1 },
  mtnfox: { n: 'Mountain Fox', d: '+20% in hills and mountains', e: { mtn: .2 }, g: 1 },
  siegem: { n: 'Taker of Cities', d: 'Sieges 2 seasons shorter, +20% in assaults', e: { siege: 2 }, g: 1 },
  defend: { n: 'Stubborn Defender', d: '+18% when defending', e: { def: .18 }, g: 1 },
  raider: { n: 'Raider', d: '+15% when attacking, double loot', e: { atk: .15, loot: 1 }, g: 1 },
  inspir: { n: 'Beloved by the Men', d: '+1 morale to the army', e: { mor: 1 }, g: 1 },
  night: { n: 'Night Fighter', d: 'The opening clash hits 30% harder', e: { night: .3 }, g: 1 },
  logis: { n: 'Quartermaster', d: 'His army never goes hungry, costs 15% less and marches further: +12', e: { logis: 1 }, g: 1 },
  drill: { n: 'Drillmaster', d: 'Troops gain experience twice as fast', e: { xp: 1 }, g: 1 },
  lion: { n: 'Lionheart', d: '+1 Command, +1 morale, more likely to fall in battle. If he rules, the beys are proud of him', e: { cmd: 1, mor: 1, risk: 1 }, g: 1 },
  just: { n: 'Just', d: '+2 Stewardship; +5 order where he governs and less theft under him. If he rules, +2 order everywhere, and other faiths trust him', e: { adm: 2, order: 5 } },
  builder: { n: 'Builder', d: 'Buildings 20% cheaper where he governs, 10% cheaper everywhere if he rules', e: { build: .2 } },
  merchant: { n: "Merchant's Friend", d: '+25% income from bazaars where he governs; +1 Stewardship', e: { adm: 1, trade: .25 } },
  mystic: { n: 'Sufi', d: 'Given to prayer and the company of dervishes. +8 order where he governs, -1 Stewardship. If he rules, +4 order everywhere, and the ulema love him', e: { order: 8, adm: -1 } },
  learned: { n: 'Learned', d: '+1 Stewardship, +1 Cunning', e: { adm: 1, cun: 1 } },
  hunter: { n: 'Great Hunter', d: '+1 Command, +5 loyalty. If he rules, the beys love his company', e: { cmd: 1, loy: 5 } },
  schemer: { n: 'Schemer', d: '+2 Cunning', e: { cun: 2 } },
  poet: { n: 'Poet', d: '+1 Cunning, +1 prestige each year, +0.5 Knowledge a season', e: { cun: 1, pres: 2 } },
  pious: { n: 'Pious', d: '+6 order where he governs. If he rules, +3 order everywhere, and the ulema love him', e: { order: 6 } },
  loyal: { n: 'Loyal', d: '+40 loyalty', e: { loy: 40 } },
  cruel: { n: 'Cruel', d: 'Enemy morale -1; -4 order where he governs. If he rules, -2 order everywhere, and other faiths fear him', e: { dread: 1, order: -4 } },
  greedy: { n: 'Greedy', d: '+10% tax, -6 order where he governs, and more theft under him. If he rules, -3 order everywhere', e: { taxg: .1, order: -6 } },
  drunk: { n: 'Drunkard', d: '-1 Command, -1 Stewardship. If he rules, the ulema despise him', e: { cmd: -1, adm: -1 } },
  coward: { n: 'Faint-hearted', d: '-1 morale to the army', e: { mor: -1 } },
  ambit: { n: 'Ambitious', d: '+1 Command, -25 loyalty', e: { cmd: 1, loy: -25 } },
  scar: { n: 'Scarred', d: 'Wounded in battle. +1 morale, -1 Cunning', e: { mor: 1, cun: -1 } },
  vict: { n: 'Victorious', d: 'Famed for his victories. +1 Command, +1 morale', e: { cmd: 1, mor: 1 } },
  wise: { n: 'Wise', d: '+1 to all abilities, +0.5 Knowledge a season', e: { cmd: 1, adm: 1, cun: 1 } },
};
const SKILL_POOL = ['cavm', 'gunner', 'mtnfox', 'siegem', 'defend', 'raider', 'inspir', 'night', 'logis', 'drill', 'lion', 'just', 'schemer', 'merchant', 'builder'];

// ===================== CHARACTERS =====================
// starting rulers: faction: [name, born, cmd, adm, cun, traits]
const RULERS = {
  kar: ['Panah Ali Khan Javanshir', 1693, 7, 6, 6, ['lion', 'builder']],
  gan: ['Shahverdi Khan Ziyadoghlu', 1700, 5, 5, 4, []],
  shk: ['Haji Chalabi Khan', 1703, 7, 6, 5, ['defend', 'pious']],
  shr: ['Haji Muhammad Ali Khan', 1705, 4, 6, 5, ['merchant']],
  qub: ['Huseyn Ali Khan', 1709, 5, 6, 5, ['just']],
  bak: ['Mirza Muhammad Khan', 1727, 4, 6, 5, ['merchant']],
  der: ['Muhammad Huseyn Khan', 1710, 4, 4, 4, []],
  jav: ['Tala Hasan Khan', 1712, 5, 4, 4, []],
  tal: ['Jamaladdin "Qara" Khan', 1708, 5, 5, 6, ['schemer']],
  nax: ['Heydar Qoli Khan Kangarli', 1705, 5, 5, 4, ['cavm']],
  eri: ['Mir Mehdi Khan Qasimli', 1700, 4, 5, 4, []],
  ili: ['Ali Sultan of Ilisu', 1702, 5, 4, 5, ['mtnfox']],
  jar: ['Elder Ali of Jar', 1698, 6, 3, 4, ['raider']],
  tab: ['Amir Aslan Khan Afshar', 1695, 6, 4, 4, ['ambit']],
  urm: ['Fath-Ali Khan Afshar', 1710, 8, 5, 6, ['ambit', 'cavm']],
  khy: ['Shahbaz Khan Dunbuli', 1700, 5, 5, 5, []],
  mak: ['Ahmad Sultan Bayat', 1700, 5, 5, 4, ['defend']],
  qdg: ['Kazim Khan Qaradaghi', 1702, 5, 4, 5, ['mtnfox']],
  ard: ['Nazar Ali Khan Shahsevan', 1715, 5, 5, 4, ['cavm']],
  sar: ['Ali Khan Shaqaqi', 1708, 6, 4, 4, ['raider']],
  mar: ['Ali Qoli Khan Muqaddam', 1706, 4, 5, 4, []],
  zan: ['Zulfaqar Khan Afshar', 1712, 6, 5, 4, ['ambit']],
  gil: ['Hajji Jamal Fumani', 1695, 4, 6, 6, ['merchant']],
  geo: ['King Teimuraz II', 1695, 6, 7, 6, ['wise']],
  ime: ['King Alexander V', 1704, 4, 4, 4, []],
  min: ['Otia Dadiani', 1700, 5, 4, 5, []],
  abk: ['Manuchar Shervashidze', 1705, 5, 4, 4, []],
  sha: ['Khasbulat Shamkhal', 1700, 5, 5, 5, []],
  ava: ['Muhammad Nutsal', 1712, 7, 4, 5, ['raider', 'mtnfox']],
  gaz: ['Muhammad Khan of Kumukh', 1708, 6, 4, 6, ['schemer']],
  kai: ['Ahmad Khan Utsmi', 1680, 5, 5, 6, ['wise']],
  kab: ['Batoko Bekmurzin', 1695, 6, 4, 5, ['cavm']],
  che: ['Aidemir Turlov', 1700, 6, 3, 4, ['mtnfox']],
  cir: ['Aslan-Giray of Temirgoy', 1705, 6, 3, 4, ['cavm']],
  nog: ['Kasay Murza', 1700, 5, 3, 4, ['raider']],
  kal: ['Donduk-Dashi Khan', 1690, 6, 5, 5, ['cavm']],
  adl: ['Hasan Ali Khan Ardalan', 1705, 5, 5, 5, []],
  znd: ['Karim Khan Zand', 1705, 9, 8, 7, ['just', 'inspir']],
  qaj: ['Muhammad Hasan Khan Qajar', 1722, 8, 5, 5, ['lion', 'cavm']],
  afs: ['Ibrahim Shah Afshar', 1725, 5, 3, 4, ['cruel']],
  rus: ['Governor of Astrakhan', 1700, 6, 6, 6, []],
  ott: ['Pasha of Erzurum', 1700, 5, 5, 5, []],
};
// the chief of the Russians on the Caucasus: from the year, his title, his title with the place. A viceroyalty stood there only from 1785 to 1796; "in Georgia" is said only while Tiflis is Russian (see rusChief)
const RUS_CHIEF = [[1748, 'Governor', 'Governor of Astrakhan'], [1785, 'Viceroy', 'Viceroy of the Caucasus'], [1797, 'Governor', 'Governor of Astrakhan'], [1802, 'Commander-in-Chief', 'Commander-in-Chief in Georgia']];
// scripted arrivals: [year, faction, name, born, cmd, adm, cun, traits, role('heir'|'gen')]
const CHAR_SCRIPT = [
  [1748, 'kar', 'Ibrahim Khalil Javanshir', 1732, 6, 7, 7, ['schemer'], 'heir'],
  [1748, 'kar', 'Mehrali Bey Javanshir', 1735, 6, 4, 4, ['lion'], 'gen'],
  [1769, 'kar', 'Molla Panah Vagif', 1717, 2, 8, 9, ['poet', 'wise'], 'gen'],
  [1781, 'kar', 'Mehdi Qoli Javanshir', 1763, 5, 5, 5, [], 'heir'],
  [1748, 'qub', 'Fatali Khan of Quba', 1736, 8, 8, 9, ['schemer', 'inspir'], 'heir'],
  [1789, 'qub', 'Ahmad Khan of Quba', 1769, 4, 5, 4, [], 'heir'],
  [1791, 'qub', 'Sheikh Ali Khan', 1778, 7, 4, 5, ['mtnfox', 'raider'], 'heir'],
  [1748, 'shk', 'Aghakishi Bey', 1725, 4, 4, 3, [], 'heir'],
  [1759, 'shk', 'Muhammad Huseyn Khan Mushtaq', 1730, 5, 6, 6, ['poet'], 'heir'],
  [1780, 'shk', 'Haji Abdulqadir Khan', 1730, 5, 5, 6, ['ambit'], 'heir'],
  [1783, 'shk', 'Muhammad Hasan Khan of Sheki', 1755, 5, 6, 6, ['builder'], 'heir'],
  [1795, 'shk', 'Selim Khan', 1765, 6, 4, 5, ['ambit'], 'heir'],
  [1748, 'shr', 'Aghasi Khan Sarkar', 1731, 6, 4, 5, ['cavm'], 'heir'],
  [1790, 'shr', 'Mustafa Khan of Shirvan', 1768, 6, 6, 7, ['schemer'], 'heir'],
  [1768, 'gan', 'Javad Khan Ziyadoghlu', 1748, 8, 6, 6, ['lion', 'defend'], 'heir'],
  [1748, 'bak', 'Malik Muhammad Khan', 1736, 4, 5, 5, [], 'heir'],
  [1792, 'bak', 'Huseyn Qoli Khan of Baku', 1774, 5, 4, 7, ['schemer'], 'heir'],
  [1768, 'tal', 'Mir Mustafa Khan', 1747, 6, 6, 7, ['defend'], 'heir'],
  [1780, 'nax', 'Kalb Ali Khan Kangarli', 1755, 7, 5, 5, ['cavm'], 'heir'],
  [1816, 'nax', 'Ehsan Khan Kangarli', 1789, 6, 6, 6, [], 'heir'],
  [1759, 'eri', 'Huseyn Ali Khan Qajar', 1730, 5, 6, 6, ['defend'], 'heir'],
  [1784, 'eri', 'Muhammad Khan Qajar of Erivan', 1760, 5, 5, 5, [], 'heir'],
  [1807, 'eri', 'Huseyn Qoli Khan Sardar', 1742, 8, 7, 6, ['defend', 'builder'], 'heir'],
  [1756, 'tab', 'Najaf Qoli Khan Dunbuli', 1725, 6, 6, 5, ['builder'], 'heir'],
  [1765, 'urm', 'Imam Qoli Khan Afshar', 1740, 6, 5, 4, [], 'heir'],
  [1748, 'khy', 'Ahmad Khan Dunbuli', 1728, 6, 7, 6, ['just'], 'heir'],
  [1786, 'khy', 'Jafar Qoli Khan Dunbuli', 1760, 7, 4, 6, ['ambit'], 'heir'],
  [1748, 'gil', 'Hedayatollah Khan', 1732, 5, 7, 6, ['merchant'], 'heir'],
  [1748, 'geo', 'Erekle II', 1720, 9, 7, 7, ['lion', 'vict'], 'heir'],
  [1766, 'geo', 'Giorgi XII', 1746, 4, 5, 4, ['pious'], 'heir'],
  [1795, 'geo', 'Prince Alexander Batonishvili', 1770, 7, 3, 6, ['raider'], 'gen'],
  [1751, 'ime', 'Solomon I', 1735, 7, 6, 5, ['lion', 'pious'], 'heir'],
  [1789, 'ime', 'Solomon II', 1772, 6, 5, 5, ['defend'], 'heir'],
  [1757, 'min', 'Katsia II Dadiani', 1735, 5, 5, 5, [], 'heir'],
  [1777, 'ava', 'Umma Khan the Great', 1761, 9, 5, 6, ['raider', 'lion'], 'heir'],
  [1789, 'gaz', 'Surkhay Khan II', 1744, 7, 4, 7, ['mtnfox', 'schemer'], 'heir'],
  [1748, 'kai', 'Amir Hamza Utsmi', 1722, 7, 4, 5, ['raider'], 'heir'],
  [1785, 'che', 'Sheikh Mansur', 1760, 7, 4, 7, ['inspir', 'pious', 'mtnfox'], 'heir'],
  [1761, 'kal', 'Ubashi Khan', 1744, 5, 5, 4, [], 'heir'],
  [1754, 'adl', 'Khosrow Khan Ardalan', 1728, 7, 7, 6, ['just'], 'heir'],
  [1799, 'adl', 'Amanollah Khan Ardalan', 1775, 6, 7, 6, ['builder'], 'heir'],
  [1748, 'znd', 'Sadeq Khan Zand', 1712, 6, 4, 4, [], 'heir'],
  [1787, 'znd', 'Lotf Ali Khan Zand', 1769, 9, 4, 4, ['lion', 'cavm'], 'heir'],
  [1760, 'qaj', 'Agha Mohammad Khan', 1742, 9, 8, 9, ['cruel', 'schemer', 'siegem'], 'heir'],
  [1790, 'qaj', 'Fath-Ali (Baba Khan)', 1772, 5, 6, 6, ['poet'], 'heir'],
  [1805, 'qaj', 'Abbas Mirza', 1789, 8, 8, 6, ['drill', 'just'], 'heir'],
  [1748, 'afs', 'Shahrokh Mirza', 1734, 3, 4, 3, [], 'heir'],
];
const NAMES = {
  az: [['Ali', 'Huseyn', 'Hasan', 'Mammad', 'Ibrahim', 'Mustafa', 'Ahmad', 'Jafar', 'Rahim', 'Abbas', 'Selim', 'Kazim', 'Ugurlu', 'Asad', 'Farajulla', 'Mehdi', 'Najaf', 'Safar', 'Allahverdi', 'Hajji'], ['Bey', 'Khan', 'Agha', 'Sultan', 'Qoli Bey', 'Bey Javanshir', 'Bey Shahsevan', 'Agha Kangarli', 'Bey Afshar', 'Bey Dunbuli']],
  ir: [['Ali', 'Reza', 'Mohammad', 'Hossein', 'Morteza', 'Ebrahim', 'Mostafa', 'Jafar', 'Sadeq', 'Abbas', 'Nasrollah', 'Esmail', 'Hedayat', 'Soleyman', 'Zaki'], ['Khan', 'Mirza', 'Qoli Khan', 'Beg', 'Khan Qajar', 'Khan Afshar', 'Khan Zand', 'Soltan']],
  ku: [['Khosrow', 'Ahmad', 'Sobhan', 'Rostam', 'Amanollah', 'Hasan', 'Abbas', 'Mohammad', 'Karim'], ['Khan', 'Beg', 'Agha', 'Khan Ardalan', 'Beg Mukri']],
  ge: [['Giorgi', 'David', 'Vakhtang', 'Levan', 'Zurab', 'Otar', 'Kaikhosro', 'Ioane', 'Revaz', 'Zaal', 'Papuna', 'Rostom'], ['Orbeliani', 'Amilakhvari', 'Tsitsishvili', 'Eristavi', 'Andronikashvili', 'Cholokashvili', 'Abashidze', 'Tsereteli', 'Dadiani', 'Shervashidze', 'Baratashvili']],
  dg: [['Muhammad', 'Ali', 'Surkhay', 'Umar', 'Akhmad', 'Gamzat', 'Nutsal', 'Mahdi', 'Aslan', 'Rustam', 'Chupan', 'Murtuzali', 'Kazi'], ['Bek', 'Khan', 'of Akusha', 'of Khunzakh', 'of Kumukh', 'Qadi', 'of Tarki', 'of Jar']],
  nc: [['Aslanbek', 'Kurgoko', 'Temryuk', 'Dzhankhot', 'Kazi', 'Misost', 'Bekmurza', 'Islam', 'Kaituko', 'Atazhuko', 'Beibulat'], ['Atazhukin', 'Kaitukin', 'Bekmurzin', 'Misostov', 'Hatokshoko', 'Turlov', 'Bolotoko', 'Taimiev']],
  st: [['Donduk', 'Dorji', 'Tsebek', 'Galdan', 'Bambar', 'Sheareng', 'Yandyk', 'Zamyan', 'Murat', 'Islam', 'Jan-Mambet'], ['Taishi', 'Noyon', 'Murza', 'Bey', 'Zaisang']],
  ru: [['Ivan', 'Pavel', 'Alexei', 'Pyotr', 'Nikolai', 'Fyodor', 'Semyon', 'Dmitri', 'Karl', 'Ilya'], ['Medem', 'Jacobi', 'Potemkin', 'Lazarev', 'Glazenap', 'Bulgakov', 'Nebolsin', 'Portnyagin', 'Lisanevich', 'Karyagin', 'Madatov', 'Velyaminov']],
  ot: [['Suleiman', 'Ibrahim', 'Yusuf', 'Hasan', 'Mehmed', 'Ali', 'Selim', 'Sherif', 'Koca', 'Numan'], ['Pasha', 'Agha', 'Bey', 'Pasha of Kars', 'Pasha of Akhaltsikhe', 'Pasha of Van']],
};
// initial relations [a,b,value]
const REL0 = [
  ['kar', 'gan', -15], ['kar', 'shk', -30], ['kar', 'urm', -25], ['kar', 'geo', 10], ['kar', 'qdg', -10], ['kar', 'nax', -10], ['kar', 'ava', 15],
  ['shk', 'geo', -40], ['shk', 'jar', 30], ['shk', 'shr', -10], ['shk', 'gaz', 15], ['geo', 'jar', -60], ['geo', 'ava', -40], ['geo', 'gan', -15], ['geo', 'eri', -15],
  ['geo', 'ime', 35], ['geo', 'rus', 40], ['geo', 'ott', -35], ['ime', 'ott', -40], ['ime', 'min', -10], ['min', 'abk', -15], ['abk', 'ott', 30],
  ['qub', 'der', -15], ['qub', 'shr', -20], ['qub', 'bak', 20], ['qub', 'kai', 10], ['qub', 'gaz', -25], ['shr', 'gaz', -30], ['der', 'kai', -15],
  ['urm', 'tab', -25], ['urm', 'khy', -20], ['urm', 'znd', -30], ['znd', 'qaj', -60], ['znd', 'afs', -30], ['qaj', 'afs', -40], ['znd', 'adl', -10],
  ['kab', 'rus', 10], ['kab', 'nog', -15], ['kal', 'nog', -40], ['kal', 'rus', 40], ['kal', 'kab', -15], ['che', 'rus', -20], ['cir', 'rus', -20], ['cir', 'ott', 30],
  ['nog', 'ott', 30], ['nog', 'rus', -25], ['sha', 'rus', 30], ['sha', 'ava', -15], ['ava', 'gaz', 10], ['tal', 'gil', -20], ['tal', 'ard', -10],
  ['rus', 'ott', -40], ['eri', 'ott', -20], ['mak', 'ott', -10], ['adl', 'ott', -25], ['bak', 'rus', 10], ['der', 'rus', 5], ['gil', 'rus', 15],
];
// fort levels at start for notable strongholds
const FORT0 = { Derbent: 3, Erivan: 3, Kars: 3, Erzurum: 3, Astrakhan: 3, Shusha: 1, Tiflis: 2, Ganja: 2, Baku: 2, Tabriz: 2, Akhaltsikhe: 2, Van: 2, Kizlyar: 2, Nukha: 1, Shamakhi: 1, Trabzon: 2, Mosul: 2, Diyarbakir: 2, Hamadan: 1, Qazvin: 1, Astarabad: 2, Khunzakh: 2, Gunib: 2, Kutaisi: 2, Maku: 2, Lankaran: 1, Urmia: 2, Khoy: 2, Sanandaj: 1, Tehran: 2, Kermanshah: 2, Bayazit: 2, Azov: 2, Poti: 2, Batumi: 1, Sukhumi: 1, Quba: 1, Nakhchivan: 1, Alinja: 2, Ardabil: 1, Rasht: 1, Zanjan: 1, Akhalkalaki: 2 };
const RELIEF = 1.2; // by how much the armies that go to relieve a town must outweigh the host before it, for the computer to send them and for the news of danger to say "that is enough": at an edge of a tenth they win one battle in three, at a fifth nearly all
const BLIND_ODDS = .88; // the best the forecast promises for a town we do not see: of 4946 such marches that looked certain we won 88 in a hundred, the rest met an army we knew nothing of
const FORE_WORD = [.97, .7, .3, .03]; // the share of such battles we win from which the forecast says "We cannot lose", "We should win", "It could go either way", "We should lose"; below the last, "We will be beaten back" ("We will be destroyed" when the losses are 80 % or more). "Cannot" is said only of what fails less than once in thirty
const IDLE_MEN = 200; // an army smaller than this could not have saved a town, and the news of the loss does not speak of it: a town keeps a watch of 200 men and more
// lean: the same for a vassal or a court of two provinces or fewer, which has little else to do (RUL-74); a war in which nothing happens is a silence too
// Envoys in time of peace. gap: seasons between two of them, chance: that one comes in a season when somebody has a reason, quiet: seasons of silence after which a small scene comes
// home: a court that has heard no scene written for it alone in so many seasons hears one of them first
// Every answer has its price: [gold to us, relations with him who asks, relations with the one it touches]; the no costs relations with him who asks
const EMB = { gap: 2, chance: .75, quiet: 3, lean: 2, again: 32, home: 8, pass: { yes: [60, 8, -15], no: -6, rel: -10, t: 8 }, marry: { yes: [-100, 20, -8], no: -8, rel: 10 }, ally: { yes: [0, 10, -12], no: -8, rel: 35 }, loan: { yes: [-300, 12, -8], no: -4, back: [50, 6] } }; // loan: what comes back a season and for how many seasons: as much as was given, no more
// Small dealings between neighbours, each with a price on both sides. rep: seasons before the same kind is asked again. grain: gold for the sale, relations, order while the bread is dear (for `t` seasons); gift: relations for giving it away.
// men: gold for the volunteers, relations, theirs with the foe, share of the capital's people who go. builders: gold, relations, knowledge lost. fled: give: [relations, prestige]; keep: [gold, relations, prestige]
Object.assign(EMB, { rep: 24, grain: { yes: [60, 8, 0], order: -5, t: 4, gift: 20, no: -6 }, men: { yes: [90, 10, -12], pop: .04, no: -6 }, builders: { yes: [70, 10, 0], know: 25, no: -4 }, fled: { give: [14, -6], keep: [-60, -14, 8] } });
const LOAN = { purse: 120, ours: 500, rel: -10, gap: 32 }; // a realm at war asks us for gold when its own chest is under `purse`, ours holds `ours` (the loan of 300 leaves us 200), it likes us better than `rel`; one request in `gap` seasons, so a long game sees one or two. The price of the answers is in EMB.loan
if (typeof module !== 'undefined') module.exports = {};
// ===================== WHAT EACH REALM IS GOOD AND BAD AT =====================
// It belongs to the realm, not to its ruler. f: [[name, why, { effect: value }], ...]; a third element true marks a burden. All balance is here.
// tax, res (villages), trade, port, growth, upkeep, build, fort, inf, cav, art, merc: shares; order, know, pres, dip, loy, cap (provinces), rec (recruits a season in the capital), mp (march), cvn (caravans), gold (at the start): amounts;
// winter: no slowing in winter; faith: share by which the grievance of other faiths is lightened; loot: share more plunder
const NATION = {
  kar: [['Horse-breeders of the Ilats', 'The Karabakh horse and the tribes that ride it.', { cav: -.25, upkeep: -.1 }], ['The Rock of Shusha', 'No one builds walls like men who have a cliff to put them on.', { fort: -.4 }], ['Five quarrelling melikdoms', 'The Armenian meliks of the hills bow late and rise early.', { order: -1 }, true]],
  gan: [['Orchards and looms of Ganja', 'Silk, wine and madder from old, well-watered villages.', { res: .16 }], ['Ziyadoglu pride', 'A house that ruled as beylerbeys before others were khans bends its neck to no one.', { dip: -8 }, true]],
  shk: [['Silk of Nukha', 'Every house keeps worms, every road carries bales.', { trade: .2 }], ['"Come and you will see"', 'Haji Chalabi\'s answer to a shah: the mountain castles are quickly raised.', { fort: -.3 }]],
  shr: [['The silk road through Shamakhi', 'Merchants of Hind and Muscovy have known the way for centuries.', { trade: .12, cvn: 1 }], ['Two khans, one seat', 'Old Shamakhi and New Shamakhi do not forgive each other.', { order: -3 }, true]],
  qub: [['The gatherers of lands', 'A house that wins by marriage and patience.', { dip: 8, upkeep: -.08 }], ['Light hand over new lands', 'Conquered khans keep their courts and their customs.', { cap: 3, order: 2 }]],
  bak: [['Neft and salt', 'The wells of Balakhani burn, and the whole coast buys.', { res: .3 }], ['The best harbour of the Caspian', 'Ships from Astrakhan and Gilan lie side by side.', { port: .6 }], ['A town of merchants', 'Few here were born to the sabre.', { inf: .15, cav: .15 }, true]],
  der: [['The Gate of Gates', 'Whoever goes north or south pays at the wall.', { trade: .25 }], ['Walls of Anushirvan', 'The stones are there already; they need only mending.', { fort: -.5 }], ['A stubborn town', 'Derbent has shut its gates on its own khans.', { order: -4 }, true]],
  jav: [['Where Kura meets Araz', 'Fisheries, pastures and black soil.', { res: .2, growth: .25 }], ['Herdsmen of Mughan', 'They strike their tents at dawn and are gone.', { mp: 10 }]],
  tal: [['Children of the forest', 'Every Talysh village sends its marksmen.', { rec: 1, inf: -.1 }], ['Rice and silk of Lankaran', 'The wet coast feeds three harvests of trade.', { res: .14 }]],
  nax: [['The Kengerli horse', 'A tribe that serves in the saddle from father to son.', { cav: -.25 }], ['The bridge at Julfa', 'All that goes to Tabriz passes here.', { trade: .12 }]],
  eri: [['The fortress on the Zangi', 'Turks and Persians broke their teeth on it.', { fort: -.4 }], ['The plain of Ararat', 'Canals older than any khan.', { tax: .1 }], ['A frontier between two empires', 'Every word to one side offends the other.', { dip: -6 }, true]],
  ili: [['Keepers of the pass', 'Wool, slaves and iron cross the ridge by their leave.', { trade: .2 }], ['Kin beyond the mountains', 'Lezgin swordsmen come for the asking.', { merc: -.35, winter: 1 }]],
  jar: [['Every man a warrior', 'The free communities go to war by vote, and vote often.', { rec: 2, upkeep: -.2 }], ['No khan, no tax-gatherer', 'What the elders cannot ask for, they do not get.', { tax: -.2 }, true]],
  tab: [['The great bazaar', 'Six thousand shops under one roof.', { trade: .2 }], ['Old capital, old schools', 'Scribes and scholars remained when the shahs left.', { know: 1 }], ['A city that makes and unmakes rulers', 'The quarters and their strongmen obey when it suits them.', { order: -4 }, true]],
  urm: [['The Afshar horse', 'Nadir\'s own tribe has not forgotten how to charge.', { cav: -.18, upkeep: -.08 }], ['Kurds on the hills, Christians by the lake', 'Too many old scores in one valley.', { order: -3 }, true]],
  khy: [['The Dunbuli counting-house', 'Emirs who build bazaars before barracks.', { trade: .15 }], ['A friend at every court', 'The house has served shahs, sultans and tsars.', { dip: 6 }]],
  mak: [['The town under the cliff', 'A fortress roofed by a mountain.', { fort: -.5 }], ['A small court with small needs', 'The Bayat live as plainly as their herdsmen.', { upkeep: -.15 }]],
  qdg: [['The copper of Ahar', 'Mines, smelters and the men who know them.', { res: .15 }], ['Gun-founders of Karadagh', 'Where there is copper there will be cannon.', { art: -.3 }]],
  ard: [['The shrine of Sheikh Safi', 'The cradle of the Safavids: pilgrims, blessings, and a name.', { pres: 2, order: 5 }]],
  sar: [['The Shaqaqi levies', 'A warlike tribe with more sons than land.', { rec: 1, cav: -.15 }]],
  mar: [['The hill of the observatory', 'Tusi\'s walls are broken, but his town still reads.', { know: 1.6 }], ['Orchards under Sahand', 'Dried fruit for half of Iran.', { res: .12 }]],
  zan: [['The smiths of Zanjan', 'Knives, sabres and musket locks.', { inf: -.15 }], ['On the road to Isfahan', 'Every caravan sleeps here once.', { trade: .12 }]],
  gil: [['Silk of Gilan', 'The finest thread in Iran leaves from Rasht.', { res: .18 }], ['Harbours of the south', 'Anzali looks across to Astrakhan.', { port: .5 }], ['Fever in the forests', 'The damp kills more men than the sword.', { growth: -.2 }, true]],
  geo: [['A kingdom of many faiths', 'Armenian merchants, Muslim horsemen and Georgian monks serve one king.', { faith: .5 }], ['The king\'s school at Tiflis', 'Books in three alphabets.', { know: 1 }], ['The Lezgin raids', 'The eastern frontier must be watched every night of the year.', { upkeep: .1 }, true]],
  ime: [['Vineyards of Imereti', 'Wine enough to pay a tribute and still drink.', { res: .15 }], ['Castles in every gorge', 'There is always one more tower.', { fort: -.3 }], ['Princes who remember everything', 'The great houses serve the king when they are not fighting him.', { loy: -10 }, true]],
  min: [['The landing at Poti', 'Boxwood, honey and linen for the ships of the Porte.', { port: .6 }], ['A quiet green country', 'The Dadiani rule by custom.', { order: 4 }]],
  abk: [['Galleys of Sukhumi', 'The coast lives by the sea, and not always by trade.', { port: .8 }], ['Clans of the seven valleys', 'Each keeps its own count of what it owes.', { tax: -.15 }, true]],
  sha: [['The Kumyk plain', 'The only broad fields between the mountains and the sea.', { growth: .2 }], ['The market at Endirey', 'Highlanders come down to buy and sell everything.', { trade: .15 }]],
  ava: [['Raiders of Khunzakh', 'All Georgia knows the way they come.', { loot: .6, inf: -.15 }], ['Stone and snow', 'There is little to tax above the clouds.', { tax: -.15 }, true]],
  gaz: [['Silversmiths and pedlars', 'Kumukh\'s craftsmen walk as far as Istanbul.', { trade: .15 }], ['Swords for hire and for the khan', 'Boys learn the kinjal before their letters.', { inf: -.12 }]],
  kai: [['The armourers of Kubachi', 'Mail, muskets and blades from one village.', { inf: -.15 }], ['The Utsmi\'s law', 'An old written code that even the Utsmi obeys.', { order: 4 }]],
  kab: [['The stud farms of Kabarda', 'No finer light horse between the seas.', { cav: -.22 }], ['Teachers of manners to the Caucasus', 'Every prince sends a son to be raised here.', { dip: 6 }]],
  che: [['Free villages', 'Each tower sends its men, and no one sends the towers.', { rec: 2 }], ['No one above, no one below', 'Three days\' ride away, no one has heard of the elder.', { cap: -4 }, true]],
  cir: [['Riders of the Kuban', 'Mail shirts, silent raids and good horses.', { cav: -.15, rec: 1 }], ['Every valley its own prince', 'Obedience ends at the ridge.', { cap: -3 }, true]],
  nog: [['The horde on the move', 'A people in the saddle.', { mp: 18, cav: -.22 }], ['A country without towns', 'Masons are strangers here.', { build: .2 }, true]],
  kal: [['The great nomad host', 'Seventy thousand tents, and every tent a rider.', { mp: 18, upkeep: -.18 }], ['Felt, not stone', 'What cannot be loaded on a camel is not worth building.', { build: .25 }, true]],
  adl: [['Four hundred years of Valis', 'The house has outlived three dynasties by its tongue.', { dip: 8 }], ['Riders of the Kurdish hills', 'The tribes ride when the Vali calls.', { cav: -.12 }]],
  znd: [['The Regent of the people', 'Karim Khan would not be called shah, and the bazaars loved him for it.', { order: 5, growth: .15 }], ['A host far from home', 'The tribes of the south must be paid to stay in the north.', { upkeep: .1 }, true]],
  qaj: [['The Qajar horse', 'Turkmen steeds and a grudge handed down for generations.', { cav: -.15, loot: .3 }], ['Two branches of one tree', 'Upper and Lower Qajars hate each other best.', { order: -5 }, true]],
  afs: [['What is left of Nadir\'s treasure', 'The jewels of Delhi are mostly gone. Mostly.', { gold: 600 }], ['An empire falling apart', 'Every governor is waiting to see who wins.', { order: -5, loy: -8 }, true]],
};
function natV(f, k) { const N = NATION[f]; let v = 0; if (N) for (const x of N) if (x[2][k]) v += x[2][k]; return v; }
