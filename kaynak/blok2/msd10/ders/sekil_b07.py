# -*- coding: utf-8 -*-
# Bolum 7 sekilleri: antikor egrileri, prozon fenomeni, tani algoritmalari
import math
from sekil import *

NT = colors.HexColor("#C9493B")
TP = colors.HexColor("#2F6F73")


@fig
def antikor_egrileri():
    s = Sekil(214)
    s.text(W / 2, 13, "İki test grubunun zaman içindeki davranışı", 9.4, "Sans-Sb")
    x0, x1, yb, yt = 48, 442, 140, 30
    s.line(x0, yb, x1, yb, GREY, 0.8)
    s.line(x0, yb, x0, yt, GREY, 0.8)
    s.text(x0 - 6, yt + 6, "antikor", 7.2, "Sans", anchor="end", fill=INK2)
    s.text(x0 - 6, yt + 15, "düzeyi", 7.2, "Sans", anchor="end", fill=INK2)

    # evre bantlari
    evre = [(0.00, 0.14, "Kuluçka", "#F0EDE6"), (0.14, 0.30, "Primer", "#F6E0DA"), (0.30, 0.50, "Sekonder", "#F7EBD4"),
            (0.50, 0.78, "Latent", "#E2EDEE"), (0.78, 1.00, "Tedaviden sonra", "#E6F0E9")]
    for a, b, ad, c in evre:
        xa, xb = x0 + (x1 - x0) * a, x0 + (x1 - x0) * b
        s.rect(xa, yb + 3, xb - xa, 14, colors.HexColor(c), None, r=2)
        s.text((xa + xb) / 2, yb + 13, ad, 7.0, "Sans-Md", fill=INK)

    def egri(pts, col, sw=1.8, dash=None):
        cmds = []
        for i in range(len(pts) - 1):
            (ax, ay), (bx, by) = pts[i], pts[i + 1]
            n = max(2, int((bx - ax) * 80))
            for j in range(n + 1):
                u = j / n; w_ = u * u * (3 - 2 * u)          # yumusak gecis
                px = ax + (bx - ax) * u; py = ay + (by - ay) * w_
                cmds.append(("M" if not cmds else "L", x0 + (x1 - x0) * px, yb - (yb - yt) * py))
        s.path(cmds, None, col, sw, dash=dash)

    # nontreponemal: 2-3 haftada cikar, sekonderde tepe, latentte duser, tedaviden sonra negatiflesir
    egri([(0.10, 0.02), (0.22, 0.42), (0.38, 0.95), (0.55, 0.72), (0.74, 0.55), (0.80, 0.50), (0.92, 0.06), (1.0, 0.03)], NT)
    # treponemal: sankrdan 1-2 hafta sonra cikar, omur boyu pozitif kalir
    egri([(0.12, 0.02), (0.22, 0.60), (0.34, 0.80), (0.60, 0.82), (1.0, 0.80)], TP)

    s.text(x0 + (x1 - x0) * 0.40, yb - (yb - yt) * 0.95 - 8, "Nontreponemal (VDRL, RPR)", 7.6, "Sans-Md", fill=NT)
    s.text(x1 - 4, yb - (yb - yt) * 0.80 - 8, "Treponemal (TPHA, FTA-ABS, EIA)", 7.6, "Sans-Md", anchor="end", fill=TP)
    xt = x0 + (x1 - x0) * 0.80
    s.line(xt, yt - 4, xt, yb, INK2, 0.9, dash=(2, 2))
    s.text(xt, yt - 8, "tedavi", 7.4, "Sans-Sb", fill=INK2)

    s.box(0, 160, 234, 48, "Neden biri düşer, öteki düşmez?",
          ("Nontreponemal test, yıkılan hücrelerin lipitlerine karşı antikoru ölçer: iltihap bitince azalır.",
           "Treponemal test bakterinin kendi antijenlerine karşı antikoru ölçer; bellek yanıtı ömür boyu kalır."), "sand")
    s.box(248, 160, 234, 48, "Bu yüzden",
          ("Tedavi yanıtı yalnız nontreponemal titreyle izlenir (dört kat düşüş).",
           "Treponemal test pozitifliği 'şu anda hasta' demek değildir."), "teal")
    return s.done()


