"""Живописный слой: бумага, зерно краски, сусальное золото, лёгкая неровность тона.  python3 paint.py вход.png выход.jpg [ширина] [качество]"""
import sys, numpy as np
from PIL import Image, ImageFilter
def noise(h, w, s, rng): return np.asarray(Image.fromarray((rng.random((max(2, h//s+2), max(2, w//s+2)))*255).astype('uint8')).resize((w, h), Image.BICUBIC), float)/255-.5
def paint(im, seed=7, k=1.0):
    a = np.asarray(im.convert('RGB'), float)/255; h, w, _ = a.shape; r = np.random.default_rng(seed)
    tone = noise(h, w, 90, r)*.10+noise(h, w, 22, r)*.07+noise(h, w, 5, r)*.05; grain = r.normal(0, .018, (h, w)); b = a*(1+k*(tone+grain))[..., None]
    lum = a.mean(2); gold = np.clip(1-np.abs(a-np.array([.86, .71, .36])).sum(2)*2.6, 0, 1); shine = np.clip(noise(h, w, 60, r)+noise(h, w, 14, r)*.7, -1, 1); b += gold[..., None]*shine[..., None]*np.array([.13, .12, .07])*k
    soft = np.asarray(Image.fromarray((np.clip(b, 0, 1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6)), float)/255; b = b*.55+soft*.45
    b = b*np.array([1.0, .985, .945])+np.array([.012, .008, 0]); return Image.fromarray((np.clip(b, 0, 1)*255).astype('uint8'))
if __name__ == '__main__':
    i = Image.open(sys.argv[1]); o = paint(i)
    if len(sys.argv) > 3: o = o.resize((int(sys.argv[3]), round(o.height*int(sys.argv[3])/o.width)), Image.LANCZOS)
    o.save(sys.argv[2], quality=int(sys.argv[4]) if len(sys.argv) > 4 else 84, optimize=True)
