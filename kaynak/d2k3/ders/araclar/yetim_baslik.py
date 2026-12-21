#!/usr/bin/env python3
"""Derlenmis PDF'te sayfa sonunda yetim kalan basliklari bulur.

Kullanim (ders/ klasorunden):
    python3 -I araclar/yetim_baslik.py [PDF]

Yontem: icerik/*.txt dosyalarindaki '## n.m Baslik' ve '### Baslik' satirlarini toplar;
PDF'i sayfa sayfa metne cevirir; bir sayfanin son anlamli satiri (sayfa numarasindan onceki)
bir baslikla ayniysa 'YETIM' olarak bildirir. Son iki satir icinde baslik + tek kisa satir
varsa 'YAKIN' olarak ayri listeler (genellikle tablo ya da kutu altyazisidir).
Cikis: 'YETIM SAYISI 0' beklenir.
"""
import os
import re
import subprocess
import sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    KOK, "..", "..", "..", "..", "ciktilar", "blok2", "MSD9_Ders_Kitabi_2026-27.pdf")


def temizle(t):
    t = re.sub(r"\*\*|==|\*", "", t)
    t = re.sub(r"</?(sub|sup)>", "", t)
    return re.sub(r"\s+", " ", t).strip()


basliklar = {}
icerik = os.path.join(KOK, os.environ["D2K3_KITAP"], "icerik")
for ad in sorted(os.listdir(icerik)):
    if not ad.endswith(".txt"):
        continue
    for sat in open(os.path.join(icerik, ad), encoding="utf-8"):
        sat = sat.rstrip("\n")
        if sat.startswith("### "):
            basliklar[temizle(sat[4:])] = ad
        elif sat.startswith("## "):
            basliklar[temizle(sat[3:])] = ad

metin = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True, check=True).stdout
sayfalar = metin.split("\f")

yetim, yakin = [], []
for no, sf in enumerate(sayfalar, 1):
    satirlar = [temizle(x) for x in sf.splitlines() if x.strip()]
    # sayfa numarasi (yalniz rakam) ve ust bilgi satirini at
    satirlar = [x for x in satirlar if not re.fullmatch(r"\d{1,4}", x)]
    if len(satirlar) < 2:
        continue
    son = satirlar[-3:]
    for konum, sat in enumerate(reversed(son)):
        for b, ad in basliklar.items():
            if len(b) >= 6 and (sat == b or (len(sat) >= 20 and b.startswith(sat))):
                (yetim if konum == 0 else yakin).append((no, b, ad, konum))

for no, b, ad, _ in yetim:
    print(f"YETIM  s.{no}: {b}  ({ad})")
for no, b, ad, konum in yakin:
    kalan = [x for x in [temizle(y) for y in sayfalar[no - 1].splitlines() if y.strip()]
             if not re.fullmatch(r"\d{1,4}", x)][-konum:]
    print(f"YAKIN  s.{no}: {b}  ({ad}) -> sonrasinda: {' / '.join(kalan)[:90]}")
print(f"YETIM SAYISI {len(yetim)}  (yakin: {len(yakin)})")
