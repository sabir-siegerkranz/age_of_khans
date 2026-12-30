# Мастерская людей и караванов

Установка, рецепты и частые поломки — в `../INSTRUMENTY.md`.

Нужен Python 3.13 и пакеты: `pip install bpy==5.3.1 numpy scipy pillow`. Папку игры (где лежит `src/`) передай переменной `GAME`.

```bash
export GAME=<путь к папке игры>
python3 lineup.py 1800 600 40                      # лист ролей → lineup.png
python3 karavan.py 1600 900 40 pan.png 1 pan       # караван целиком
python3 karavan.py 1600 900 40 blizko.png 1 camel  # вблизи
python3 karavan.py 1600 900 40 karta.png 0 map     # с высоты карты
python3 export_camel.py                            # camel.json для игры
python3 export_loads.py                            # vyuki/*.glb
python3 export_golova.py                           # golova/*.glb
python3 lica.py 1600 640 40                        # шесть человек вблизи → lica.png
```

Третье число — качество. Для пробы хватает 6–8 и 720 точек, это меньше минуты.

| Файл | Что внутри |
|---|---|
| `lib.py` | `man`, `rider`, `walker`, `stander`, `camel`; лица `FACES`, кожа `SKIN`, волосы `HAIR`, масти `CAMEL_TONE`; `close_holes` зашивает ткань под снятыми газырями и поясом |
| `lineup.py` | восемь ролей: цвета, шапки, длина полы, позы. Роль меняется одной строкой |
| `karavan.py` | сцена: дорога, холмы, пыль, свет, камеры |
| `camel.py` | верблюд из готовой лошади |
| `camel.json` | верблюд в формате `host.json` |
| `golova/` | чалма и борода для игры, по две копии |
| `vyuki/` | сумки, ковры, сундуки, мешки |
| `riglib.py`, `geo.py`, `sdf.py`, `data/` | скелет, тело, лошадь, ткани |

## Люди двора, вблизи: `dvor/`

```bash
cd dvor
python3 ../../art/tex.py                             # один раз: ковёр, шебеке, роспись
python3 court.py show khan,ulema 1400 900 24 75 -1.4  # посмотреть двоих → c.png
python3 divan.py 1920 1080 52 divan.png               # весь зал, около получаса
```

`spec` в `court.py` — кто есть кто. Поменял позу или рост — удали `cache/<имя>.npz`: ткань посчитается заново за 2–4 минуты. `dvor.py` — скелет и позы, `garment.py` — крой и ткань.
