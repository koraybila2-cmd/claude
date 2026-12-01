# -*- coding: utf-8 -*-
# Bolum 4 sekilleri
import math
from sekil import *

@fig
def bakteri_yogunluk():
    s = Sekil(176)
    s.title("Sindirim kanalında bakteri yoğunluğu (mL ya da g başına, logaritmik)")
    L0, L1 = 112, 300
    def X(v): return L0 + math.log10(v) / 12 * (L1 - L0)
    rows = [("Mide", 1e1, 1e3, "teal", "güçlü asit, hızlı geçiş"), ("Duodenum-jejunum", 1e3, 1e4, "teal", "safra, enzimler, hızlı peristaltizm"),
            ("İleum", 1e6, 1e8, "gold", "asit ve safra etkisi azalır"), ("Kolon", 1e11, 1e12, "acc", "yavaş geçiş, oksijensiz, bol besin")]
    top = 38; sh = 26
    for v, lab in [(1, "1"), (1e3, "10³"), (1e6, "10⁶"), (1e9, "10⁹"), (1e12, "10¹²")]:
        s.line(X(v), top - 6, X(v), top + sh * 4, RULE, 0.6); s.text(X(v), top + sh * 4 + 10, lab, 7.2, "Sans", "middle", GREY)
    for i, (ad, a, b, tn, why) in enumerate(rows):
        y = top + i * sh
        s.text(L0 - 8, y + 14, ad, 8, "Sans-Sb", "end", INK)
        s.rect(X(a), y + 5, max(5, X(b) - X(a)), 14, STRONG[tn], None, r=3)
        s.text(L1 + 12, y + 14, why, 7.2, "Sans-It", "start", INK2)
    return s.done()

@fig
def scfa():
    s = Sekil(250)
    s.title("Lif nasıl sağlığa dönüşür? Kısa zincirli yağ asitleri")
    s.box(10, 28, 118, 42, "Diyet lifi", ["sindirilemeyen karbonhidrat", "dirençli nişasta"], "green", 8.8, 7)
    s.arrow(130, 49, 150, 49, INK2, 1.3, 5)
    s.box(152, 28, 150, 42, "Kolon bakterileri", ["anaerop fermentasyon", "bütirat üreticisi: Firmicutes"], "teal", 8.8, 7)
    s.arrow(304, 49, 324, 49, INK2, 1.3, 5)
    s.box(326, 28, 146, 42, "Asetat · Propiyonat · BÜTİRAT", ["lümen asitleşir (pH ↓)"], "gold", 8.4, 7.2)
    isler = [(10, "Kolonositin yakıtı", "bütirat, kolon epitelinin başlıca enerji kaynağı", "teal"), (127, "Bariyeri güçlendirir", "epitel yenilenir, mukus ve sıkı bağlantılar artar", "teal"),
             (244, "Patojene kapalı kapı", "asidik ortam ve düşük pH, C. difficile gibi etkenleri engeller", "acc"), (361, "Bağışıklığı dengeler", "düzenleyici T hücreleri artar, tolerans sürer", "ink")]
    for x, a, b, tn in isler:
        s.elbow([(399, 70), (399, 82), (x + 55, 82), (x + 55, 94)], STRONG[tn], 1.0, 4) if False else s.arrow(x + 55, 80, x + 55, 98, STRONG[tn], 1.1, 5, (3, 2))
        s.box(x, 100, 111, 76, a, [b], tn, 8.4, 7.1)
    s.line(10, 80, 472, 80, GREY, 0.6, (3, 2))
    s.rect(10, 192, 462, 46, SOFT["plum"], C_PLUM, 1.0, r=5)
    s.text(241, 208, "Antibiyotik → flora bozulur → SCFA azalır → lümen asitliği düşer → C. difficile çoğalır", 8.4, "Sans-Sb", "middle", C_PLUM)
    s.text(241, 224, "Bu yüzden diyetle bol SCFA vermek, C. difficile kolonizasyonunu önler.", 7.6, "Sans-It", "middle", INK2)
    return s.done()
