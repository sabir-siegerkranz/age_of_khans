# Сколько цвета кладёт на землю заливка хода войска, как видит глаз: kurs-zemlya.py <папка kurs.js>
# k: доля цвета #ffd98c в готовом кадре; ТЗ 4.8 и DECISIONS 31.12: на траве 14 %. За зоной земля темнее на 12-15 %.
import sys, json, statistics as st
from PIL import Image, ImageFilter
D = sys.argv[1]; f = lambda n: Image.open(f'{D}/zemlya-{n}.png').convert('RGB').filter(ImageFilter.BoxBlur(3))
v, p, w = f('vojsko'), f('pusto'), f('vojsko2'); C = (255, 217, 140); K = []; T = []; Z = []; I = [[], []]
for x, y, r, foe, dim in json.load(open(f'{D}/zemlya.json')):
    a, b, c = v.getpixel((x, y)), p.getpixel((x, y)), w.getpixel((x, y))
    if max(abs(i - j) for i, j in zip(a, c)) > 4 or foe: continue  # здесь что-то двигалось
    if r > 250 and b[1] > b[2] * 1.25 and 60 < b[0] < 190:
        d = [q - s for q, s in zip(C, b)]; K.append(sum((i - j) * e for i, j, e in zip(a, b, d)) / sum(e * e for e in d)); I[0].append(a); I[1].append(b)
    elif r < 5 and dim > 250 and sum(b) > 120: T.append(1 - sum(a) / sum(b))
    Z.append(1)
q = lambda A: 'нет точек' if len(A) < 10 else f'медиана {st.median(A):.0%}, от {st.quantiles(A, n=10)[0]:.0%} до {st.quantiles(A, n=10)[-1]:.0%}, точек {len(A)}'
print('заливка в зоне хода:', q(K)); print('темнее за зоной:', q(T)); print('средний цвет в зоне с войском и без:', *[[round(st.mean(c[i] for c in A)) for i in range(3)] for A in I if A])
