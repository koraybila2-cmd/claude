# -*- coding: utf-8 -*-
# Bolum 5 sekilleri: laboratuvar dili
import math
from sekil import *

@fig
def huni():
    s = Sekil(214)
    s.title("Dışkı örneğinin yolculuğu: samanlıkta iğneyi eleyerek bulmak")
    asamalar = [("DIŞKI ÖRNEĞİ", "bir gramda trilyonlarca bakteri; hastalık yapanlar çok az", "sand", 440),
                ("1 · ZENGİNLEŞTİRME (sıvı besiyeri)", "hedef çoğalır, flora baskılanır", "teal", 390),
                ("2 · SEÇİCİ-AYIRT EDİCİ KATI BESİYERİ", "şüpheli koloni renk/görünümle ayrılır (örn. laktoz negatif)", "gold", 340),
                ("3 · BİYOKİMYASAL TESTLER", "oksidaz, üreaz, TSI, hareket… kimliği daraltır", "ink", 290),
                ("4 · ANTİJENİK DOĞRULAMA", "antiserumla tür ve serotip kesinleşir", "acc", 240)]
    for i, (a, b, tn, w) in enumerate(asamalar):
        x = (482 - w) / 2; y = 24 + i * 34
        s.rect(x, y, w, 30, SOFT[tn], STRONG[tn], 1.1, r=5)
        s.text(241, y + 13, a, 8.2, "Sans-Sb", "middle", STRONG[tn] if tn != "sand" else INK)
        s.text(241, y + 24, b, 7, "Sans", "middle", INK2)
        if i < 4: s.arrow(241, y + 30, 241, y + 34, INK2, 1, 3.5)
    s.text(241, 208, "Her basamak tek bir “evet/hayır” sorusu sorar ve şüphelilerin bir kısmını eler.", 7.4, "Sans-It", "middle", GREY)
    return s.done()

@fig
def gram():
    s = Sekil(236)
    s.title("Gram boyama neden iki renk verir? Hücre duvarı farkı")
    for i, (t, d) in enumerate([("1  Kristal viyole", "hepsi mor boyanır"), ("2  İyot", "boyayı hücreye bağlar"), ("3  Alkol", "ince duvardan yıkar"), ("4  Safranin", "yıkananlar pembe boyanır")]):
        x = 12 + i * 118
        s.rect(x, 26, 110, 36, SOFT["sand"], GREY, 0.8, r=4)
        s.text(x + 55, 40, t, 8.2, "Sans-Sb", "middle", INK); s.text(x + 55, 52, d, 6.8, "Sans", "middle", INK2)
    for (x0, ad, tn, kalin, son) in [(20, "GRAM POZİTİF", "plum", True, "MOR"), (256, "GRAM NEGATİF", "acc", False, "PEMBE")]:
        s.text(x0 + 100, 84, ad, 9.2, "Sans-Sb", "middle", STRONG[tn])
        # dis ortam
        s.text(x0 - 4, 104, "dış", 6.8, "Sans-It", "end", GREY)
        if not kalin:
            s.rect(x0, 98, 200, 18, colors.HexColor("#F3D9D2"), C_ACC, 1.0, r=4)
            s.text(x0 + 100, 110, "dış zar (LPS = endotoksin burada)", 7.4, "Sans", "middle", C_ACC)
            y = 118
        else:
            y = 98
        h = 36 if kalin else 8
        s.rect(x0, y, 200, h, colors.HexColor("#CDBFE0") if kalin else colors.HexColor("#DCD3EA"), C_PLUM, 1.0, r=3)
        s.text(x0 + 100, y + h / 2 + 3, "KALIN peptidoglikan" if kalin else "ince peptidoglikan", 7.8 if kalin else 6.6, "Sans-Sb", "middle", C_PLUM)
        s.rect(x0, y + h + 4, 200, 10, SOFT["teal"], C_TEAL, 1.0, r=3)
        s.text(x0 + 100, y + h + 12, "iç (sitoplazma) zarı", 7, "Sans", "middle", C_TEAL)
        s.text(x0 + 100, 168, "Alkol: boyayı " + ("KALIN duvar tutar →" if kalin else "ince duvar bırakır (YIKANIR) →"), 7.6, "Sans", "middle", INK2)
        s.rect(x0 + 62, 176, 76, 18, C_PLUM if kalin else colors.HexColor("#E48C9C"), None, r=9)
        s.text(x0 + 100, 188.5, son, 8.6, "Sans-Sb", "middle", colors.white)
    s.text(120, 214, "Staphylococcus, Bacillus, Clostridium, Listeria", 7.2, "Sans-It", "middle", INK2)
    s.text(356, 214, "Enterobacteriaceae, Vibrio, Campylobacter", 7.2, "Sans-It", "middle", INK2)
    return s.done()

