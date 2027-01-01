# -*- coding: utf-8 -*-
# Bolum 8 sekilleri: HIV viryonu, genom haritasi, replikasyon dongusu ve kisitlama faktorleri
import math
from sekil import *

ZAR = colors.HexColor("#CFE3E6")
KAP = colors.HexColor("#E7CBD6")
RNA = colors.HexColor("#C9493B")


@fig
def hiv_virion():
    s = Sekil(214)
    s.text(W / 2, 13, "HIV viryonunun yapısı", 9.4, "Sans-Sb")
    cx, cy, R = 150, 112, 78
    # zarf
    s.circle(cx, cy, R, ZAR, C_TEAL, 1.4)
    s.circle(cx, cy, R - 7, colors.HexColor("#FBF7F2"), C_TEAL, 0.8)
    # dikenler
    for a in range(0, 360, 24):
        r = math.radians(a)
        x1, y1 = cx + R * math.cos(r), cy + R * math.sin(r)
        x2, y2 = cx + (R + 11) * math.cos(r), cy + (R + 11) * math.sin(r)
        s.line(x1, y1, x2, y2, C_TEAL, 1.2)
        s.circle(x2, y2, 3.4, C_TEAL, None)
    # koni kapsid
    koni = [("M", cx - 26, cy + 46), ("L", cx + 26, cy + 46), ("L", cx + 12, cy - 40), ("L", cx - 6, cy - 40)]
    s.path(koni, KAP, C_PLUM, 1.2, close=True)
    # iki RNA ipligi + enzimler
    for dx in (-8, 6):
        pts = [("M", cx + dx, cy + 38)]
        for i in range(1, 31):
            t = i / 30
            pts.append(("L", cx + dx + 6 * math.sin(t * 9), cy + 38 - t * 72))
        s.path(pts, None, RNA, 1.1)
    for x, y, lab in ((cx - 18, cy + 20, "RT"), (cx + 16, cy + 28, "IN"), (cx - 2, cy - 16, "PR")):
        s.circle(x, y, 7.5, colors.white, C_GOLD, 0.9); s.text(x, y + 2.6, lab, 6.2, "Sans-Md", fill=INK)

    def et(ax, ay, bx, by, s1, s2, col=INK2, anc="start"):
        s.line(ax, ay, bx, by, GREY, 0.6)
        s.text(bx + (3 if anc == "start" else -3), by - 1, s1, 7.6, "Sans-Md", anchor=anc, fill=col)
        s.text(bx + (3 if anc == "start" else -3), by + 8.6, s2, 6.9, "Sans", anchor=anc, fill=INK2)

    et(cx + R + 10, cy - 52, 250, 44, "gp120", "CD4'e tutunur (env geni)", C_TEAL)
    et(cx + R - 2, cy - 30, 250, 72, "gp41", "zarla kaynaşmayı sağlar (env)", C_TEAL)
    et(cx + R - 9, cy, 250, 100, "matriks p17", "füzyon ve penetrasyon (gag)", INK2)
    et(cx + 22, cy - 26, 250, 128, "kapsid p24", "kor proteini (gag)", C_PLUM)
    et(cx + 8, cy + 6, 250, 156, "iki pozitif polariteli tek iplikli RNA", "nükleokapsid p7 ile paketlenir (gag)", RNA)
    et(cx + 20, cy + 30, 250, 184, "RT · IN · PR", "pol geninin üç enzimi", colors.HexColor("#8A6518"))
    return s.done()


