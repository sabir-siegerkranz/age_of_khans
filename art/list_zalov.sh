#!/bin/zsh
# Лист залов для свежего судьи, без подписей: zsh art/list_zalov.sh вых.jpg а.jpg б.jpg … (буквы A, B, C… по порядку)
o=${1:a}; shift
~/khanates-blender/bin/python - $o $@ <<'P'
import sys
from PIL import Image, ImageDraw, ImageFont
o, *F = sys.argv[1:]; W, H = 960, 540; n = len(F); r = (n + 1) // 2; S = Image.new('RGB', (W * 2 + 10, (H + 10) * r), (20, 18, 16)); d = ImageDraw.Draw(S); f = ImageFont.load_default(40)
for i, p in enumerate(F):
    im = Image.open(p).convert('RGB'); k = max(W / im.width, H / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); a, b = (im.width - W) // 2, (im.height - H) // 2; x, y = i % 2 * (W + 10), i // 2 * (H + 10)
    S.paste(im.crop((a, b, a + W, b + H)), (x, y)); d.rectangle((x, y, x + 54, y + 54), fill=(20, 18, 16)); d.text((x + 14, y + 4), chr(65 + i), fill=(240, 230, 200), font=f)
S.save(o, quality=88); print(o, S.size)
P
