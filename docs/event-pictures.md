# Which picture belongs to which event

A picture is of what the text speaks of. Where none fits, the window has the carpet pattern on a dark ground (`carpet` in the table); a view of the map is never shown. The names are the scenes of ART-32, `art/masterskaya/art`. A new picture: add it to the list and put its name in the lines of its events. `node test.js pictures` checks that every event of the game is here with its title, and that every name is in the list.

## Pictures

- `sarancha` locusts, bare ears of corn, the granary key
- `monety` clipped coins, scales, shears
- `xettat` a line of nəstəliq, reed pen, inkwell
- `novruz` səməni, painted eggs, candles
- `hekim` mortar, herbs, phials
- `ulduz` astrolabe, horoscope, hourglass
- `aras` the Qajar host fords the Aras: Agha Mohammad Khan on horseback in gold brocade, a standard-bearer, zamburak camels, snow mountains beyond the river
- `ashiq` two saz, qaval, a cup
- `multan` indigo, spices, rupees
- `kehriz` pick, rope, lamp, clay rings
- `ipek` cocoons, skeins, spindle
- `lahic` copper jugs, hammers
- `kubaci` daggers with niello, a sabre
- `sebeke` a half-made şəbəkə window
- `xalca` a carpet begun on the loom
- `boya` madder roots, red dye
- `dervish` kəşkül, beads, staff, patched robe
- `mugham` tar, kamança, qaval
- `meherrem` mosque portal, black banners, alam
- `telebe` madrasa students, an open book
- `ganja` dawn on the wall of Gəncə in January: Cavad xan with a raised sabre and a shield, a spearman at a storm ladder, a musketeer
- `manifest` the square before Sioni cathedral in Tiflis, 1801: a Russian official in a green uniform and a bicorne reads a scroll; three tavads listen, an old one in brocade, a young one in a black chokha with a hand on his dagger, a broad one with clenched fists; between them a table under a carpet with the royal crown on a cushion and a folded crimson banner
- `shusha97` a palace chamber in Şuşa at night: the carved door flung open, two running shadows on the passage wall, a cap with the royal cıqa and a bare sabre on the carpet, an overturned candlestick, a şəbəkə window and the full moon over the town
- `gemi` sugar loaf, iron, cloth, a treaty, roubles
- `maas` a patent with a gold seal, sable, roubles
- `duz` blocks of rock salt, pick
- `neft` leather bucket at an oil well, a torch
- `pohod` an army on the march
- `meliks` a castle beyond the window, a letter of five names, five seal rings
- `armenians` the yard of a caravanserai, a camel, bales of silk, a church bell
- `qarabagat` a herd on the steppe, a saddle and a bridle on a rail
- `zorxana` clubs, an iron bow, leather breeches in the light of the dome
- `qacaq` a mountain path at dusk, abandoned bales, a felt cloak, a flintlock
- `qurban` a ram with a red ribbon, a tray, a sheathed knife
- `hall` no painting: the hall of our own court, for what is asked of the ruler to his face (the field `hall` of the event)

Not painted yet; until then the carpet:

- waits: `dogovor` a treaty

## Great events (src/story.js)