@fig
def tsi_tupleri():
    s = Sekil(258)
    s.title("Üç şekerli demirli besiyeri (TSI): nasıl okunur?")
    SARI, KIRMIZI, SIYAH = colors.HexColor("#E8C84A"), colors.HexColor("#D2766E"), colors.HexColor("#3A3532")
    def tup(x, ad, yatik, dip, h2s, gaz, alt, kucuk=False):
        s.rect(x, 36, 40, 98, colors.white, INK2, 1.2, r=7)
        s.rect(x + 3, 40, 34, 40, yatik, None, r=2)
        s.rect(x + 3, 82, 34, 48, dip, None, r=6)
        if h2s: s.ellipse(x + 20, 108, 7 if kucuk else 12, 9 if kucuk else 16, SIYAH, None)
        if gaz:
            for cy in (92, 118): s.circle(x + 29, cy, 3.5, colors.white, INK2, 0.7)
        s.text(x + 20, 148, ad, 8.4, "Sans-Sb", "middle", INK)
        for i, l in enumerate(alt): s.text(x + 20, 159 + i * 9.5, l, 6.8, "Sans", "middle", INK2)
    tup(14, "E. coli", SARI, SARI, False, True, ["yatık sarı / dip sarı", "laktoz (+)", "gaz (+) · H₂S (−)"])
    tup(112, "S. Typhi", KIRMIZI, SARI, True, False, ["yatık kırmızı / dip sarı", "laktoz (−)", "H₂S az (+) · gaz (−)"], kucuk=True)
    tup(210, "Diğer Salmonella", KIRMIZI, SARI, True, True, ["yatık kırmızı / dip sarı", "laktoz (−)", "H₂S bol · gaz (+)"])
    tup(308, "Shigella", KIRMIZI, SARI, False, False, ["yatık kırmızı / dip sarı", "laktoz (−)", "H₂S (−) · gaz (−)"])
    tup(406, "Pseudomonas", KIRMIZI, KIRMIZI, False, False, ["hepsi kırmızı", "şeker yakmaz", "(Enterobacteriaceae değil)"])
    s.rect(14, 196, 220, 22, SOFT["sand"], GREY, 0.8, r=4); s.text(124, 210.5, "SARI = asit (şeker fermente edildi)   KIRMIZI = alkali", 7.2, "Sans", "middle", INK2)
    s.rect(248, 196, 222, 22, SOFT["sand"], GREY, 0.8, r=4); s.text(359, 210.5, "SİYAH = H₂S pozitif   KABARCIK = gaz   Dip = glukoz", 7.2, "Sans", "middle", INK2)
    s.text(241, 238, "Yatık yüzey laktoz/sükroz kullanımını, dip yalnız glukoz kullanımını gösterir.", 7.4, "Sans-It", "middle", GREY)
    return s.done()

