# MSD-8: bölümlerdeki "(x.y)" çapraz göndermelerinin var olan başlıklara (## x.y) işaret ettiğini denetler.
# Kullanım: python3 -I araclar/capraz_gonderme.py   -> "SORUN 0" beklenir.
# -*- coding: utf-8 -*-
import re, glob, os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'icerik') + os.sep
sid = set()
for f in sorted(glob.glob(D + 'b[0-9][0-9].txt')):
    for l in open(f, encoding='utf-8'):
        m = re.match(r'## (\d+\.\d+) ', l)
        if m: sid.add(m.group(1))
bol = set(s.split('.')[0] for s in sid)
pat = re.compile(r'\((?:bkz\.?\s*)?(\d{1,2}\.\d{1,2}(?:\s*(?:,|ve|ile|–|-)\s*\d{1,2}\.\d{1,2})*)\)')
tok = re.compile(r'\d{1,2}\.\d{1,2}')
bolpat = re.compile(r'Bölüm\s+(\d{1,2})\b(?!\.\d)')
sorun = []
for f in sorted(f for f in glob.glob(D + '*.txt') if not os.path.basename(f).startswith('hedef')):   # hedef*: ayrı kitap
    ad = os.path.basename(f)
    if ad.startswith(('ek_', 'coz_', 'ders_', 'ilac_')): continue   # ilac kitabi: araclar/ilac_capraz_gonderme.py
    for n, l in enumerate(open(f, encoding='utf-8'), 1):
        for m in pat.finditer(l):
            for t in tok.findall(m.group(1)):
                if t not in sid:
                    sorun.append((ad, n, t, l[max(0, m.start()-60):m.end()+10].strip()))
        for m in bolpat.finditer(l):
            if m.group(1) not in bol and m.group(1) not in ('15', '16'):
                sorun.append((ad, n, 'Bölüm ' + m.group(1), l[max(0, m.start()-50):m.end()+20].strip()))
print('sid sayisi', len(sid))
for s in sorun: print(s)
print('SORUN', len(sorun))