| kind | id | title | picture |
|---|---|---|---|
| ev | azad | Azad Khan the Afghan | carpet |
| ev | chalabi | The Kings March on Şəki / We March on Şəki / Georgia Marches on Şəki | carpet |
| ev | qajshusha | The Qacar before Şuşa / The Qacar Crosses the Araz | pohod |
| ev | khresili | The Ottomans Invade Imereti | carpet |
| ev | fathali | Fətəli xan Əfşar Invades / Urmiya Invades Qarabağ | carpet |
| ev | karim | Kərim xan, Vəkil of the People / The Zənds, Masters of Iran | carpet |
| ev | karimaz | The Vəkil in Azərbaycan / The Zənds in Azərbaycan | carpet |
| ev | mozdok | A Fortress at Mozdok | carpet |
| ev | fataliderbent | Fətəli xan Claims Dərbənd / Quba Claims Dərbənd | carpet |
| ev | partition | The Partition of Şirvan / Quba Marches on Şirvan | carpet |
| ev | bakumarriage | A Wedding in Bakı | carpet |
| ev | rtw1 | War between the Tsarina and the Sultan | carpet |
| ev | kalmyk | The Kalmyk Exodus | carpet |
| ev | gavdushan | The Coalition against Quba / War on the Plain of Gavduşan | carpet |
| ev | kuchuk | The Peace of Küçük Kaynarca | waits for dogovor |
| ev | karimdies | Death of Kərim xan / The Zənds Divided | carpet |
| ev | tabrizquake | The Great Earthquake of Təbriz | carpet |
| ev | georgievsk | The Treaty of Georgievsk | waits for dogovor |
| ev | crimea | The End of the Nogai Steppe | carpet |
| ev | vladikavkaz | Vladikavkaz — "Rule the Caucasus" | carpet |
| ev | mansur | Sheikh Mansur Preaches Holy War | carpet |
| ev | umma | Umma Khan Descends on Georgia / The Avars Descend on Georgia | carpet |
| ev | tehran | Tehran, Seat of the Qacars / The Qacars Gather Strength | carpet |
| ev | rtw2 | The Second War of Catherine and the Sultan | carpet |
| ev | qajaraz | Ağa Məhəmməd in Azərbaycan / The Qacars in Azərbaycan | carpet |
| ev | zandfall | The Last of the Zənds / Zənd against Qacar / The Master of Iran | carpet |
| ev | agha | The Shah Crosses the Araz | aras |
| ev | zubov | Zubov's Persian Expedition | carpet |
| ev | paul | The Army Goes Home | carpet |
| ev | shusha97 | Murder at Şuşa | shusha97 |
| ev | geoannex | The Manifesto: Georgia Annexed | manifest |
| ev | tsitsianov | Prince Tsitsianov | carpet |
| ev | ganja | The Storming of Gəncə | ganja |
| ev | rpw1 | The First Russo-Persian War | carpet |
| ev | kurekchay | The Treaty of Kürəkçay | waits for dogovor |
| ev | baku1806 | Death at the Gates of Bakı / The Russians on the Caspian Shore | carpet |
| ev | rtw3 | Russia and the Porte at War Again | carpet |
| ev | west1810 | The End of Imereti / Under the Russian Eagle | manifest |
| ev | aslanduz | Aslandüz | carpet |
| ev | gulistan | The Treaty of Gülüstan | waits for dogovor |
| ev | yermolov | Yermolov and the Caucasian War | carpet |
| ev | abolish1 | A Khanate Abolished | carpet |
| ev | opw | Persia against the Ottomans | carpet |
| ev | abolish3 | A Letter from Yermolov / The Khans Pensioned Off | carpet |
| ev | rpw2 | The Second Russo-Persian War | carpet |
| ev | paskevich | Paskevich | carpet |
| ev | turkmenchay | The Treaty of Türkmənçay | waits for dogovor |
| ev | rtw4 | The Last War of the Age | carpet |
| ev | adrianople | The Treaty of Adrianople / The End of an Age | waits for dogovor |

## Scenes of the realm (src/flavor.js)

