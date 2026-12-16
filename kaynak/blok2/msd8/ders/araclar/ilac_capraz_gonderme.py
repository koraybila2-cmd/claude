# -*- coding: utf-8 -*-
# MSD-8 ilac kitabi: "(x.y)" capraz gondermelerinin var olan basliklara (## x.y, icerik/ilac_bNN.txt) isaret ettigini denetler.
# Kullanim (ders/ klasorunden): python3 -I araclar/ilac_capraz_gonderme.py   -> "SORUN 0" beklenir.
import re, glob, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'icerik') + os.sep
sid = set()
for f in sorted(glob.glob(D + 'ilac_b[0-9][0-9].txt')):
    for l in open(f, encoding='utf-8'):
        m = re.match(r'## (\d+\.\d+) ', l)
        if m: sid.add(m.group(1))
bol = set(s.split('.')[0] for s in sid)
pat = re.compile(r'\((?:bkz\.?\s*)?(\d{1,2}\.\d{1,2}(?:\s*(?:,|ve|ile|–|-)\s*\d{1,2}\.\d{1,2})*)\)')
tok = re.compile(r'\d{1,2}\.\d{1,2}')
bolpat = re.compile(r'(?:Bölüm|bölüm)\s+(\d{1,2})\b(?!\.\d)')
sorun = []; toplam = 0
for f in sorted(glob.glob(D + 'ilac_*.txt')):
    ad = os.path.basename(f)
    for n, l in enumerate(open(f, encoding='utf-8'), 1):
        for m in pat.finditer(l):
            for t in tok.findall(m.group(1)):
                toplam += 1
                if t not in sid:
                    sorun.append((ad, n, t, l[max(0, m.start() - 60):m.end() + 10].strip()))
        for m in bolpat.finditer(l):
            if m.group(1) not in bol:
                sorun.append((ad, n, 'Bölüm ' + m.group(1), l[max(0, m.start() - 50):m.end() + 20].strip()))
print('baslik sayisi', len(sid), ' gonderme', toplam)
for s in sorun: print(s)
print('SORUN', len(sorun))
