# Side-by-side sheet: our renders next to public-domain portraits (docs/portraits/compare.jpg).
# The reference pictures are only looked at here; none of them goes into the game.
import os
from PIL import Image, ImageDraw
from mh import WS
from render import DOCS

PAIRS = [  # reference file prefix, crop box as fractions (x0, y0, x1, y1), our id, caption
    ('ref05', (.2, .0, .8, .6), 'r_geo', 'Teimuraz II — Antropov, c.1761'),
    ('ref04', (.2, .0, .8, .55), 'r_geo_2', 'Erekle II — unknown, late 1700s'),
    ('ref01', (.2, .25, .7, .75), 'r_znd', 'Karim Khan Zand — Muhammad Sadiq'),
    ('ref06', (.3, .02, .7, .36), 'r_qaj', 'Qajar noble (M. Hasan Khan) — unknown'),
    ('ref02', (.25, .05, .75, .42), 'r_qaj_2', 'Agha Mohammad Khan — Qajar school, 1795'),
    ('ref03', (.25, .0, .75, .26), 'r_qaj_3', "Fath-Ali Shah — Mihr 'Ali, 1809"),
    ('ref09', (.28, .12, .72, .38), 'r_eri_4', 'Huseyn Qoli Khan Sardar — M. G. Iravani'),
    ('ref10', (.2, .0, .75, .5), 'r_ott', 'Ottoman dignitary — Liotard, c.1741'),
    ('ref07', (.25, .1, .75, .55), 'r_kar', 'Rembrandt, Man in Oriental Costume, 1632 (for light and paint)'),
]
if __name__ == '__main__':
    w, h, g = 240, 300, 8; rows = [p for p in PAIRS if os.path.exists(os.path.join(WS, 'out', p[2] + '.jpg'))]; cols = 3
    S = Image.new('RGB', (cols * (2 * w + 3 * g), ((len(rows) + cols - 1) // cols) * (h + 26 + g) + g), (24, 19, 16)); d = ImageDraw.Draw(S)
    for i, (ref, box, pid, cap) in enumerate(rows):
        f = [x for x in os.listdir(os.path.join(WS, 'refs')) if x.startswith(ref)][0]; im = Image.open(os.path.join(WS, 'refs', f)).convert('RGB'); W, H = im.size
        im = im.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H))); s = max(w / im.size[0], h / im.size[1]); im = im.resize((int(im.size[0] * s) + 1, int(im.size[1] * s) + 1), Image.LANCZOS)
        im = im.crop(((im.size[0] - w) // 2, 0, (im.size[0] - w) // 2 + w, h)); x = g + (i % cols) * (2 * w + 3 * g); y = g + (i // cols) * (h + 26 + g)
        S.paste(im, (x, y)); S.paste(Image.open(os.path.join(WS, 'out', pid + '.jpg')).resize((w, h), Image.LANCZOS), (x + w + g, y)); d.text((x + 2, y + h + 4), cap + '   |   ours: ' + pid, fill=(200, 180, 140))
    S.save(os.path.join(DOCS, 'compare.jpg'), quality=88); print(len(rows), 'pairs')
