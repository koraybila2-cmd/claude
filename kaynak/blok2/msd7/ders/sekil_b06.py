# -*- coding: utf-8 -*-
# Bolum 6 sekilleri: enterik invaziv bakteriler
from sekil import *

@fig
def tifo_zaman():
    s = Sekil(326)
    s.title("Tifo (enterik ateş): hafta hafta klinik, bakteri ve en uygun tanı örneği")
    x0 = 108; cw = (W - x0 - 4) / 4.0
    X = lambda w: x0 + w * cw
    for i in range(4):
        s.rect(x0 + i * cw + 1, 22, cw - 2, 16, SOFT["teal"], C_TEAL, 0.8, r=3)
        s.text(x0 + i * cw + cw / 2, 33.5, f"{i + 1}. hafta", 8, "Sans-Sb", "middle", C_TEAL)
    top, bot = 48, 112
    Yt = lambda T: bot - (T - 36.5) * (bot - top) / 4.0
    s.text(4, 62, "Ateş", 8.4, "Sans-Sb", "start", INK)
    for T in (37, 38, 39, 40):
        s.line(x0, Yt(T), W - 4, Yt(T), RULE, 0.5, (2, 2))
        s.text(x0 - 4, Yt(T) + 2.4, f"{T} °C", 6.6, "Sans", "end", GREY)
    pts = [(0, 37.2), (0.18, 37.2), (0.18, 38.0), (0.42, 38.0), (0.42, 38.7), (0.66, 38.7), (0.66, 39.3), (0.95, 39.3), (1.0, 39.6), (1.5, 40.0), (2, 39.8), (3, 39.6), (3.35, 39.0), (3.7, 38.0), (4, 37.2)]
    s.path([("M", X(pts[0][0]), Yt(pts[0][1]))] + [("L", X(a), Yt(b)) for a, b in pts[1:]], None, C_ACC, 1.8)
    s.text(X(0.55), Yt(37.2) + 1, "basamak basamak yükselir", 6.8, "Sans-It", "start", C_ACC)
    s.text(X(2.5), Yt(40.0) - 2, "plato", 6.8, "Sans-It", "middle", C_ACC)
    def satir(y, ad, hh, metinler, tone):
        s.text(4, y + 10, ad, 8.4, "Sans-Sb", "start", INK)
        for i, m in enumerate(metinler):
            s.rect(x0 + i * cw + 1, y, cw - 2, hh, SOFT[tone], STRONG[tone], 0.6, r=3)
            s.para(x0 + i * cw + 5, y + 9.5, m, cw - 10, 6.6, "Sans", "start", INK2, 7.9)
    satir(120, "Klinik", 50, ["Basamaklı ateş, baş ağrısı, halsizlik; erişkinde kabızlık", "Gövdede gül lekeleri, dalak büyür; ateşe göre yavaş nabız", "Bağırsak kanaması ve delinme riski (Peyer plağı ülserleri)", "İyileşme; nüks ya da taşıyıcılık"], "sand")
    satir(176, "Bakteri nerede?", 50, ["Kana geçer (1. bakteriyemi); karaciğer, dalak, kemik iliğine yerleşir", "Orada çoğalır; 2. bakteriyemi; safra kesesine, oradan bağırsağa", "Peyer plaklarında nekroz ve ülser", "Bir kısmında safra kesesinde kalır (taşıyıcılık)"], "plum")
    s.text(4, 242, "En uygun tanı örneği", 8.4, "Sans-Sb", "start", INK)
    def bar(y, ad, segs):
        s.text(x0 - 4, y + 8.6, ad, 7.6, "Sans", "end", INK2)
        for a, b, tone in segs:
            s.rect(X(a), y, (b - a) * cw, 11, tone, None, r=2)
    DK, MD, LT = C_ACC, colors.HexColor("#D9917F"), colors.HexColor("#EFC9BE")
    TK, TM = C_TEAL, colors.HexColor("#8DB7BA")
    bar(248, "Kan kültürü", [(0, 1, DK), (1, 2, MD), (2, 3, LT)])
    bar(263, "Kemik iliği kültürü", [(0, 4, TM)])
    bar(278, "Widal (antikor)", [(1.6, 2.4, LT), (2.4, 3.2, MD), (3.2, 4, DK)])
    bar(293, "Dışkı kültürü", [(1, 2, LT), (2, 3, MD), (3, 4, DK)])
    bar(308, "İdrar kültürü", [(1, 3, LT)])
    s.text(W - 4, 242, "koyu = en sık pozitif dönem", 6.6, "Sans-It", "end", GREY)
    return s.done()

