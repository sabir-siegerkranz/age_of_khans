# Portraits: quality rounds

Test trio for rounds 0–4 (`tools/portraits/rounds.py`): **A** an old lean Daghestani nutsal, **B** a heavy middle-aged Persianate khan, **C** a young Georgian prince. From round 5 on the rounds were run on rulers from the real cast (`cast.py`). Every round: render, look at full size and at card size (74×90), write down the three worst things, fix them.

Sheets of each round are in this folder (`round-*.jpg`).

## Setup notes

- Archive pipeline (`five.py lo 4`) ran unchanged under Blender 5.0.1 as a Python module and reproduced face 4; only the paths had to be changed.
- The MakeHuman skin textures are no longer on GitHub (`makehuman-assets` returns 404). They were taken from the official CC0 pack `makehuman_system_assets_cc0.zip` on files.makehumancommunity.org.
- Cycles on the M1 GPU (Metal) works from the `bpy` module but was much slower than the CPU here: 314 s for one 600×750 frame against 60–110 s on 4 CPU threads (8 GB of shared memory, first-run kernel compilation). All renders are on the CPU, 4 threads, `nice -n 15`, one process at a time.

## Round 0 — first run of the new builder (A only)

New in the third generation: photo skin textures from the MakeHuman pack tinted to the person's tone (young / middle / old mixed by age), head turn and tilt separate from the camera angle, hats fitted to the measured head, Principled Hair shading.

Worst: 1) the highland hat was twice too wide and had a knob of hair on top; 2) the painterly filter broke the face into blots; 3) skin orange.
Changed: hat profile and hair length; the filter now gets the face position from the camera and leaves it alone; skin saturation down.

## Round 1

Worst: 1) A's cheeks were faceted planes — the "wooden" look; 2) B's beard ended in a hard line on the cheek; 3) C's hair was a helmet and the moustache looked glued on.
Changed: the large forms are now smoothed on a coarse mesh level before the final subdivision (smoothing the dense mesh did nothing at the scale of a cheek), eyes, nose, lips and ears are excluded; beard density and hair thickness fall off over 4 cm at the edge; hair flows back from a parting.

## Round 2

Worst: 1) C read as a woman with a false moustache, eyes diverging, lower eyelid torn away from the eyeball; 2) moustaches hung over the mouth; 3) A's temple hair stuck out sideways.
Changed: the eyelid zone is fully excluded from smoothing; eyeballs turn about the true centre of the sphere; moustache is rooted on the lip and grows sideways, short in the middle and long at the ends; temple hair lies flat; C got a jaw, heavier brows, stubble and a fur cap.

## Round 3 (first at 600×750)

Worst: 1) mouths hung open (B, C) — the MakeHuman expression units for the mouth corners part the lips and there are no teeth; 2) sleepy half-closed eyes; 3) the filter left posterised patches on C's cheek.
Changed: expressions rebuilt from brow units, the `mouth-angles` shape morphs and lip compression — no unit that opens the mouth; lid closure cut to a third; the protected zone of the filter widened to the whole face.

## Round 4

Worst: 1) C's skin still a little uniform, neck long; 2) B's brows were a sharp painted strip; 3) A's skin too orange in the light.
Changed: second, finer layer of tone variation; saturation of skin down again (0.74); collars raised.
State: three men who cannot be confused with one another at card size.

## Round 5 — the three layers, eight rulers from the cast

From here every man is produced by `people.spec()`: base face of his people, personal features, age, build, beard, expression, role costume. Rendered: Panah Ali, Amir Aslan (helmet and mail), Teimuraz II, Muhammad Nutsal, Donduk-Dashi, the Russian governor, the pasha, Ibrahim Khalil.

Worst: 1) the Russian governor — a flat grey mane instead of a wig, orange brows; 2) mail rendered as white noise; the jewelled aigrette sank into the wool of the papakha; 3) the pasha's tall cap read as a cook's hat; upturned moustache stuck out as a straight rod.
Changed: mail darkened and made finer; the aigrette is placed outside the wool or the turban wrap; kavuk profile; moustache ends curl instead of pointing sideways; brows of fair men darkened.

## Round 6

