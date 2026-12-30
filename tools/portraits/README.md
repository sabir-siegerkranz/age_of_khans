# Portraits: MakeHuman + Blender

Finished pictures live in `src/img/por/` (300×375 JPEG, about 16 KB each) with `manifest.json`, and the ten court scenes in `src/img/court_<style>.jpg`. Nothing is rendered in the game. This folder holds the scripts that made them.

## Setup (once)

Everything goes into a workspace folder outside the repository; its path is given in `KHAN_WS`.

    export KHAN_WS=/path/to/portraits-ws
    mkdir -p $KHAN_WS/mhdl/sys && cd $KHAN_WS
    uv venv --python 3.11 venv
    VIRTUAL_ENV=$KHAN_WS/venv uv pip install bpy pillow numpy scipy        # Blender 5.0 as a Python module
    curl -L -o mhdl/mh.tar.gz https://codeload.github.com/makehumancommunity/makehuman/tar.gz/refs/heads/master
    mkdir mh && tar -xzf mhdl/mh.tar.gz -C mh --strip-components=1          # base mesh, morph targets, eyes
    curl -L -o mhdl/sysassets.zip https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip
    unzip -q mhdl/sysassets.zip 'skins/*male*' 'eyes/*' -x 'skins/*female*' -d mhdl/sys     # CC0 skin and eye textures

## Rerun

    cd tools/portraits
    $KHAN_WS/venv/bin/python render.py                 # every person that has no file yet (rulers first)
    $KHAN_WS/venv/bin/python render.py --force r_kar   # redo one
    $KHAN_WS/venv/bin/python render.py p_dg_           # a whole group: an id prefix ending in "_"
    $KHAN_WS/venv/bin/python render.py --sheet all     # contact sheet into docs/portraits/all.jpg
    $KHAN_WS/venv/bin/python rounds.py r9 lo           # the three test men of the quality rounds
    $KHAN_WS/venv/bin/python scenes.py all             # the ten court scenes, 1100x400 (add `lo` for half-size drafts)
    $KHAN_WS/venv/bin/python scenes.py nomad           # one scene
    $KHAN_WS/venv/bin/python scenes.py realms          # the 40 realm scenes that are missing (FORCE=1 to redo all)
    $KHAN_WS/venv/bin/python scenes.py kar             # one realm

One portrait takes 30–90 s on an M1 with 4 threads (longer when the machine is busy). Each person is a separate process run with `nice -n 15`; the driver never starts two at once. Masters (450×562) are kept in `$KHAN_WS/out/`.

## Files

| File | What it does |
|---|---|
| `mh.py` | reads the MakeHuman base mesh, morph targets and eyes |
| `khan.py` | builds one man: face relief and wrinkles, skin, eyes, beard, moustache, brows, hair, head turn, light, camera |
| `hats.py` | papakha (karakul), shaggy highland hat, turban, kulah, kavuk, fur-brimmed steppe and Kalmyk hats, skullcap, crown, tricorne, helmet with mail, jewelled aigrette |
| `dress.py` | shirt, robe, coat with sculpted folds; fur trim, brocade, burka, mail, cartridge rows, sash, star |
| `post.py` | dark painted ground, light painterly pass that leaves the face alone, card export |
| `people.py` | the three layers: `FACES` (45 base faces in 9 peoples), `spec()` (age, build, beard, expression, pose, light), `costume()` (role) |
| `cast.py` | who is drawn: `RULERS` (42), `HEIRS` (45 scripted successors and named characters), the pool (113), 11 boys |
| `render.py` | batch driver, manifest, contact sheets |
| `rounds.py` | the three test men used in the quality rounds |
| `scenes.py` | the ten court scenes (`src/img/court_<style>.jpg`): rooms, props, light, people from the cast as whole figures |
| `realms.py` | one scene per realm (`src/img/court_<faction>.jpg`): ruler, men, arrangement, realm colour, campaign details |
| `compare.py` | sheet of our renders next to public-domain portraits |
| `SOURCES.md` | for every ruler: whose image the likeness is based on, artist, link |

## How a person is put together

1. **Face.** `FACES[people][n]` is a set of MakeHuman morphs plus skin tones, eye and hair colours. For the Turkic khanates the six types are: Arab-like, lighter, steppe, Persian, broad Oghuz, Talysh.
2. **Person.** `spec(id, people, face, years, role, expr, ...)` adds: four personal features drawn from the id (so the same id always gives the same man), age (macro age, wrinkle depth, skin texture young→old, grey hair), weight and muscle, beard by custom of the people and role, one of the expressions, three asymmetry morphs, head turn, camera angle, side and softness of the light, colour of the ground.
3. **Role.** `costume()` picks hat and dress for ruler, general, scribe, mullah, merchant, agent, poet, chief, heir, courtier within each people.

A son is built with `base=<father's morphs>`: every feature of the father moved by up to ±25%, plus two of his own. Where the historical face belongs to the son (Fatali Khan, Solomon I) the father is derived from the son and made older.

To add a person, add a line to `RULERS`, `HEIRS` or raise a count in `POOL_N` in `cast.py`, then run `render.py`.

## Manifest

`src/img/por/manifest.json` is an array of `{id, people, face, age, role, expr, ruler, name}`.

- `r_<faction>` — ruler of 1748; `r_<faction>_2`, `_3`… — scripted successors in order of `CHAR_SCRIPT`; `g_<faction>_<n>` — scripted generals and Vagif; `p_<people>_<nn>` — the pool; `c_<people>_<n>` — boys of about twelve (`role: "child"`).
- `ruler` is the faction code for named people and `null` for the pool; `name` is as in `RULERS` / `CHAR_SCRIPT`.
- `expr` is one of firm, sly, merry, tired, proud, pious. Cruel and warlike men are drawn with a harder face and are listed as `firm`.
- `role: "mullah"` means the clergy of that people: an Orthodox priest for `ge` and `ru`, a lama for `st`.
- `age` is the apparent age drawn, not the age in 1748.