@fig
def tifo_patogenez():
    s = Sekil(258)
    s.title("Salmonella Typhi vücutta nereye gider? Dokuz basamak")
    bw = 104; gap = (W - 4 * bw) / 3.0; h = 56
    r1 = [("1  Ağız", "Kirli su ya da besinle alınır", "sand"), ("2  Mide", "Asidi geçen bakteri ince bağırsağa ulaşır", "sand"),
          ("3  İleum", "M hücresi → Peyer plağı; T3SS ile hücreye girer", "teal"), ("4  Makrofaj", "Hücre içinde yaşar; Vi kapsülü gizler", "teal")]
    for i, (a, b, t) in enumerate(r1):
        x = i * (bw + gap); s.box(x, 24, bw, h, a, [b], t, 8.8, 7.2)
        if i < 3: s.arrow(x + bw, 24 + h / 2, x + bw + gap, 24 + h / 2, INK2, 1.1, 5)
    bw2 = 84; gap2 = (W - 5 * bw2) / 4.0
    r2 = [("5  Lenf düğümü", "Mezenterik lenf düğümlerine ulaşır", "plum"), ("6  Kan", "1. bakteriyemi; ateş başlar", "acc"),
          ("7  RES", "Karaciğer, dalak, kemik iliği: çoğalma", "acc"), ("8  Safra kesesi", "2. bakteriyemi; safraya geçiş", "gold"),
          ("9  Bağırsak", "Peyer plağı nekrozu; dışkıyla atılım", "gold")]
    y2 = 118
    for i, (a, b, t) in enumerate(r2):
        x = i * (bw2 + gap2); s.box(x, y2, bw2, h, a, [b], t, 8.4, 7.0)
        if i < 4: s.arrow(x + bw2, y2 + h / 2, x + bw2 + gap2, y2 + h / 2, INK2, 1.1, 5)
    x4 = 3 * (bw + gap) + bw / 2
    s.elbow([(x4, 24 + h), (x4, 100), (bw2 / 2, 100), (bw2 / 2, y2)], INK2, 1.1, 5)
    s.text(W / 2 - 40, 97, "yayılma", 7, "Sans-It", "middle", GREY)
    s.rect(0, 190, W, 56, SOFT["sand"], GREY, 0.8, r=5)
    s.text(8, 204, "Tifo dışı Salmonella (S. Enteritidis, S. Typhimurium) ise başka bir yol izler:", 8.2, "Sans-Sb", "start", INK)
    s.para(8, 217, "Bakteri ileum ve kolon duvarında (lamina propria) kalır; nötrofil akışı ve iltihap oluşur → lökositli, bazen kanlı ishal. Kana geçiş nadirdir ve esas olarak risk gruplarında (bağışıklık baskısı, orak hücreli anemi, damar grefti, protez) görülür.", W - 16, 7.6, "Sans", "start", INK2, 9.8)
    return s.done()