Re-render of the five affected. Worst: 1) wig still wrong (too wide and heavy); 2) one side of Ibrahim Khalil's moustache floated off the lip; 3) the same worried, inner-raised brows on most faces — the brow hair was drawn from a fixed curve and ignored the expression.
Also from the coordinator's review of the first eight: men over fifty had young skin over a grey beard; nearly everyone was turned the same way on a similar ground; the game crops a circle round the face.
Changed: the brow curve now depends on the expression (firm — level and low, fierce — drawn down to the nose, proud — high with a raised outer end, sly — one brow up, tired and pious — inner end up); rulers are mostly firm or proud; from 42 years on: eye bags, heavier upper lids, deeper nasolabial fold, thinner cheeks, older skin texture, all as soft folds; the turn alternates left/right through the cast, light side and ground tone vary (16 grounds × brightness); the eye line is kept at 42–55% of the height and a tall hat may leave the frame; the governor got a powdered wig with rolled side curls and a queue.

## Round 7

Six re-rendered (Panah Ali, Ibrahim Khalil, Teimuraz, the old utsmi of Kaitag, governor, pasha). Worst: 1) the governor came out bald — the short wig hair grew into the skull; 2) the pasha's cap hid its own wrap; 3) nothing else worth a third place: brows and ageing now read correctly at card size.
Changed: wig hair is combed back over the skull; kavuk narrowed so the white wrap sits outside it.
After this round the mass render was started (rulers, then pool, then successors); the eighth round is the review of the full sheets below.

## Round 8 — review of all sheets

All 211 pictures were looked at on the sheets in this folder (`rulers-a/b/c`, `pool-*`, `successors*`).

Worst: 1) red-haired men had orange brows and moustaches; Russian wigs were a wide thin bob with the scalp showing; 2) Georgian long hair hung as a flat curtain with a straight lower edge (Otia Dadiani, Alexander V), and a boy and some bareheaded men came out bald because short hair grew into the skull; 3) four Persian courtiers in a row wore the same green wrap, and one Georgian had a skullcap under his hair.
Changed: red hair darkened and the brows of fair and red men drawn darker than the hair; the wig is now a close combed cap with side rolls and a queue; long hair has uneven length and more wave; short hair grows outward from the skull; hand corrections for single people go into `POOL_FIX` in `cast.py`. Re-rendered: Otia Dadiani, Alexander V, Muhammad Khan of Kumukh, the governor, all Russians, four of the Turkic pool, two Persians, one Georgian, one boy.
Also on the coordinator's request during this round: 11 boys of about twelve were added (`c_<people>_<n>`), the pool was given six personal features per man instead of four so that men of one court differ more, and the soldier busts were dropped.

## What is still weak

- Cloth folds are sculpted, not simulated; at 300×375 only collar and shoulders are in the frame, so this was left.
- Hands and attributes (pen case, beads, dagger) are outside the frame.
- Long loose hair (west Georgian princes) is the least convincing part: it reads as straight heavy hair, not as the waved hair of the period portraits.
- Mouths: three or four men of the pool keep slightly parted lips (for example `p_dg_08`, `r_kal_2`).
- Likeness to the historical pictures is in type, beard, headgear and colours, not in exact features: see `compare.jpg`.

# Court scenes: quality rounds

Ten scenes, `src/img/court_<style>.jpg`, 1100×400, built by `tools/portraits/scenes.py` from the same people as the portraits (the ruler of a typical state of the style plus four or five men of his people from the pool). All figures stand in one Blender scene with the room, so light and shadows are real. Figures are built at a lower level of detail (30% of the hair, one subdivision level less).

Layout rule from the game: the left 45% is under a gradient and text, the right 25% partly under tabs, so the ruler sits at about 63% of the width, his group between 45% and 80%, and the left holds only architecture and the light source.

## Scene round 1 — figures and a first tent

New: whole figures. Arms and hands are in the picture (hands are part of the skin), coat and robe go down to the waist, below it a cross-legged lap, a seated skirt for a chair or throne, or a skirt to the floor.
Worst: 1) no arms — shoulders ended in cut ovals and pieces of forearms lay on the floor. Cause: the arm-lowering step also rotated the hips and legs, and 80° of lowering swung the arms through the body (the MakeHuman rest pose already holds them 50° down); 2) the waist sash was a loose hoop, the lap a bell; 3) evenly lit like a shop window, the striped tent louder than the people.
Changed: arm rotation limited to arm vertices; seated men hold their arms 24° lower than the rest pose, which puts the hands on the knees; lap widened at the knees and flattened; sash tightened.

## Scene round 2 — light and arrangement (nomad, then all ten as drafts)