@fig
def hiv_genom():
    s = Sekil(186)
    s.text(W / 2, 13, "HIV genomu: dokuz gen, üç grup", 9.4, "Sans-Sb")
    y = 34
    gen = [("5' LTR", 36, "sand"), ("gag", 54, "plum"), ("pol", 74, "plum"), ("vif", 32, "gold"), ("vpr", 30, "gold"),
           ("vpu", 30, "gold"), ("env", 62, "plum"), ("nef", 34, "gold"), ("3' LTR", 36, "sand")]
    x = 16
    for ad, w, t in gen:
        s.rect(x, y, w, 22, SOFT[t], STRONG[t], 1.0, 3)
        s.text(x + w / 2, y + 15, ad, 8.0, "Sans-Sb", fill=STRONG[t] if t != "sand" else INK)
        x += w + 4
    # tat ve rev: iki ekzon
    for ad, xa, xb in (("tat", 206, 330), ("rev", 214, 344)):
        yy = y + 30 if ad == "tat" else y + 48
        s.rect(xa, yy, 26, 14, SOFT["teal"], C_TEAL, 0.9, 2); s.text(xa + 13, yy + 10, ad, 7.0, "Sans-Sb", fill=C_TEAL)
        s.rect(xb, yy, 26, 14, SOFT["teal"], C_TEAL, 0.9, 2); s.text(xb + 13, yy + 10, ad, 7.0, "Sans-Sb", fill=C_TEAL)
        s.line(xa + 26, yy + 7, xb, yy + 7, C_TEAL, 0.7, dash=(2, 2))
    s.text(380, y + 41, "iki ekzonlu", 7.0, "Sans-It", anchor="start", fill=C_TEAL)

    s.box(0, 112, 152, 70, "Yapısal genler (3)",
          ("gag: matriks p17, kapsid p24, nükleokapsid p7",
           "pol: proteaz, revers transkriptaz, integraz",
           "env: gp160 → gp120 + gp41"), "plum", bsize=7.2)
    s.box(164, 112, 152, 70, "Düzenleyici genler (2)",
          ("tat: transkripsiyonu başlatır ve DNA'nın uzamasını sağlar",
           "rev: mRNA üretimini düzenler, kesilmemiş transkriptleri çekirdekten çıkarır"), "teal", bsize=7.2)
    s.box(328, 112, 154, 70, "Aksesuar genler (4)",
          ("nef: MHC-I, MHC-II ve CD4 ekspresyonunu azaltır", "vif: APOBEC3G'yi yıktırır",
           "vpr: kompleksi çekirdeğe taşır", "vpu (yalnız HIV-1) · vpx (yalnız HIV-2)"), "gold", bsize=7.2)
    return s.done()


@fig
def hiv_dongu():
    s = Sekil(258)
    s.text(W / 2, 13, "HIV replikasyonu ve konağın kısıtlama faktörleri", 9.4, "Sans-Sb")
    # hucre
    s.rect(12, 24, 458, 178, colors.HexColor("#FBF7F2"), RULE, 1.0, 8)
    s.text(22, 38, "Konak hücre (CD4+ T hücresi, makrofaj, mikroglia)", 7.6, "Sans-Md", anchor="start", fill=INK2)
    s.ellipse(392, 102, 62, 44, colors.HexColor("#EDE9F2"), C_INK, 1.0)
    s.text(392, 104, "çekirdek", 7.6, "Sans-Md", fill=C_INK)

    ad = [("1. Tutunma", "gp120 → CD4\n+ CCR5 ya da CXCR4", 30, 54),
          ("2. Füzyon ve giriş", "gp41 zarları kaynaştırır", 30, 104),
          ("3. Soyulma", "kapsid açılır", 30, 152),
          ("4. Ters transkripsiyon", "RNA → cDNA → çift iplikli DNA", 176, 54),
          ("5. Çekirdeğe taşınma", "matriks p17, Vpr, integraz", 176, 104),
          ("6. İntegrasyon", "integraz → provirüs", 176, 152)]
    for b, g, x, y in ad:
        s.text(x, y, b, 8.0, "Sans-Sb", anchor="start", fill=C_TEAL)
        for j, sat in enumerate(g.split("\n")):
            s.text(x, y + 10.6 + j * 9, sat, 7.0, "Sans", anchor="start", fill=INK2)
    s.text(306, 166, "7. Transkripsiyon (tat, rev)", 8.0, "Sans-Sb", anchor="start", fill=C_TEAL)
    s.text(306, 179, "8. Toplanma ve tomurcuklanma", 8.0, "Sans-Sb", anchor="start", fill=C_TEAL)
    s.text(306, 192, "9. Olgunlaşma: proteaz keser", 8.0, "Sans-Sb", anchor="start", fill=C_TEAL)

    kf = [("TRIM5α", "kapsidin soyulmasını engeller", "—", "plum"),
          ("APOBEC3G", "yeni cDNA'da sitozini urasile çevirir:\nG→A hipermutasyonu", "Vif yıktırır", "gold"),
          ("SAMHD1", "dNTP havuzunu boşaltır: ters\ntranskripsiyon durur", "Vpx bozar (HIV-2)", "teal"),
          ("Tetherin", "olgun viryonu hücre yüzeyine bağlar:\nsalınım durur", "Vpu bozar (HIV-1)", "acc")]
    x0 = 0; cw = (W - 3 * 8) / 4
    for i, (ad_, g, karsi, t) in enumerate(kf):
        x = x0 + i * (cw + 8)
        s.rect(x, 212, cw, 46, SOFT[t], STRONG[t], 1.0, 4)
        s.text(x + cw / 2, 226, ad_, 8.2, "Sans-Sb", fill=STRONG[t])
        for j, sat in enumerate(g.split("\n")):
            s.text(x + cw / 2, 236 + j * 8.4, sat, 6.8, "Sans", fill=INK2)
        s.text(x + cw / 2, 254, "virüsün yanıtı: " + karsi, 6.8, "Sans-Md", fill=INK)
    return s.done()
