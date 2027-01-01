# Old-oil finish: dark painted ground, cast shadow, light painterly pass that leaves the face alone.
import os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, uniform_filter


def kuwa(a, r):
    a = a.astype(np.float32); g = a.mean(2); out = np.zeros_like(a); bv = np.full(g.shape, 1e18, np.float32); s = r + 1; o = r // 2 + r % 2
    mean = np.stack([uniform_filter(a[..., c], s) for c in range(3)], -1); m2 = uniform_filter(g * g, s); m1 = uniform_filter(g, s); v = m2 - m1 * m1
    for dy in (-o, o):
        for dx in (-o, o):
            vv = np.roll(v, (dy, dx), (0, 1)); mm = np.roll(mean, (dy, dx), (0, 1)); k = vv < bv; bv[k] = vv[k]; out[k] = mm[k]
    return out


def oil(src, tint=(74, 58, 42), seed=1, side=-1, face=None):
    """Returns the finished RGB image at render size. side: where the key light is (-1 left)."""
    f = Image.open(src).convert('RGBA'); w, h = f.size; r = np.random.default_rng(seed); yy, xx = np.mgrid[0:h, 0:w]
    n = sum(gaussian_filter(r.normal(0, 1, (h, w)), (s * .6, s * 1.3)) * s for s in (6, 18, 50)); n /= n.std()
    gx = .5 + side * -.16   # the ground glows on the side away from the key light, as in old portraits
    g = np.exp(-(((xx - w * gx) / (w * .5)) ** 2 + ((yy - h * .45) / (h * .5)) ** 2)); bg = np.array(tint)[None, None] * (.30 + 1.0 * g)[..., None] * (1 + .07 * n)[..., None]
    al = np.asarray(f.split()[3]).astype(float) / 255; sh = gaussian_filter(np.roll(al, (int(h * .01), int(-side * w * .04)), (0, 1)), w * .035); bg *= (1 - .5 * sh)[..., None]
    a = np.asarray(f.convert('RGB')).astype(float); a = a * al[..., None] + bg * (1 - al[..., None])
    k = kuwa(a, max(2, round(w / 200))); m = np.full((h, w), .4)
    if face is not None:   # (cx, cy, rx, ry) in pixels: keep the face nearly untouched
        m *= 1 - .9 * np.clip(1.6 * np.exp(-(((xx - face[0]) / (face[2] * 1.5)) ** 2 + ((yy - face[1]) / (face[3] * 1.5)) ** 2)), 0, 1.05)
    a = a * (1 - m[..., None]) + k * m[..., None]
    v = 1 - .45 * np.clip(np.hypot((xx - w * .5) / (w * .62), (yy - h * .44) / (h * .66)) - .55, 0, 1) ** 1.3; a *= v[..., None]
    cv = gaussian_filter(r.normal(0, 1, (h, w)), (.5, 1.6)) + gaussian_filter(r.normal(0, 1, (h, w)), (1.6, .5)); a += cv[..., None] * 1.6
    a = a * np.array([1.07, 1.03, .96]) + np.array([4, 3, 1])
    return Image.fromarray(a.clip(0, 255).astype('uint8'))


def save_card(im, dst, size=(300, 375), quality=82, ves=None):   # ves: предел в байтах, качество само спускается до 70
    im = im.resize(size, Image.LANCZOS); im.save(dst, quality=quality, optimize=True, progressive=True)
    while ves and os.path.getsize(dst) > ves and quality > 70: quality -= 2; im.save(dst, quality=quality, optimize=True, progressive=True)
    return im


if __name__ == '__main__':
    save_card(oil(sys.argv[1]), sys.argv[2])