| kind | id | title | picture |
|---|---|---|---|
| fl | dervish | A Dervish at the Gate | dervish |
| fl | sufileave | The Call of the Road | dervish |
| fl | muharram | The Mourning of Məhərrəm | meherrem |
| fl | mawlid | The Mövlud | carpet |
| fl | hajj | The Caravan to Mecca | carpet |
| fl | qazi | The Qazi and the Merchants | ipek |
| fl | ashiq | The Contest of the Aşıqs | ashiq |
| fl | mugham | A Night of Muğam | mugham |
| fl | calligrapher | The Calligrapher from Təbriz | xettat |
| fl | chronicle | The Mirzə's Chronicle | xettat |
| fl | astrologer | The Münəccim's Warning | ulduz |
| fl | novruz | Novruz Bayramı | novruz |
| fl | wedding | A Wedding in the House | carpet |
| fl | hunt | The Great Hunt | carpet |
| fl | indian | Merchants from Multan | multan |
| fl | carpet | The Carpet for the Shrine | xalca |
| fl | locust | Locusts | sarancha |
| fl | hakim | The Physician | hekim |
| fl | kahriz | The Kəhriz-diggers | kehriz |
| fl | coin | Clipped Coins | monety |
| fl | armenians | The Petition of the Armenian Merchants | armenians |
| fl | students | The Tələbə Riot | telebe |
| fl | vaqif | Molla Pənah Vaqif | xettat |
| fl | qarabagat | The Horses of Qarabağ | qarabagat |
| fl | sheki_pal | The Masters of Şəbəkə | sebeke |
| fl | sheki_silk | The Silk of Şəki | ipek |
| fl | ateshgah | The Fire-Worshippers of Suraxanı | carpet |
| fl | baku_oil | The Wells of Balaxanı | neft |
| fl | quba_jews | The Settlement across the River | carpet |
| fl | quba_carpet | The Looms of Quba | xalca |
| fl | shirvan_new | Old Şamaxı and New | carpet |
| fl | ganja_nizami | The Tomb of Şeyx Nizami | carpet |
| fl | nax_salt | The Salt Mountain | duz |
| fl | nax_momine | Möminə Xatun | carpet |
| fl | eri_cath | The Catholicos at Üçkilsə | carpet |
| fl | tal_rice | The Rice of the Lowlands | carpet |
| fl | der_walls | The Walls of Dərbənd | carpet |
| fl | tab_bazaar | The Bazaar of Təbriz | carpet |
| fl | ard_shrine | The Shrine of Şeyx Səfi | carpet |
| fl | urm_nestor | The Christians of the Plain | carpet |
| fl | geo_press | The Printing House of Tiflis | carpet |
| fl | geo_silver | Whose Name on the Silver | monety |
| fl | geo_mouravi | The Mouravi's Keys | hall |
| fl | geo_watch | The Watch on the Alazani | pohod |
| fl | geo_cocoon | The Price of a Cocoon | ipek |
| fl | geo_granary | The Granaries of the Monasteries | hall |
| fl | geo_houses | Two Houses, One Wedding | hall |
| fl | ime_castle | The Keys of the Castle | hall |
| fl | ime_ransom | A Plate for the Captives | monety |
| fl | ime_road | The Road over the Mountains | pohod |
| fl | ime_feud | Blood between Neighbours | hall |
| fl | ime_seed | The Seed Corn | hall |
| fl | bak_fleet | What the Ships Are For | hall |
| fl | bak_salt | Salt before the Rain | hall |
| fl | bak_wreck | What the Sea Throws Up | hall |
| fl | bak_garden | The Pool in the Garden | hall |
| fl | shr_cloth | Three Cloths of Şamaxı | hall |
| fl | shr_hill | The Court in Summer | hall |
| fl | shr_rites | Beside Whom the Khan Stands | hall |
| fl | shr_wall | Goats among the Cannon | hall |
| fl | kar_wells | Everything but Water | hall |
| fl | kar_door | Masters with a Door | hall |
| fl | kar_robe | One Robe Too Few | hall |
| fl | kar_supper | Supper at the Khan's | hall |
| fl | gan_name | A Name for the Coin | hall |
| fl | gan_abbasi | An Abbasi Is an Abbasi | hall |
| fl | gan_dye | Red on the Scales | hall |
| fl | gan_ditch | The Master of the Ditch | hall |
| fl | shk_water | The Noise of the Water | hall |
| fl | shk_naibs | Five Accounts and a Basket | hall |
| fl | shk_goats | Silver under the Goats | hall |
| fl | shk_pane | The Window of Many Colours | hall |
| fl | shk_gun | A Gun in Rhyme | hall |
| fl | aul_pillar | The Pillar | hall |
| fl | aul_sack | A Large Sack | hall |
| fl | aul_tolls | One Flock, Two Tolls | hall |
| fl | aul_powder | Eleven Weddings | hall |
| fl | wat_guest | A Guest Who Stays | hall |
| fl | wat_gate | One Gate | hall |
| fl | wat_sabre | One Sabre Too Many | hall |
| fl | wat_bow | The Bow and the Gun | hall |
| fl | geo_sayat | Sayat-Nova | mugham |
| fl | dag_alim | The Alim from the Mountains | carpet |
| fl | dag_feud | Blood between the Clans | carpet |
| fl | kubachi | The Armourers of Kubaçı | kubaci |
| fl | steppe_lama | Winter on the Steppe | carpet |
| fl | caspian_ship | A Ship from Həştərxan | gemi |
| fl | vidadi_geo | Molla Vəli Vidadi | carpet |
| fl | vidadi_vaqif | A Letter in Verse | xettat |
| fl | meliks | The Five Meliks | meliks |
| fl | mirza_camal | Mirzə Camal Cavanşir | xettat |
| fl | zakir | The Satires of Zakir | xettat |
| fl | vazeh | The Calligraphy Teacher of Gəncə | xettat |
| fl | bakikhanov | Abbasqulu ağa | carpet |
| fl | tuti | Tuti Bikə | carpet |
| fl | dunbuli | Əbdürrəzzaq bəy Dünbüli | carpet |
| fl | besiki | Besiki | carpet |
| fl | mastura | Mastura of Ardalan | carpet |
| fl | griboyedov | The Vazir-Muxtar on the Road | carpet |
| fl | griboyedov_qaj | The Mob at the Russian Embassy | carpet |
| fl | nizam | The New Order of Abbas Mirza | carpet |
| fl | qajar_paint | The Painters of the Shah | carpet |
| fl | vakil | The Vəkil's City | carpet |
| fl | erivan_mirrors | The Hall of Mirrors | carpet |
| fl | cavad_ford | The Bridge of Boats | carpet |
| fl | fit | The Rock of Fit | carpet |
| fl | lahic | The Coppersmiths of Lahıc | lahic |
| fl | talish_timber | The Oaks of Talış | carpet |
| fl | maragha_obs | The Hill of the Observatory | ulduz |
| fl | soltaniyya | The Dome of Olcaytu | carpet |
| fl | qarakilse | The Black Church | carpet |
| fl | qaradag_copper | The Mines of Qaradağ | carpet |
| fl | shaqaqi | The Horsemen of the Şəqaqi | carpet |
| fl | gilan_silk | The Consul at Ənzəli | ipek |
| fl | jar_raid | The Road to Kakheti | carpet |
| fl | shamkhal_pension | The Tsar's Salary | maas |
| fl | atalyk | The Atalıq | carpet |
| fl | slave_ports | The Ships from Trabzon | carpet |
| fl | khurul | The Great Xurul | carpet |
| fl | lezgi_hire | Swords from across the Mountain | carpet |
| fl | agabeyim | Ağabəyim ağa | carpet |
| fl | avar_match | A Bride from Xunzax | carpet |
| fl | kalbali | A Summons from the Shah | carpet |
| fl | mirmustafa | Between the Shah and the Tsar | carpet |
| fl | solomon_slaves | The Council of the Church | carpet |
| fl | gelersen | Gələrsən-Görərsən | carpet |
| fl | fatali_union | A Council of Khans | carpet |
| fl | madder | The Red Root | boya |
| fl | saffron | The Saffron of Abşeron | multan |
| fl | tab_walls | After the Earthquake | carpet |
| fl | pasture_kal | Ploughs on the Pasture | carpet |
| fl | mehk_khel | The Council of the Land | carpet |
| fl | qurban | Qurban Bayramı | qurban |
| fl | zorxana | The Pəhləvan | zorxana |
| fl | qacaq | Qaçaqs on the Pass | qacaq |
| fl | rainprayer | The Prayer for Rain | carpet |
| fl | inoculation | The Çiçək Woman | hekim |
| fl | comet | The Star with a Tail | ulduz |
| fl | cholera | The Sickness from India | hekim |
| fl | mother | The Voice behind the Curtain | carpet |