Changed after the coordinator's review of the first draft: one warm low light from the left (tent opening, window or hearth) with a narrow spread, 5% cool fill, almost no ambient light, strong vignette; walls and wall hangings darkened to 35–55% so that faces and the ruler's robe are the brightest things; the ruler sits on a low takht or cushion and is 10–15% larger; four men in a loose arc turned towards him at different distances; weapons lie on the carpet or lean on the wall; the view out of the tent is an evening haze with tents and horses, blurred.
Worst after this round: 1) windows and hearths burned out to white rectangles; 2) the Persian mirror panels were flat grey, the Georgian cross was in the dark, the Russian wall map unreadable; 3) the pasha's white robe overexposed.

## Scene round 3 — all ten at full size

Changed: emission of windows and fires cut to a third and tinted; Persian wall: painted blue-and-gold panels with mirror insets; cross moved over the throne; the map lit; the pasha's light lowered.

## Scene round 4

Worst: 1) windows were still white sheets; 2) Russian officers in floor-length robes looked like monks, all in the same wig; 3) the Ottoman tile band ran across the window arches, the highland hearth was a glowing box.
Changed: windows show a hazy view at low brightness; Russians wear a coat to the knee, breeches and boots, two of the officers have their own hair or a hat; band moved above the windows; hearth is a dark opening with a small fire.

## Scene round 5 — one scene for each realm

`realms.py` gives each of the 40 playable realms its own scene (`court_<faction>.jpg`): the court style of the realm, its own ruler (the same build data as his portrait `r_<faction>`), three to six men of his people chosen from the pool, one of five seated or four standing arrangements, a hanging in the colour of the realm, and in about a third of the halls the light from the right.
The ten campaign realms have a detail of their own: Karabakh — saddle and tack beside the falcon; Quba — the boy Fatali beside his father; Sheki — bales of silk under the shebeke; Shirvan — silk merchants with their bales; Ganja — a sword of honour on a cushion and light from the right; Kartli-Kakheti — Erekle standing at the king's right hand; Qajars — a tent with a Turkmen carpet instead of a palace; Erivan — a window on Ararat; Talysh — green forest light; Urmia — an Afshar helmet on a stand and weapons on the wall.
Also changed for all scenes: a soft warm light on the faces from the viewer's side (9% of the key) and a slightly stronger fill, so that no face is lost in shadow.

## Scene round 6 — review of the realm scenes

Worst: 1) the first version of the realm hanging was a pale panel that flickered against the wall arches in the Persian hall; 2) the silk bales of Sheki and Shirvan were hidden behind the men; 3) a fault in the data: an override marked "replace" was consumed on first use, so when the cast was built a second time in one process a ruler's own hat or dress was merged into a generated one (Tabriz failed outright, others would have differed from their portraits).
Changed: the hanging is a dark banner in the realm colour with a gold border and lozenge, set clear of the wall; bales moved in front; overrides are no longer consumed and the cast is built once per process (checked: two builds give identical hats and dress for all 211 people). All 40 realm scenes and the 10 style scenes were rendered again after this. The portraits were not affected: each was rendered in its own process from a first build.

Sheets: `courts-styles-1/2.jpg`, `courts-realms-1/2.jpg`.

## What is still weak in the scenes

- The figures are built from robe volumes below the waist; seated men read well, standing men are stiff and all hold their hands the same way.
- Faces are about 40 px high: the likeness to the portrait is carried by beard, hat and robe colours more than by features.
- Rooms are simple: flat walls with ornament, few props. Carpets, hangings and tiles are generated ornament, not copies of real pieces.
- Realms of one style share the room; they differ by ruler, men, arrangement, hanging and, for the campaigns, one detail.
- The painterly pass softens the picture; at 1100 px some edges (hat rims, hands) are slightly smeared.

## Last corrections (after the coordinator's review of the unchecked tail)

- Wig: the smooth "plaster cap" is now only an underlay; 36 000 short strands are combed back over it from the forehead, the side curls carry strands wound round them, the queue has a black bow. In the court scenes the wig keeps its strands although the figures are otherwise thinned. Re-rendered: `r_rus`, `p_ru_01`, `p_ru_02`, `p_ru_03`, `p_ru_09` (sheet `fix-ru.jpg`).
- Erekle II: the gold coils that stood off the hat are replaced by four flat gold bands lying on a dark cap.
- Yurt: the roof poles end above and behind the heads (`court_steppe`, `court_nog`, `court_kal`).
- Russian study: the governor sits behind the desk on a chair with a visible back, the desk top cuts him at the waist, papers lie in front of him; the wall map was hidden behind its own frame board and is now in front of it, with coast, rivers and towns.
