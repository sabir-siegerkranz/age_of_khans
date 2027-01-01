"""Лист портретов: python list_lic.py лист.jpg [ширина] имя…  Берёт art/ws/out/имя.jpg, обрезает как карточку игры."""
import sys, os
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[2:]; W = int(a.pop(0)) if a[0].isdigit() else 480; n = min(6 if W < 330 else 3, len(a)); h = W * 5 // 4
im = Image.new('RGB', (W * n, h * -(-len(a) // n)))
for i, p in enumerate(a): q = Image.open(f'{H}/ws/out/{p}.jpg'); k = q.width // 160; im.paste(q.crop((k, k * 5 // 4, q.width - k, q.height - k * 5 // 4)).resize((W, h), Image.LANCZOS), (i % n * W, i // n * h))
im.save(sys.argv[1], quality=90)