## Scenes of the court (src/culture.js)

| kind | id | title | picture |
|---|---|---|---|
| cult | satire | A Verse Against the Ruler | xettat |
| cult | debt | The Singer's Debts | carpet |
| cult | fog | The Eclipse | ulduz |
| cult | hour | The Unlucky Hour | ulduz |
| cult | quarrel | Two Truths | carpet |
| cult | heal | A Quarrel of Clans | carpet |
| cult | margin | A Note in the Margin | xettat |
| cult | paper | No Paper | xettat |
| cult | likeness | A Little Too Like | carpet |
| cult | pupil | The Pupil | carpet |
| cult | rival | Two Masters, One Cushion | carpet |

## News

| kind | id | title | picture |
|---|---|---|---|
| news | A Work Is Finished | A Work Is Finished | carpet |
| news | An Empty Seat | An Empty Seat | carpet |
| news | Sermons Against the Court | Sermons Against the Court | carpet |
| news | The Shutters Are Down | The Shutters Are Down | carpet |
| news | The Guilds Down Tools | The Guilds Down Tools | carpet |
| news | The Horsemen Stay at Home | The Horsemen Stay at Home | carpet |
| news | Petitions Go Abroad | Petitions Go Abroad | carpet |
| news | A Caravan Plundered | A Caravan Plundered | qacaq |
| news | The Caravan Returns | The Caravan Returns | multan |
| news | Death of the Vazir-Muxtar | Death of the Vazir-Muxtar | carpet |
| news | A Coronation | A Coronation | carpet |
| news | A Lesser Title | A Lesser Title | carpet |
| news | A Beylerbey Breaks Away | A Beylerbey Breaks Away | carpet |
| news | A Claimant | A Claimant | carpet |
| news | The Roads Are Shut | The Roads Are Shut | carpet |
| news | A New Ruler | A New Ruler | carpet |
| news | War! | War! | carpet |
| news | New Knowledge | New Knowledge | carpet |
| news | Betrayal! | Betrayal! | carpet |
| news | Our Oath Is Ended | Our Oath Is Ended | carpet |
| news | A Vassal Has Left Us | A Vassal Has Left Us | carpet |
| news | A Bountiful Harvest | A Bountiful Harvest | carpet |
| news | Plague | Plague | hekim |
| news | A Rich Caravan | A Rich Caravan | multan |
| news | Earthquake | Earthquake | carpet |
| news | A Wandering Scholar | A Wandering Scholar | xettat |
| news | Raiders | Raiders | carpet |
| news | Blood Feud | Blood Feud | carpet |

