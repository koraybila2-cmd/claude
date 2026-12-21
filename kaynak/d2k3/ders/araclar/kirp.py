# Sunum kirpiklarinin sag/sol/alt/ust kenarinda kalan ince seritleri (sayfa cizgisi, sekme) ve bos cerceveyi keser.
# Kullanim: python3 araclar/kirp.py <kaynak_dizin> <hedef_dizin> dosya...
import sys, os
import numpy as np
from PIL import Image
def dolu(a, eks):                       # satir/sutunda beyaz olmayan oran
    return (np.asarray(a.min(axis=2) if a.ndim == 3 else a) < 235).mean(axis=eks)
def bant_kes(a):
    for _ in range(3):
        h, w = a.shape[:2]; deg = False
        for eks, n in ((0, w), (1, h)):
            for son in (True, False):
                d = dolu(a, eks); d = d[::-1] if son else d
                i = 0
                while i < n and d[i] < .004: i += 1       # bosluk
                j = i
                while j < n and d[j] >= .004: j += 1      # bant
                k = j
                while k < n and d[k] < .004: k += 1       # bantin ardindaki bosluk
                kal = 0
                if j - i <= max(4, n * .045) and (k - j) >= n * .012 and k < n and d[i:j].max() > .6: kal = k - int(min(k - j, n * .01))
                elif i > n * .02: kal = i - int(n * .01)
                if kal > 0:
                    deg = True
                    a = (a[:, :-kal] if son else a[:, kal:]) if eks == 0 else (a[:-kal] if son else a[kal:])
                    n = a.shape[1] if eks == 0 else a.shape[0]
        if not deg: break
    return a
def mor_kes(a):                          # sunumlarin sag kenarindaki mor cizgi
    b = a.astype(int); h, w = b.shape[:2]
    m = ((b[..., 0] - b[..., 1] > 25) & (b[..., 2] - b[..., 1] > 25) & (b[..., 1] < 170)).mean(axis=0)
    s = [x for x in range(int(w * .93), w) if m[x] > .5]
    return a[:, :min(s) - 3] if s else a
if __name__ == "__main__":
    k, h = sys.argv[1:3]; os.makedirs(h, exist_ok=True)
    for f in sys.argv[3:]:
        im = Image.open(os.path.join(k, f)).convert("RGB"); a = bant_kes(mor_kes(np.asarray(im)))
        if a.shape[0] < 60 or a.shape[1] < 60: a = np.asarray(im)
        Image.fromarray(a).save(os.path.join(h, f), quality=90)
        if a.shape[:2] != (im.height, im.width): print(f, im.size, "->", a.shape[1::-1])
