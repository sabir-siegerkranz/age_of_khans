"""Лощёная бумага с золотым крапом (зарафшан) -> out/paper.jpg, 512x512, бесшовная"""
import numpy as np, os
from PIL import Image
r = np.random.default_rng(12); n = 512; F = np.fft.fft2(r.normal(size=(n, n))); k = np.hypot(np.fft.fftfreq(n)[:, None], np.fft.fftfreq(n)[None]); 
def z(p, lo): q = np.real(np.fft.ifft2(F*(1/(k+lo))**p)); return (q-q.mean())/q.std()
a = np.array([243, 232, 205.])*np.ones((n, n, 3)); a += (z(1.6, .006)*3.4+z(.6, .05)*1.5)[..., None]*np.array([1, 1.1, 1.5])
fib = np.real(np.fft.ifft2(np.fft.fft2(r.normal(size=(n, n)))*np.exp(-(np.fft.fftfreq(n)[None]*n/7)**2-(np.fft.fftfreq(n)[:, None]*n/120)**2))); a += (fib/fib.std()*1.3)[..., None]
Y, X = np.mgrid[0:n, 0:n]
for i in range(75):
    x, y, s = r.uniform(0, n), r.uniform(0, n), r.uniform(.5, 1.5); t = r.uniform(0, 3); dx, dy = (X-x+n/2) % n-n/2, (Y-y+n/2) % n-n/2; m = np.clip(s+.5-np.maximum(abs(dx*np.cos(t)+dy*np.sin(t)), abs(-dx*np.sin(t)+dy*np.cos(t))*1.5), 0, 1)*.5; a = a*(1-m[..., None])+np.array([205, 158, 66])*m[..., None]
Image.fromarray(np.clip(a, 0, 255).astype('uint8')).save(os.path.dirname(os.path.abspath(__file__))+'/out/paper.jpg', quality=82)
