# Слова окон против правил, 01.01.2027

Проверил `tester`. Ветки: `work/ui41` на 3d74359; `work/2-ui-osada` на e952bae, потом перечитал новое до 0953d9e. Сравнение с a115ca3.

Как проверял: чтение правил в `src/` и короткие вызовы правил в node за Карабах. Игру в Chrome не открывал: как строки стоят на экране, здесь не сказано. Рассказы о прошлом держав (`chron.js`, `menu.js`) по правилам не проверяются, в таблицу не вошли.

**Хуже всего.** Письмо об опасности говорит «…can come in time if you send them, and that is enough», игрок посылает, а город падает. Осада Şuşa, у врага 1200 человек, наших две армии по 1000: приказ обеим, сезон закончен, город потерян 20 раз из 20. Слитые заранее в одну, те же армии снимают осаду 60 раз из 60.

## work/2-ui-osada, хозяин dev-ui-2

| Строка | Файл | Правда? | Как проверил |
|---|---|---|---|
| «…, and that is enough» | top.js, `dangerWords` | **Неправда**, если армий несколько и ни одна не сильнее врага | `threats` складывает силы всех, а `resolveProvince` даёт бой каждой подошедшей отдельно. Две по 1000 против 1200: 0 из 20 за полный ход, две по 1200: 20 из 20 |
| то же, одна армия | там же | **Не всегда**: довольно любого перевеса | Şuşa, перевес 1,02 и 1,05: осада снята 0 из 100; 1,10: 37 из 100; 1,20: 100 из 100 |
| «can come in time if you send him / them» | top.js | Правда | `reach` этого сезона; приказ исполняется до хода врага (`autoMove` раньше `aiTurn`) |
| «is already on the way and will come in time» | top.js, 0953d9e | Правда, если дорогу не закроет чужое войско | `walkPath` останавливает у врага на пути, `reach` этого не считает |
| «would come a season too late» | top.js | Не всегда | при угрозе приступа враг иногда ждёт (`stormMind` = 1), тогда следующий сезон ещё годится |
| «Hunger will open X this season» | top.js | Правда, если осаду не снимут | `siegeNeed − t ≤ 1` |
| «They will stay behind the walls: we lay siege» | orders.js:51 | **Неправда, когда места не видно** | прогноз не видит войска внутри и всегда отвечает «осада». İlisu, внутри 20 отрядов, у нас 8: окно обещает осаду, на деле они выходят в поле. Рядом стоит «We do not see the place» |
| то же и кнопка «Lay siege» | orders.js:51 | **Неправда, когда город уже осадил союзник** | `resolveProvince` выходит: «someone else already besieges». Осада осталась его, и город возьмёт он (`capture(p, sf)`) |
| «Hunger opens the gates in N seasons or sooner» | orders.js:51 | Правда для своей осады. Не всегда: счёт от прихода, а не от приказа, если идти больше сезона; защитник выучит бастионы (+1) | Gəncə: обещано 6, открыла через 6 |
| «If we storm», потери и слово ниже | orders.js:51 | Правда | прогноз считает приступ с `assault: true` |
| «The town is lost. X is now held by…» | events.js | Правда | берёт хозяина города на конец сезона |
| «N of ours against M of theirs» | events.js | Правда | в это окно идут только бои, где защищался один гарнизон |
| «They had only the town watch on their walls» | events.js | Не всегда | окно берёт и города без стен (`fort` = 0) |
| «An army standing there… think again» | events.js, 0953d9e | Правда | войско в городе входит в `defStr`. Прежнее «within reach» было неправдой, исправлено |
| Война: «War at once», −40, перемирие −10 и −8 со всеми | diplo.js, `stateAsk` | Правда | `doDiplo('war')`, `declareWar` |
| Ультиматум: до 600 золота, +5, −25, два года перемирия | diplo.js | Правда | `treat('ultim')` |
| Вассал: −15%, +15, «their wars will be ours» | diplo.js | Правда | `vassalSet`, `declareWar` |
| «Renounce…»: −40, при войне −80 | diplo.js | Правда, но **молчит**: при войне ещё кончается торговля с ними | `declareWar` удаляет `G.trade`; в вопросе о войне эта строка есть, здесь нет |
| «They are too weak to march on us now» | diplo.js | Правда на этот сезон | то же условие 0,8 силы |
| Продажа: 80% цены, +10 | diplo.js | Правда | `treat('sell')` |
| «They will not ask again for two years» (заём) | diplo.js:86 | Не всегда | спросят раньше, если отношения выросли на 15 (`refused`, `NAY_REL`) |
| «You may shine there and raise our prestige and culture, or not» | court.js:54 | **Молчит о потере**: не блеснул — минус 1 престиж | `FV.pres(ok ? 5 : -1)`; в новости «a guest among guests» потери тоже нет |
| «Ə… may learn something» (наследник) | court.js:55 | Не всегда | при Cunning 9 и выше не выучит ничего |
| «Without guests the evening warms our own courtiers and our name» | court.js:37 | Не всегда | плохой вечер: −3 верности и −5 престижа (`majEnd`) |
| «those who enjoyed it are easier to talk to» | saves.js:27 | Правда два сезона | `majdip`, +15 только после удачного вечера |
| Проценты тайного дела у придворного | court.js:16 | Правда | та же `missionChance`, по которой бросают кость |
| «+N% to the strength of the whole army», «Under sixteen…», «Never above 10» | army.js | Правда | `cst`, `aStr` |