## Other windows of the queue, and those opened by the player

| kind | id | title | picture |
|---|---|---|---|
| window | battle | Victory or Defeat: the report of a battle | carpet |
| window | losses | Several towns fell at once | carpet |
| window | majlis | An evening at court: the feast and its scenes | carpet |
| window | caravans | Caravans: sending one | multan |
| window | begin | The first window of a reign | carpet |
| window | arrive | A master comes to the court | carpet |
| window | invite | An invitation from a neighbour | carpet |
| window | beysucc | The beylerbey is dead | carpet |
| window | beydemand | The beylerbey makes demands | carpet |
| window | spy | A spy at our court | carpet |
| window | ransom | Our man is taken | carpet |
| window | call | A call to arms | carpet |
| window | envoy | An envoy asks for the road, a marriage, an alliance or a loan | carpet |
| window | crisis | A disputed succession | carpet |
| window | skill | A commander has grown in renown | carpet |
| window | capital | Our capital is lost | carpet |
| window | peace | An envoy sues for peace | waits for dogovor |
| window | demand | A neighbour demands submission | carpet |
| window | offer | A proposal of trade | carpet |
| window | gates | A town opens its gates | carpet |
| window | end | The end of the reign | carpet |
| window | quest | A deed for the Chronicle | carpet |
