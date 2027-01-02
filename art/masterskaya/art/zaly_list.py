"""Залы на одном листе без имён, в порядке из командной строки: python3 zaly_list.py лист.jpg зал1.jpg зал2.jpg …"""
import sys
from PIL import Image
P = sys.argv[2:]; w, h, g = 960, 540, 12; n = (len(P) + 1) // 2; S = Image.new('RGB', (2 * w + g, n * h + (n - 1) * g), (18, 14, 11))
for i, p in enumerate(P): S.paste(Image.open(p).convert('RGB').resize((w, h), Image.LANCZOS), (i % 2 * (w + g), i // 2 * (h + g)))
S.save(sys.argv[1], quality=88); print(S.size)