@fig
def prozon():
    s = Sekil(168)
    s.text(W / 2, 13, "Prozon fenomeni: antikor fazlaysa test negatif görünür", 9.4, "Sans-Sb")
    ad = [("Antikor çok fazla", "Her antijen ayrı bir antikorla\nkaplanır; köprü kurulmaz.", "Kümelenme yok:\nYALANCI NEGATİF", NT),
          ("Uygun oran (sulandırma sonrası)", "Antikorlar antijenleri birbirine\nbağlar, ağ oluşur.", "Kümelenme var:\nPOZİTİF", C_GREEN),
          ("Antikor az (erken dönem)", "Ağ kuracak kadar antikor yok.", "Kümelenme yok:\nGERÇEK NEGATİF", GREY)]
    pw = (W - 2 * 10) / 3
    for i, (b, g, son, col) in enumerate(ad):
        x = i * (pw + 10); cx = x + pw / 2
        s.rect(x, 24, pw, 124, colors.HexColor("#FDFCFA"), RULE, 0.7, 4)
        s.text(cx, 38, b, 8.0, "Sans-Sb")
        yc = 72
        if i == 0:
            for j, (ax, ay) in enumerate([(-34, 0), (-8, -12), (16, 4), (36, -8)]):
                s.circle(cx + ax, yc + ay, 5.5, SOFT["gold"], C_GOLD, 0.9)
                for k in range(4):
                    a = math.radians(45 + k * 90)
                    s.line(cx + ax + 5.5 * math.cos(a), yc + ay + 5.5 * math.sin(a), cx + ax + 11 * math.cos(a), yc + ay + 11 * math.sin(a), NT, 1.0)
        elif i == 1:
            poz = [(-30, -6), (-6, 6), (18, -6), (38, 6)]
            for ax, ay in poz:
                s.circle(cx + ax, yc + ay, 5.5, SOFT["gold"], C_GOLD, 0.9)
            for j in range(len(poz) - 1):
                s.line(cx + poz[j][0] + 5, yc + poz[j][1], cx + poz[j + 1][0] - 5, yc + poz[j + 1][1], C_GREEN, 1.4)
        else:
            for ax, ay in [(-30, 0), (0, -8), (26, 6)]:
                s.circle(cx + ax, yc + ay, 5.5, SOFT["gold"], C_GOLD, 0.9)
            s.line(cx - 25, yc, cx - 6, yc - 8, GREY, 1.0)
        for j, sat in enumerate(g.split("\n")):
            s.text(cx, 100 + j * 9.4, sat, 7.2, "Sans", fill=INK2)
        for j, sat in enumerate(son.split("\n")):
            s.text(cx, 124 + j * 9.6, sat, 7.6, "Sans-Sb", fill=col)
    s.text(W / 2, 162, "Sarı daire: antijen (kardiyolipin taneciği) · çizgi: antikor", 7.2, "Sans-It", fill=INK2)
    return s.done()


@fig
def algoritmalar():
    s = Sekil(238)
    s.text(W / 2, 13, "Sifiliz tanı algoritmaları", 9.4, "Sans-Sb")
    for k in range(2):
        x = k * 250
        s.rect(x, 22, 232, 208, colors.HexColor("#FDFCFA"), RULE, 0.8, 4)
        s.text(x + 116, 38, "Geleneksel algoritma" if k == 0 else "Ters (tersine) algoritma", 8.8, "Sans-Sb",
               fill=C_ACC if k == 0 else C_TEAL)
        t = "teal" if k else "acc"
        if k == 0:
            s.box(x + 46, 48, 140, 24, "", ("1. Kantitatif RPR ya da VDRL",), t, bsize=7.6)
            s.arrow(x + 80, 72, x + 80, 86, INK2, 1.0, 5); s.arrow(x + 152, 72, x + 152, 86, INK2, 1.0, 5)
            s.text(x + 74, 82, "pozitif", 7.0, "Sans", anchor="end", fill=INK2)
            s.text(x + 158, 82, "negatif", 7.0, "Sans", anchor="start", fill=INK2)
            s.box(x + 20, 88, 114, 24, "", ("2. TPHA / TP-PA ile doğrula",), t, bsize=7.6)
            s.box(x + 142, 88, 86, 24, "", ("Sifiliz olası değil",), "sand", bsize=7.6)
            s.arrow(x + 50, 112, x + 50, 126, INK2, 1.0, 5); s.arrow(x + 108, 112, x + 108, 126, INK2, 1.0, 5)
            s.box(x + 10, 128, 80, 32, "", ("Pozitif: sifiliz", "(şimdiki ya da geçirilmiş)"), "plum", bsize=7.4)
            s.box(x + 96, 128, 80, 32, "", ("Negatif: yalancı", "pozitiflik"), "sand", bsize=7.4)
            s.box(x + 10, 172, 212, 50, "Sınırı",
                  ("Erken primer dönemde nontreponemal test henüz negatif olabilir; bu olgular kaçar.",
                   "Ucuzdur ve hastalık etkinliğini doğrudan gösterir."), "sand", bsize=7.2)
        else:
            s.box(x + 46, 48, 140, 24, "", ("1. EIA / CIA (treponemal)",), t, bsize=7.6)
            s.arrow(x + 80, 72, x + 80, 86, INK2, 1.0, 5); s.arrow(x + 152, 72, x + 152, 86, INK2, 1.0, 5)
            s.text(x + 74, 82, "pozitif", 7.0, "Sans", anchor="end", fill=INK2)
            s.text(x + 158, 82, "negatif", 7.0, "Sans", anchor="start", fill=INK2)
            s.box(x + 16, 88, 118, 24, "", ("2. Kantitatif RPR / VDRL",), t, bsize=7.6)
            s.box(x + 142, 88, 86, 24, "", ("Sifiliz olası değil",), "sand", bsize=7.6)
            s.arrow(x + 44, 112, x + 44, 126, INK2, 1.0, 5); s.arrow(x + 112, 112, x + 112, 126, INK2, 1.0, 5)
            s.box(x + 8, 128, 72, 32, "", ("Pozitif:", "sifiliz"), "plum", bsize=7.4)
            s.box(x + 86, 128, 92, 32, "", ("Negatif: ikinci", "treponemal test (TP-PA)"), t, bsize=7.4)
            s.box(x + 10, 172, 212, 50, "Sınırı",
                  ("Erken dönemde daha duyarlıdır, tedavi edilmiş eski enfeksiyonları da yakalar.",
                   "Yalancı pozitifliği daha çoktur; etkinlik için yine nontreponemal test gerekir."), "sand", bsize=7.2)
    return s.done()