@fig
def ecoli_tipleri():
    s = Sekil(246)
    s.title("Diyare yapan E. coli patotipleri: bağırsak hücresinde ne yaparlar?")
    n = 5; g = 6; pw = (W - (n - 1) * g) / n
    info = [("ETEC", "teal", "Toksin (LT, ST) → cAMP/cGMP ↑", "Sulu ishal; seyyah ishali, bebek ishali"),
            ("EPEC", "gold", "Tutunma-silinme (A/E) lezyonu; mikrovillus kaybı", "Bebek ishali (<2 yaş); uzayan sulu ishal"),
            ("EIEC", "plum", "Hücreye girer, çoğalır, yan hücreye geçer", "Dizanteri (Shigella benzeri)"),
            ("EHEC", "acc", "A/E lezyonu + Shiga toksin (kana geçer)", "Kanlı ishal → HÜS"),
            ("EAEC", "ink", "Mukusta “üst üste tuğla” gibi yapışır", "Uzayan ishal; çocuk, seyyah, HIV")]
    for k, (ad, tone, mek, kli) in enumerate(info):
        x0 = k * (pw + g); cx = x0 + pw / 2
        s.rect(x0, 22, pw, 16, SOFT[tone], STRONG[tone], 0.8, r=3)
        s.text(cx, 33.5, ad, 8.8, "Sans-Sb", "middle", STRONG[tone])
        # bagirsak hucresi
        s.rect(x0 + 2, 104, pw - 4, 24, SOFT["sand"], GREY, 0.8, r=3)
        if k == 0: s.text(cx, 142, "bağırsak hücresi", 6.4, "Sans-It", "middle", GREY)
        skip = (cx - 15, cx + 15) if ad in ("EPEC", "EHEC") else None
        xv = x0 + 5
        while xv < x0 + pw - 5:
            if not (skip and skip[0] < xv < skip[1]):
                s.line(xv, 98, xv, 104, GREY, 0.9)
            xv += 4.4
        def cubuk(bx, by, col=STRONG[tone]):
            s.ellipse(bx, by, 10, 4.6, SOFT[tone], col, 1.0)
        if ad == "ETEC":
            cubuk(cx - 8, 84)
            for dx in (-14, -8, -2): s.line(cx + dx, 88.5, cx + dx, 98, STRONG[tone], 0.6)
            for dx in (8, 15): s.circle(cx + dx, 80 + (dx - 8) * 0.6, 1.8, C_ACC, None)
            s.arrow(cx + 12, 86, cx + 18, 110, C_ACC, 0.8, 4)
            for dx in (-14, 22): s.arrow(x0 + pw / 2 + dx, 104, x0 + pw / 2 + dx, 68, colors.HexColor("#4D8FB5"), 0.8, 4, (2, 1.5))
            s.text(cx + 4, 62, "su ↑", 6.8, "Sans-Sb", "middle", colors.HexColor("#4D8FB5"))
        elif ad == "EPEC":
            cubuk(cx, 91)
            s.path([("M", cx - 14, 104), ("L", cx - 10, 96), ("L", cx + 10, 96), ("L", cx + 14, 104)], SOFT["sand"], GREY, 0.8, close=True)
            s.text(cx, 118, "kaide", 6.2, "Sans-It", "middle", GREY)
        elif ad == "EIEC":
            s.ellipse(cx - 10, 117, 9, 4.2, SOFT[tone], STRONG[tone], 1.0)
            s.ellipse(cx + 8, 112, 8, 4, SOFT[tone], STRONG[tone], 1.0)
            s.arrow(cx + 14, 118, x0 + pw + 1, 118, STRONG[tone], 0.9, 4)
            cubuk(cx - 2, 82); s.arrow(cx - 2, 88, cx - 8, 108, STRONG[tone], 0.8, 4, (2, 1.5))
        elif ad == "EHEC":
            cubuk(cx, 91)
            s.path([("M", cx - 14, 104), ("L", cx - 10, 96), ("L", cx + 10, 96), ("L", cx + 14, 104)], SOFT["sand"], GREY, 0.8, close=True)
            for dy in (112, 119): s.circle(cx + 3, dy, 1.9, C_ACC, None)
            s.arrow(cx + 3, 124, cx + 3, 150, C_ACC, 1.0, 4)
            s.line(x0 + 4, 156, x0 + pw - 4, 156, colors.HexColor("#C0392B"), 2.2)
            s.text(cx, 167, "kan → böbrek", 6.6, "Sans-Sb", "middle", C_ACC)
        elif ad == "EAEC":
            s.rect(x0 + 4, 86, pw - 8, 10, colors.HexColor("#DCD3EA"), None, r=3)
            for r_, y_ in enumerate((79, 90)):
                for q in range(3): s.ellipse(cx - 18 + q * 18 + (r_ * 9 - 5), y_, 8, 3.6, SOFT[tone], STRONG[tone], 0.9)
            s.text(cx, 112, "mukus", 6, "Sans-It", "middle", GREY)
        yy = 176 if ad != "EHEC" else 176
        s.para(x0 + 1, yy, mek, pw - 2, 7.2, "Sans-Sb", "start", INK, 8.7)
        s.para(x0 + 1, yy + 36, kli, pw - 2, 7.0, "Sans", "start", INK2, 8.4)
    return s.done()