@fig
def lab_agaci():
    s = Sekil(330)
    s.title("Gram negatif basilden etkene: bir karar ağacı")
    s.box(166, 22, 150, 24, "Gram negatif basil (dışkıdan)", [], "sand", 8.4)
    s.arrow(241, 46, 241, 58, INK2, 1.1, 4.5)
    s.box(186, 58, 110, 24, "OKSİDAZ testi", [], "white", 8.6)
    s.elbow([(210, 82), (130, 94), (130, 106)], C_TEAL, 1.1, 4.5); s.elbow([(272, 82), (372, 94), (372, 106)], C_ACC, 1.1, 4.5)
    s.text(158, 95, "(−)", 8, "Sans-Sb", "middle", C_TEAL); s.text(346, 95, "(+)", 8, "Sans-Sb", "middle", C_ACC)
    s.box(40, 106, 180, 34, "Enterobacteriaceae", ["Salmonella, Shigella, E. coli, Yersinia"], "teal", 8.6, 7)
    s.box(284, 106, 180, 34, "Vibrio · Campylobacter", ["Aeromonas · Pseudomonas"], "acc", 8.6, 7)
    s.arrow(130, 140, 130, 154, C_TEAL, 1.1, 4.5)
    s.box(80, 154, 100, 22, "LAKTOZ testi", [], "white", 8.4)
    s.elbow([(100, 176), (62, 188), (62, 200)], C_GREEN, 1.1, 4.5); s.elbow([(160, 176), (200, 188), (200, 200)], C_PLUM, 1.1, 4.5)
    s.text(76, 189, "(+)", 7.6, "Sans-Sb", "middle", C_GREEN); s.text(186, 189, "(−)", 7.6, "Sans-Sb", "middle", C_PLUM)
    s.box(10, 200, 104, 40, "E. coli", ["laktoz (+) → pembe koloni", "O157: sorbitol (−) → SMAC'ta renksiz"], "green", 8.4, 6.4)
    s.box(124, 200, 154, 40, "Şüpheli: laktoz (−) koloni", ["Salmonella · Shigella", "Yersinia · Proteus"], "plum", 8.4, 6.8)
    s.arrow(201, 240, 201, 254, C_PLUM, 1.1, 4.5)
    s.box(166, 254, 70, 22, "ÜREAZ testi", [], "white", 8)
    s.elbow([(181, 276), (126, 288), (126, 298)], C_GOLD, 1.1, 4.5); s.elbow([(221, 276), (286, 288), (286, 298)], C_INK, 1.1, 4.5)
    s.text(150, 289, "(+)", 7.4, "Sans-Sb", "middle", C_GOLD); s.text(260, 289, "(−)", 7.4, "Sans-Sb", "middle", C_INK)
    s.box(66, 298, 120, 26, "Yersinia · Proteus", [], "gold", 8.4)
    s.box(226, 298, 130, 26, "Salmonella / Shigella", [], "ink", 8.4)
    # sag taraf: ayrim
    s.rect(364, 154, 112, 170, SOFT["sand"], GREY, 0.8, r=5)
    s.text(420, 168, "Salmonella mı, Shigella mı?", 7.6, "Sans-Sb", "middle", INK)
    s.text(372, 184, "Salmonella", 7.6, "Sans-Sb", "start", C_PLUM)
    s.para(372, 195, "hareketli · H₂S + · gaz + · sitrat + (Typhi ve Paratyphi A istisna)", 98, 6.8, "Sans", "start", INK2, 8.4)
    s.text(372, 232, "Shigella", 7.6, "Sans-Sb", "start", C_INK)
    s.para(372, 243, "hareketsiz; H₂S, gaz, sitrat: hepsi (−)", 98, 6.8, "Sans", "start", INK2, 8.4)
    s.line(372, 262, 468, 262, RULE, 0.6)
    s.text(420, 275, "AYIRMAYANLAR", 7.4, "Sans-Sb", "middle", C_ACC)
    s.para(372, 287, "laktoz (ikisi de −), üreaz (ikisi de −), oksidaz (ikisi de −), katalaz (ikisi de +)", 98, 6.8, "Sans", "start", INK2, 8.4)
    s.elbow([(286, 311), (330, 311), (330, 250), (362, 250)], GREY, 0.8, 4, (2, 2)) if False else None
    return s.done()
