# -*- coding: utf-8 -*-
"""harita.txt düzenleme aracı (tek ev yeniden yapılandırması için).

  python3 -I harita_arac.py tasi HEDEF_SID anahtar [anahtar ...]   # kümeleri hedef sid'e taşır (eski yerinden siler)
  python3 -I harita_arac.py sidtasi ESKI_SID YENI_SID              # ESKI_SID'in tüm kümelerini YENI_SID'e ekler, ESKI_SID satırını siler
  python3 -I harita_arac.py bul anahtar [anahtar ...]              # kümelerin şu anki sid'ini yazar
  python3 -I harita_arac.py ozet                                   # sid -> küme sayısı
"""
import os, sys, re

HERE = os.path.dirname(os.path.abspath(__file__))
YOL = os.path.join(HERE, "harita.txt")


def sid_key(sid):
    return tuple(int(x) for x in sid.split("."))


def oku():
    ust, h = [], {}
    for l in open(YOL, encoding="utf-8"):
        s = l.rstrip("\n")
        if s.strip().startswith("#") or not s.strip():
            if not h:
                ust.append(s)
            continue
        sid, ks = s.split(":", 1)
        h[sid.strip()] = ks.split()
    return ust, h


def yaz(ust, h):
    with open(YOL, "w", encoding="utf-8") as f:
        for s in ust:
            f.write(s + "\n")
        for sid in sorted(h, key=sid_key):
            if h[sid]:
                f.write(f"{sid}: {' '.join(h[sid])}\n")


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); return
    ust, h = oku()
    kom = a[0]
    if kom == "tasi":
        hedef, ks = a[1], a[2:]
        for k in ks:
            bulundu = False
            for sid in list(h):
                if k in h[sid]:
                    h[sid].remove(k); bulundu = True
            if not bulundu:
                print("UYARI: haritada yok:", k)
            h.setdefault(hedef, []).append(k)
        yaz(ust, h)
        print(f"{len(ks)} küme -> {hedef}")
    elif kom == "sidtasi":
        eski, yeni = a[1], a[2]
        ks = h.pop(eski, [])
        h.setdefault(yeni, []).extend(ks)
        yaz(ust, h)
        print(f"{eski} ({len(ks)} küme) -> {yeni}")
    elif kom == "bul":
        for k in a[1:]:
            print(k, "->", [sid for sid in h if k in h[sid]])
    elif kom == "ozet":
        for sid in sorted(h, key=sid_key):
            print(f"{sid}\t{len(h[sid])}")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
