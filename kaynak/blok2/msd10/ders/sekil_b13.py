# -*- coding: utf-8 -*-
# Bolum 13 sekilleri: ilac hedefleri, ergosterol yolu, flusitozin, BOS gecisi
from sekil import *

MEM = colors.HexColor("#CDE3E3")
DUV = colors.HexColor("#E8DCC6")


@fig
def antifungal_hedef():
    s = Sekil(280)
    s.text(W / 2, 13, "Antifungal ilaçlar mantar hücresinde nereye vuruyor?", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Her sınıf, insan hücresinde bulunmayan ya da farklı olan bir yapıyı hedefler; seçici toksisite buradan gelir.",
           7.2, "Sans-It", fill=INK2)

    # hucre: duvar + membran
    s.rect(28, 36, W - 56, 150, DUV, colors.HexColor("#B9974F"), 1.2, 6)
    s.rect(40, 48, W - 80, 126, MEM, C_TEAL, 1.2, 5)
    s.rect(52, 60, W - 104, 102, colors.HexColor("#FBF8F3"), RULE, 0.8, 4)
    s.text(W / 2, 46, "HÜCRE DUVARI  —  kitin + β(1-3)-glukan  (insanda YOK)", 7.4, "Sans-Sb", fill=colors.HexColor("#8A6D22"))
    s.text(W / 2, 58, "HÜCRE ZARI  —  ergosterol  (insanda kolesterol)", 7.4, "Sans-Sb", fill=C_TEAL)
    s.text(W / 2, 76, "SİTOPLAZMA ve ÇEKİRDEK", 7.4, "Sans-Sb", fill=INK2)

    s.ellipse(W / 2, 112, 54, 30, colors.HexColor("#EDE6F2"), C_PLUM, 1.0)
    s.text(W / 2, 110, "DNA ve RNA", 7.4, "Sans-Sb", fill=C_PLUM)
    s.text(W / 2, 120, "sentezi", 7.0, "Sans", fill=INK)
    s.line(120, 150, 180, 150, colors.HexColor("#6B6B6B"), 1.6)
    s.line(302, 150, 362, 150, colors.HexColor("#6B6B6B"), 1.6)
    s.text(150, 146, "mikrotübül", 6.8, "Sans-Md", fill=INK2)
    s.text(332, 146, "mikrotübül", 6.8, "Sans-Md", fill=INK2)

    hed = [("Ekinokandinler", "β(1-3)-glukan sentazı bloke eder → duvar çöker", "gold", 44),
           ("Polienler (AmB, nistatin)", "Ergosterole bağlanıp zarda por açar → iyon kaçar", "teal", 58),
           ("Azoller", "14-α-demetilazı bloke eder → ergosterol yapılamaz", "acc", 96),
           ("Allilaminler (terbinafin)", "Skualen epoksidazı bloke eder → ergosterol yapılamaz", "acc", 110),
           ("Flusitozin", "5-FU'ya dönüşür → DNA ve RNA sentezi durur", "plum", 124),
           ("Griseofulvin", "Mikrotübüle bağlanır → mitoz durur", "ink", 150)]
    gw = (W - 10) / 2
    for i, (ad, ne, ton, y) in enumerate(hed):
        x = (i % 2) * (gw + 10)
        yy = 196 + (i // 2) * 27
        s.rect(x, yy, gw, 25, SOFT[ton], STRONG[ton], 0.8, 3)
        s.text(x + 7, yy + 10, ad, 7.4, "Sans-Sb", anchor="start", fill=STRONG[ton])
        s.text(x + 7, yy + 20, ne, 6.7, "Sans", anchor="start", fill=INK)
    return s.done()


@fig
def ergosterol_yolu():
    s = Sekil(214)
    s.text(W / 2, 13, "Ergosterol yolu ve iki ayrı blok", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Azoller ve allilaminler aynı hedefe (ergosterol) farklı basamaklardan vurur.", 7.2, "Sans-It", fill=INK2)

    ad = ["Asetil-CoA", "Skualen", "Lanosterol", "Ergosterol"]
    gw, gap = 96, 32
    x0 = (W - (4 * gw + 3 * gap)) / 2
    for i, a in enumerate(ad):
        x = x0 + i * (gw + gap)
        ton = "green" if i == 3 else "sand"
        s.rect(x, 40, gw, 30, SOFT[ton] if ton != "sand" else SAND, STRONG.get(ton, RULE), 1.0, 4)
        s.text(x + gw / 2, 59, a, 8.2, "Sans-Sb", fill=C_GREEN if i == 3 else INK)
        if i < 3:
            s.arrow(x + gw, 55, x + gw + gap, 55, C_INK, 1.2, 5)

    # enzim etiketleri (okun ustunde, tek satir)
    s.text(x0 + gw + gap / 2, 34, "skualen epoksidaz", 6.6, "Sans-Md", fill=C_ACC)
    s.text(x0 + 2 * (gw + gap) - gap / 2, 34, "14-α-demetilaz", 6.6, "Sans-Md", fill=C_ACC)

    s.rect(x0 + gw - 26, 92, 104, 32, SOFT["acc"], C_ACC, 1.0, 3)
    s.text(x0 + gw + 26, 105, "ALLİLAMİNLER", 7.4, "Sans-Sb", fill=C_ACC)
    s.text(x0 + gw + 26, 116, "terbinafin, naftifin, butenafin", 6.8, "Sans", fill=INK)
    s.arrow(x0 + gw + 26, 92, x0 + gw + 16, 72, C_ACC, 1.2, 5)

    s.rect(x0 + 2 * gw + gap - 14, 92, 118, 32, SOFT["acc"], C_ACC, 1.0, 3)
    s.text(x0 + 2 * gw + gap + 45, 105, "AZOLLER", 7.4, "Sans-Sb", fill=C_ACC)
    s.text(x0 + 2 * gw + gap + 45, 116, "imidazol + triazol", 6.8, "Sans", fill=INK)
    s.arrow(x0 + 2 * gw + gap + 45, 92, x0 + 2 * (gw + gap) - 12, 72, C_ACC, 1.2, 5)

    s.rect(x0 + 3 * (gw + gap) - 14, 92, 124, 32, SOFT["teal"], C_TEAL, 1.0, 3)
    s.text(x0 + 3 * (gw + gap) + 48, 105, "POLİENLER", 7.4, "Sans-Sb", fill=C_TEAL)
    s.text(x0 + 3 * (gw + gap) + 48, 116, "hazır ergosterole bağlanır", 6.8, "Sans", fill=INK)
    s.arrow(x0 + 3 * (gw + gap) + 48, 92, x0 + 3 * (gw + gap) + 48, 72, C_TEAL, 1.2, 5)

    s.rect(0, 134, W, 74, SOFT["gold"], C_GOLD, 0.8, 3)
    s.text(8, 147, "Farkı bir cümlede tutmak için", 7.8, "Sans-Sb", anchor="start", fill=C_GOLD)
    sat = ["Azol ve allilamin ergosterolün YAPILMASINI engeller: etki yavaştır, çoğunlukla fungistatiktir.",
           "Polien hazır ergosterole BAĞLANIR ve zarda delik açar: etki hızlıdır, fungisidaldir.",
           "Ekinokandin ise zara hiç dokunmaz, hücre DUVARINI hedefler; insanda hücre duvarı yoktur, bu yüzden en az toksik sınıftır.",
           "İnsan zarında kolesterol vardır: polienlerin ona da bir miktar bağlanması yan etkilerin kaynağıdır."]
    for i, t in enumerate(sat):
        s.text(8, 160 + i * 11.5, "• " + t, 7.0, "Sans", anchor="start", fill=INK)
    return s.done()


@fig
def flusitozin_yolu():
    s = Sekil(186)
    s.text(W / 2, 13, "Flusitozin: mantarın kendi enzimiyle zehre dönüşen ilaç", 9.4, "Sans-Sb")

    s.rect(0, 26, 116, 46, SOFT["sand"], RULE, 1.0, 4)
    s.text(58, 44, "Flusitozin (5-FC)", 7.8, "Sans-Sb", fill=INK)
    s.text(58, 56, "kan dolaşımında", 6.8, "Sans", fill=INK2)
    s.text(58, 65, "zararsız", 6.8, "Sans-It", fill=INK2)

    s.rect(132, 20, W - 132, 58, MEM, C_TEAL, 1.2, 4)
    s.text(140, 33, "MANTAR HÜCRESİ", 7.2, "Sans-Sb", anchor="start", fill=C_TEAL)
    s.text(140, 46, "Sitozin permeaz ilacı içeri alır.", 7.0, "Sans", anchor="start", fill=INK)
    s.text(140, 58, "İnsan hücresinde bu enzim YOKTUR:", 7.0, "Sans-Md", anchor="start", fill=C_ACC)
    s.text(140, 70, "ilaç insan hücresine giremez, seçicilik buradan gelir.", 7.0, "Sans", anchor="start", fill=INK)
    s.arrow(116, 49, 132, 49, C_INK, 1.2, 5)

    ad = [("5-FC", "hücre içinde"), ("5-FU", "sitozin deaminaz"), ("FdUMP", "timidilat sentaz BLOKE"),
          ("DNA sentezi durur", "fungistatik etki")]
    gw, gap = 104, 22
    x0 = (W - (4 * gw + 3 * gap)) / 2
    for i, (a, alt) in enumerate(ad):
        x = x0 + i * (gw + gap)
        ton = "plum" if i == 3 else "acc" if i else "sand"
        s.rect(x, 92, gw, 34, SOFT.get(ton, SAND), STRONG.get(ton, RULE), 1.0, 4)
        s.text(x + gw / 2, 106, a, 7.8, "Sans-Sb", fill=STRONG.get(ton, INK))
        s.text(x + gw / 2, 118, alt, 6.6, "Sans", fill=INK)
        if i < 3:
            s.arrow(x + gw, 109, x + gw + gap, 109, C_INK, 1.2, 5)

    s.rect(0, 136, W, 44, SOFT["teal"], C_TEAL, 0.9, 3)
    s.text(8, 149, "Neden amfoterisin B ile birlikte verilir?", 7.8, "Sans-Sb", anchor="start", fill=C_TEAL)
    s.text(8, 161, "Amfoterisin B zarda por açar; flusitozin hücreye daha çok girer. Etki sinerjiktir ve tek başına hızla gelişen",
           7.0, "Sans", anchor="start", fill=INK)
    s.text(8, 172, "flusitozin direnci azalır. Karşılığında flusitozinin kemik iliği baskılanması artabilir.",
           7.0, "Sans", anchor="start", fill=INK)
    return s.done()


@fig
def bos_gecisi():
    s = Sekil(214)
    s.text(W / 2, 13, "Hangi antifungal beyne ulaşır?", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Kan-beyin bariyeri sıkı bağlantılı endotelden yapılıdır: küçük, yağda çözünen ve proteine az bağlanan ilaç geçer.",
           7.2, "Sans-It", fill=INK2)

    grup = [("İYİ GEÇER", "green", ["Flukonazol (BOS/serum > 0,7)", "Flusitozin (bütün sıvı bölmelerine)",
                                    "Vorikonazol"]),
            ("SINIRLI / ÖZEL YOL", "gold", ["Amfoterisin B: geçişi zayıf;", "kriptokok menenjitinde",
                                            "intratekal verilebilir"]),
            ("GEÇMEZ", "acc", ["İtrakonazol (BOS/serum < 0,01)", "Ketokonazol (< 0,1)",
                               "Ekinokandinler (büyük molekül)"])]
    gw = (W - 2 * 12) / 3
    for i, (b, ton, sat) in enumerate(grup):
        x = i * (gw + 12)
        s.rect(x, 38, gw, 86, SOFT[ton], STRONG[ton], 1.0, 4)
        s.text(x + gw / 2, 54, b, 8.2, "Sans-Sb", fill=STRONG[ton])
        for j, t in enumerate(sat):
            s.text(x + gw / 2, 72 + j * 12, t, 7.0, "Sans", fill=INK)

    s.rect(0, 134, W, 74, SAND, RULE, 0.8, 3)
    s.text(8, 147, "BOS sıvısı plazmadan nasıl ayrılır?", 7.8, "Sans-Sb", anchor="start", fill=C_INK)
    sat = ["Osmolarite ve sodyum: plazmayla hemen hemen AYNI (BOS plazmadan daha yüksek osmolariteli değildir).",
           "Klor: plazmadan yaklaşık %15 YÜKSEK.",
           "Potasyum: plazmadan yaklaşık %40 DÜŞÜK.",
           "Glukoz: plazmadan yaklaşık %30 DÜŞÜK. Protein: çok daha düşük, bu yüzden proteine bağlanan ilaç BOS'ta serbest kalır."]
    for i, t in enumerate(sat):
        s.text(8, 160 + i * 11.5, "• " + t, 7.0, "Sans", anchor="start", fill=INK)
    return s.done()
