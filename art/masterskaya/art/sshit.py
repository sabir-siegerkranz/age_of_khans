"""Соединить две соседние рамки одной картины: python sshit.py имя левая x0,x1 правая x0,x1 новое
Высота у рамок одна, по ширине они перекрываются; в перекрытии плавный переход. kr_имя_левая_pK + kr_имя_правая_pK -> kr_имя_новое_pK"""
import os, sys
import numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)) + '/'; n, a, ka, b, kb, c = sys.argv[1:7]; W = 1600; R = lambda s: [round(float(v) * W) for v in s.split(',')]; (a0, a1), (b0, b1) = R(ka), R(kb); assert a0 < b0 < a1 < b1
for i in (1, 2, 3):
    A, B = (np.asarray(Image.open(H + f'kr_{n}_{m}_p{i}.png').convert('RGB')).astype(float) for m in (a, b)); assert A.shape[:2] == (B.shape[0], a1 - a0) and B.shape[1] == b1 - b0, (A.shape, B.shape)
    g = a1 - b0; d = B[:, :g] - A[:, -g:]; t = np.linspace(0, 1, g)[None, :, None]; C = np.concatenate([A[:, :-g], A[:, -g:] + d * t, B[:, g:]], 1); Image.fromarray(C.round().astype('uint8')).save(H + f'kr_{n}_{c}_p{i}.png'); print(f'проход {i}: в перекрытии в среднем {d.mean():+.2f}, по модулю {np.abs(d).mean():.2f}')
