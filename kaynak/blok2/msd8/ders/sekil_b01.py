# -*- coding: utf-8 -*-
# Bolum 1 sekilleri: ates yolagi (set-noktasi) ve ates tipleri egrileri
import math
from sekil import *


@fig
def ates_yolagi():
    s = Sekil(300)
    s.title("Ateşin oluşumu: eksojen pirojenden set-noktasına")
    # dikey akis, soldan saga kutu zinciri
    ad = [
        (8,  "acc",  "EKSOJEN PİROJEN", ["LPS, peptidoglikan,", "ekzotoksin, virüs, BCG"]),
        (8,  "teal", "MAKROFAJ / MONOSİT", ["pirojeni tanır, uyarılır"]),
        (8,  "ink",  "ENDOJEN PİROJEN", ["IL-1, IL-6, TNF-α, IFN", "(kana salınan sitokinler)"]),
    ]
    y = 42
    for x, tn, t, b in ad:
        s.box(x, y, 150, 42, t, b, tn, 8.4, 7.0); y += 54
    # saga: beyin hedefi
    s.box(175, 42, 150, 54, "OVLT / PREOPTİK ALAN", ["hipotalamusta kan-beyin", "engelinin açık olduğu pencere"], "gold", 8.2, 7.0)
    s.box(175, 110, 150, 46, "COX-2 ENZİMİ", ["sitokinle uyarılır →", "araşidonik asitten"], "plum", 8.4, 7.0)
    s.box(175, 170, 150, 40, "PGE₂", ["ateşin son ortak", "molekülü"], "acc", 9.2, 7.2)
    # oklar: endojen pirojen -> OVLT
    s.arrow(158, 117, 175, 69, C_INK, 1.4, 6)
    s.arrow(250, 96, 250, 110, C_INK, 1.4, 6)
    s.arrow(250, 156, 250, 170, C_INK, 1.4, 6)
    # PGE2 -> set noktasi
    s.box(355, 150, 120, 56, "SET-NOKTASI ↑", ["termostat yeni, yüksek", "değere kurulur"], "teal", 8.8, 7.2)
    s.arrow(325, 190, 355, 185, C_ACC, 1.6, 7)
    # set noktasi -> cevaplar
    s.box(355, 44, 120, 44, "ISI ÜRETİMİ", ["titreme (kas), BMR ↑,", "tiroksin/adrenalin"], "gold", 8.2, 6.8)
    s.box(355, 96, 120, 40, "ISI KORUNMASI", ["vazokonstriksiyon,", "üşüme hissi"], "ink", 8.2, 6.8)
    s.arrow(415, 150, 415, 136, C_TEAL, 1.4, 6)
    s.arrow(400, 150, 400, 88, C_TEAL, 1.4, 6)
    # sonuc seridi
    s.rect(8, 250, 467, 40, SOFT["sand"], GREY, 0.8, 5)
    s.text(241, 264, "Sonuç: vücut ısısı yeni set-noktasına ulaşana kadar hasta ÜŞÜR ve TİTRER (ateş yükselirken).",
           8.0, "Sans-Sb", "middle", INK)
    s.text(241, 279, "Isı set-noktasına eriştiğinde titreme durur; antipiretik COX'u bloke edip set-noktasını düşürünce hasta TERLER.",
           7.6, "Sans-It", "middle", INK2)
    return s.done()


@fig
def ates_tipleri():
    s = Sekil(250)
    s.title("Ateş tipleri: eğrinin biçimi tanıya götürür")
    import random
    def panel(x0, y0, ad, ornek, fn, tone):
        w, h = 138, 58
        s.text(x0 + w / 2, y0 - 8, ad, 8.4, "Sans-Sb", "middle", STRONG[tone])
        s.line(x0, y0 + h, x0 + w, y0 + h, INK2, 0.8)       # taban (zaman)
        s.line(x0, y0, x0, y0 + h, INK2, 0.8)               # dikey (ısı)
        # 37 ve 39 referans cizgileri
        s.line(x0, y0 + h - 10, x0 + w, y0 + h - 10, RULE, 0.5, (2, 2))
        pts = []
        for i in range(61):
            t = i / 60
            v = fn(t)                                        # 0..1 arasi (normal..yuksek)
            pts.append((x0 + t * w, y0 + h - 10 - v * (h - 16)))
        for a, b in zip(pts[:-1], pts[1:]):
            s.line(a[0], a[1], b[0], b[1], STRONG[tone], 1.3)
        s.text(x0 - 3, y0 + h - 9, "37", 6, "Sans", "end", GREY)
        s.text(x0 + w / 2, y0 + h + 12, ornek, 6.8, "Sans-It", "middle", INK2)
    import math as m
    # kontinu: sürekli yüksek, <1C dalga
    panel(14, 40, "Kontinü", "tifo, bruselloz", lambda t: 0.82 + 0.05 * m.sin(t * 20), "acc")
    # remittan: her gün dalgalı ama hiç normale inmez
    panel(170, 40, "Remittan", "viral, çoğu enfeksiyon", lambda t: 0.5 + 0.35 * abs(m.sin(t * 12)), "teal")
    # intermittan: her gün normale iner
    panel(326, 40, "İntermittan", "sıtma, piyojenik apse", lambda t: max(0, m.sin(t * 15) ** 8) * 0.9, "gold")
    # rekürren (relapsing): yüksek dönem - normal dönem - tekrar
    panel(14, 150, "Rekürren (dönek)", "sıtma, Borrelia", lambda t: 0.85 if (int(t * 5) % 2 == 0) else 0.03, "plum")
    # undulan: dalgalı yavaş iniş çıkış
    panel(170, 150, "Undulan", "bruselloz", lambda t: 0.45 + 0.4 * m.sin(t * 6.3 - 1.4) ** 2, "ink")
    # subfebril: hafif sürekli yükseklik
    panel(326, 150, "Subfebril", "TB, bazı NBA", lambda t: 0.28 + 0.04 * m.sin(t * 10), "green")
    s.text(241, 238, "Dikey eksen: vücut ısısı · Yatay eksen: zaman (gün) · Kesikli çizgi: normal (≈37 °C) düzeyi",
           7.2, "Sans-It", "middle", GREY)
    return s.done()
