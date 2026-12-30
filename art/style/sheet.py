"""Лист вариантов: python3 sheet.py выход.jpg ширина_клетки колонок "подпись=картинка" ..."""
import sys, os; from PIL import Image, ImageDraw, ImageFont
out, w, cols = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); it = [a.split('=', 1) for a in sys.argv[4:]]; g = 14; cap = 36
ims = [Image.open(p).convert('RGB') for _, p in it]; ims = [i.resize((w, round(i.height*w/i.width)), Image.LANCZOS) for i in ims]; rows = [ims[i:i+cols] for i in range(0, len(ims), cols)]
H = sum(max(i.height for i in r)+cap+g for r in rows)+g; S = Image.new('RGB', (cols*(w+g)+g, H), (24, 19, 16)); d = ImageDraw.Draw(S); F = ImageFont.truetype(os.path.dirname(os.path.abspath(__file__))+'/fonts/Alegreya.ttf', 23); y = g; n = 0
for r in rows:
    for k, i in enumerate(r): x = g+k*(w+g); d.text((x+3, y+2), it[n][0], font=F, fill=(232, 210, 160)); S.paste(i, (x, y+cap)); n += 1
    y += max(i.height for i in r)+cap+g
S.save(out, quality=88); print(out, S.size, os.path.getsize(out)//1024, 'KB')