## work/ui41, хозяин dev-ui

| Строка | Файл | Правда? | Как проверил |
|---|---|---|---|
| «knowledge: +2.6 a season» у кнопки Raise, и «+4.5» | town.js, `raiseOf` | **Неправда**: это всё знание школы, а не прибавка | `knowParts` за Карабах: вторая ступень даёт +1,4, третья +1,9 |
| «…fields, bazaars, mosques, workshops and walls» | hud.js:20 | **Неправда за Грузию**: там строят церкви. И в списке нет школ, казарм и пристаней, а план `bal` строит и их | `FAITH_NAMES.ch`; 12 из 15 городов Грузии христианские |
| «whatever the town lacks most» | hud.js:20 | Правда | берут самую низкую ступень |
| «one building in each idle town» | hud.js:20 | Не всегда: не в землях бейлербея, не в осаде, не без золота и места. В книге это сказано точнее: «ruled directly» | `autoBuild` |
| «They always leave us N» | hud.js:20, lands.js:20 | Правда | 5000 золота, порог 500: осталось 4010, ниже порога `autoBuild` не идёт |
| «They may spend now N» | hud.js:20 | Правда | казна минус порог |
| «Whatever comes in above N gold will go into building every season» | hud.js:20 | Не всегда | одна постройка на город за раз; лишнее копится |
| «N towns wait for gold above the N we keep» | lands.js, `naibWait` | Не всегда: при «villages: yes» ждать могут больше городов | сначала наибы платят за деревни, `naibWait` этого не вычитает |
| «Nothing is spent without your word» | lands.js | Правда | без плана и деревень `autoBuild` выходит |
| «Rebuild N burnt, сумма» | lands.js:20, :107 | Не всегда: кнопка живая уже с 50 золота, а отстроит на сколько хватит | `A.bulk('burnt')`; после нажатия честно пишет «2 of 6 rebuilt» |
| «No one is free to govern» | lands.js, hud.js | Не всегда: свободный есть, но от него городу нет пользы | `bestGovernor` берёт только при пользе больше нуля |
| «its place becomes free», «frees a place» | works.js, lands.js | Не всегда: если город обезлюдел и домов больше, чем мест, место не появится | `slots`, `freeSlots` |
| «N gold is recovered» | works.js, lands.js | Правда | `demolishRefund`, та же функция |
| «unlocks elite cavalry» (Pastures) | town.js, `gainOf` | Не всегда: азербайджанским, иранским и курдским дворам нужна ещё наука `guard` | `ROSTER`, `UNITS` |
| «better troops, more recruits» (Raise казарм) | town.js | Набор — правда. Войска не всегда: вторая ступень сама ничего не открывает, нужна наука; степи и черкесам не даёт никогда | `ROSTER`, `recMax` |
| «a larger garrison, longer sieges» | town.js | Правда | стены 0–3: 2, 4, 6, 8 сезонов; гарнизон 2, 3, 4, 6 |
| «the nobles will be pleased» | town.js | Правда | `estBuilt`: Карабах 1, 4, 6. Скидка на конницу второй раз не растёт |
| «better taxes, more knowledge and order» | town.js | Правда; порядок только в столице | `capCourt`, `orderParts` |
| торговля, деревни, порядок, море | town.js | Правда | `provIncome`, `orderParts` |
| «one more place for a protégé» | town.js | Правда, пока мест меньше семи | `cultSlots` |
| «The next place needs Nk, above the ceiling: build irrigation» | core.js:59 | Не всегда: при полном орошении строить нечего | `popCapParts`: потолок поднимают ещё базар, пристань, мастерские, деревни |
| «under siege, falls in N» | map.js | Не всегда: приступ раньше, помощь снимет | `siegeNeed − t`; единицы нет, «falls in 3» чего? |

## Одно и то же названо по-разному

1. **Срок осады, пять видов.** «Hunger opens the gates in N seasons or sooner» (окно приказа); «season 2 of 6» (город, книга, армия); «falls in 4» (карта); «Holds a siege, 6 seasons» (город); «4 seasons more and the gates open» (новости). На карте остаток, в городе счёт от начала: «2 of 6» и «falls in 4» об одном городе сразу.
2. **Приступ.** На листке «Storm», у армии «Assault», хотя подсказка той же кнопки говорит «Storm the walls».
3. **Məclis.** Заголовок окна берёт имя двора: у грузин Supra, у иранцев Majles. Строки court.js:37 и saves.js:27 всем пишут «məclis».
4. **Порог наибов.** В ui41 «They always leave us», в 2-ui-osada lands.js ещё «never touch the reserve». При слиянии взять слова ui41.

## Продакту

Совет «enough» словами до конца не исправить: либо `threats` считает бои по одному, как игра, либо подошедшие в один сезон армии бьются вместе. Это `move.js` и `sim.js`.