@fig
def hus_zinciri():
    s = Sekil(236)
    s.title("EHEC'ten HÜS'e: toksinin bağırsaktan böbreğe yolculuğu")
    bw = 104; gap = (W - 4 * bw) / 3.0; h = 48
    ya = 72
    r1 = [("Kaynak", "Az pişmiş kıyma, çiğ süt, yeşil yaprak, su", "sand"), ("EHEC kolonda", "A/E lezyonuyla tutunur", "teal"),
          ("Shiga toksin (Stx)", "Bakteri tarafından salgılanır", "acc"), ("Kanlı ishal", "Yaklaşık 3-4 gün sonra", "acc")]
    for i, (a, b, t) in enumerate(r1):
        x = i * (bw + gap); s.box(x, ya, bw, h, a, [b], t, 8.6, 7.2)
        if i < 3: s.arrow(x + bw, ya + h / 2, x + bw + gap, ya + h / 2, INK2, 1.1, 5)
    xc = 2 * (bw + gap)
    s.box(xc - 30, 20, bw + 60, 34, "Antibiyotik", ["toksin genini taşıyan faj uyarılır → daha çok toksin (önerilen mekanizma)"], "white", 8.0, 6.8, dash=(3, 2))
    s.arrow(xc + bw / 2, 54, xc + bw / 2, ya, C_ACC, 1.0, 4, (3, 2))
    r2 = [("Kana geçer", "Gb3 taşıyan böbrek endotel hücresine tutunur", "plum"), ("Hücre içinde", "Ribozomu bozar; protein sentezi durur", "plum"),
          ("Endotel hasarı", "Mikrotrombüsler; kırmızı hücre parçalanır", "plum"), ("HÜS", "Hemolitik anemi + trombositopeni + akut böbrek yetmezliği", "ink")]
    y2 = 146
    for i, (a, b, t) in enumerate(r2):
        x = i * (bw + gap); s.box(x, y2, bw, 58 if i == 3 else h + 6, a, [b], t, 8.6, 7.0)
        if i < 3: s.arrow(x + bw, y2 + 27, x + bw + gap, y2 + 27, INK2, 1.1, 5)
    x4 = 3 * (bw + gap) + bw / 2
    s.elbow([(x4, ya + h), (x4, 132), (bw / 2, 132), (bw / 2, y2)], INK2, 1.1, 5)
    s.text(W / 2, 129, "dolaşım", 7, "Sans-It", "middle", GREY)
    s.text(W / 2, 224, "Bu yüzden EHEC enfeksiyonunda antibiyotik ve antimotilite ilaç verilmez; tedavi sıvı ve destektir.", 7.6, "Sans-It", "middle", GREY)
    return s.done()
