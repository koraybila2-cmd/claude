# -*- coding: utf-8 -*-
# Bolum 3 sekilleri
import math
from sekil import *

@fig
def zincir():
    s = Sekil(262)
    s.title("Enfeksiyon zinciri ve müdahalenin hedefi")
    # ust: zincir
    boxes = [(10, "KAYNAK", "hasta, taşıyıcı, hayvan", "teal"), (170, "BULAŞMA YOLU", "su, besin, el, sinek", "acc"), (330, "SAĞLAM (DUYARLI) KİŞİ", "bağışıklığı olmayan", "ink")]
    for x, a, b, tn in boxes:
        s.box(x, 44, 142, 46, a, [b], tn, 8.8, 7.6)
    s.arrow(154, 67, 168, 67, INK2, 1.4, 5); s.arrow(314, 67, 328, 67, INK2, 1.4, 5)
    # en zayif halka rozeti
    s.rect(188, 22, 106, 16, C_ACC, None, r=8)
    s.text(241, 33, "★ EN ZAYIF HALKA", 7.4, "Sans-Sb", "middle", colors.white)
    s.text(241, 105, "(su ve besinle bulaşan hastalıklarda)", 6.8, "Sans-It", "middle", GREY)
    # alt: mudahaleler
    listeler = [(10, "teal", "Kaynağa yönelik", ["Filyasyon (kaynağı, temaslıları bul)", "Ayırma (izolasyon): hastayı ayır", "Tedavi, taşıyıcı tarama", "Sağlık eğitimi"]),
                (170, "acc", "Bulaşma yoluna yönelik", ["Suyun dezenfeksiyonu (klorlama)", "Gıda sanitasyonu ve denetimi", "Kanalizasyon, atık yönetimi", "El yıkama, sinekle mücadele"]),
                (330, "ink", "Sağlam kişiye yönelik", ["Karantina (hasta olmayan temaslı)", "Aşılama (tifo, kolera, hepatit A)", "Kemoprofilaksi", "Beslenmenin iyileştirilmesi"])]
    for x, tn, ad, items in listeler:
        s.rect(x, 116, 142, 106, SOFT[tn], STRONG[tn], 1.0, r=5)
        s.text(x + 71, 131, ad, 8.4, "Sans-Sb", "middle", STRONG[tn])
        yy = 146
        for it in items:
            yy = s.para(x + 8, yy, "• " + it, 128, 7.3, "Sans", "start", INK2, 8.6) + 2.2
    s.line(81, 90, 81, 116, STRONG["teal"], 1, (2, 2)); s.line(241, 110, 241, 116, STRONG["acc"], 1, (2, 2)); s.line(401, 90, 401, 116, STRONG["ink"], 1, (2, 2))
    s.rect(10, 232, 462, 24, SOFT["sand"], None, r=4)
    s.text(241, 247, "Havayla bulaşan hastalıklarda yolu denetlemek olanaksızdır: en zayıf halka sağlam kişidir (aşı).", 7.6, "Sans-It", "middle", INK2)
    return s.done()

@fig
def salgin_egri():
    s = Sekil(206)
    s.title("Salgın eğrisinin biçimi kaynağı söyler")
    def egri(x0, ad, alt, tone, bars, yazi):
        y0, h, w = 150, 78, 140
        s.text(x0 + w / 2, 34, ad, 9, "Sans-Sb", "middle", STRONG[tone])
        s.line(x0, y0, x0 + w, y0, INK2, 0.9); s.line(x0, y0 - h - 6, x0, y0, INK2, 0.9)
        mx = max(bars); bw = w / len(bars)
        for i, v in enumerate(bars):
            if v: s.rect(x0 + 1 + i * bw, y0 - v / mx * h, bw - 2, v / mx * h, STRONG[tone], None, r=1)
        s.text(x0 + w / 2, y0 + 12, "zaman →", 7, "Sans-It", "middle", GREY)
        s.text(x0 - 5, y0 - h / 2, "olgu", 7, "Sans-It", "end", GREY)
        s.text(x0 + w / 2, 184, alt, 7.4, "Sans-Sb", "middle", INK)
        s.para(x0 + 4, 194, yazi, w - 6, 6.9, "Sans", "start", INK2, 8.2)
    egri(18, "Nokta kaynak", "tek, keskin tepe", "teal", [0, 1, 4, 9, 7, 3, 1, 0, 0, 0], "")
    egri(172, "Sürekli ortak kaynak", "yayvan plato", "acc", [0, 2, 5, 7, 7, 7, 6, 7, 6, 2], "")
    egri(326, "Kişiden kişiye", "büyüyen dalgalar", "ink", [1, 2, 0, 3, 5, 1, 6, 9, 2, 7], "")
    s.text(88, 205, "tek seferlik ortak maruziyet", 6.8, "Sans-It", "middle", GREY)
    s.text(242, 205, "kaynak ortadan kalkınca ani düşer", 6.8, "Sans-It", "middle", GREY)
    s.text(396, 205, "her dalga bir kuluçka süresi uzakta", 6.8, "Sans-It", "middle", GREY)
    return s.done()
