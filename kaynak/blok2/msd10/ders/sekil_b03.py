# -*- coding: utf-8 -*-
# Bolum 3 sekilleri: gonokok yuzeyi, hucre zarflari, klamidya dongusu, PIH yayilimi
import math
from sekil import *

HUCRE = colors.HexColor("#F7E3DA")
ZAR = colors.HexColor("#D9A441")
DZAR = colors.HexColor("#2F6F73")
PG = colors.HexColor("#8C4A6B")
SITO = colors.HexColor("#F3F6FA")


def _no(s, x, y, n, renk=INK):
    s.circle(x, y, 7.2, renk, colors.white, 0.8)
    s.text(x, y + 2.9, str(n), 8.2, "Sans-Sb", fill=colors.white)


@fig
def gonokok_yuzeyi():
    s = Sekil(236)
    w = 276
    # konak hucresi
    s.rect(6, 4, w, 34, HUCRE, ACC, 1.0, 4)
    s.text(6 + w / 2, 24, "Konak epitel hücresi", 8.6, "Sans-Sb")
    # pili
    for x in (30, 58, 196, 252):
        s.path([("M", x, 112), ("Q", x + 7, 92, x, 76), ("Q", x - 7, 58, x, 39)], None, C_PLUM, 1.7)
    # bakteri zarfi
    s.rect(6, 176, w, 54, SITO, None, r=0)
    s.rect(6, 122, w, 46, colors.HexColor("#FDFBF6"), None, r=0)
    s.rect(6, 112, w, 10, DZAR, None, r=0)          # dis membran
    s.rect(6, 138, w, 4, PG, None, r=0)             # ince peptidoglikan
    s.rect(6, 168, w, 9, ZAR, None, r=0)            # ic membran
    s.text(12, 159, "Periplazmik aralık", 7.6, "Sans-Md", "start", INK2)
    s.text(12, 133, "ince peptidoglikan", 7.0, "Sans", "start", PG)
    s.text(6 + w / 2, 206, "Gonokokun sitoplazması", 8.2, "Sans-Md", fill=INK2)
    # LOS tuyleri
    for i in range(20):
        xx = 82 + i * 4.4
        s.line(xx, 112, xx + (1.6 if i % 2 else -1.6), 102, GOLD, 0.9)
    # Opa yumrulari
    for x in (182, 211, 224, 239): s.ellipse(x, 109, 5.5, 5.5, ACC, colors.white, 0.6)
    # Por kanali
    for x in (104, 156):
        s.rect(x - 7, 109, 5, 16, INK2, colors.white, 0.5, 1); s.rect(x + 2, 109, 5, 16, INK2, colors.white, 0.5, 1)
    # Rmp
    s.ellipse(117, 120, 4.2, 4.2, C_GREEN, colors.white, 0.6)
    # beta laktamaz
    for x in (128, 168, 214, 250):
        s.path([("M", x, 154), ("L", x + 6, 150), ("Q", x + 1, 144, x - 5, 148), ("Q", x - 9, 154, x - 5, 160), ("Q", x + 1, 164, x + 6, 158)], ACC, ACC, 0.8, close=True)
    # IgA ve proteaz
    s.line(128, 90, 128, 76, INK2, 1.5); s.line(128, 76, 120, 66, INK2, 1.5); s.line(128, 76, 136, 66, INK2, 1.5)
    s.poly([(139, 86), (146, 80), (139, 74), (132, 80)], C_GREEN, colors.white, 0.6)
    # numaralar
    _no(s, 44, 62, 1, C_PLUM); _no(s, 232, 92, 2, ACC); _no(s, 156, 134, 3, INK2); _no(s, 117, 134, 4, C_GREEN)
    _no(s, 84, 92, 5, GOLD); _no(s, 156, 72, 6, C_GREEN); _no(s, 191, 154, 7, ACC)
    # aciklamalar
    xa = w + 20; mw = W - xa - 4
    A = [("1", "Pili", "hücreye ilk tutunma", C_PLUM), ("2", "Opa", "sıkı tutunma, hücreye giriş", ACC), ("3", "Por", "nötrofil içinde hayatta kalma", INK2),
         ("4", "Rmp", "komplemanı engelleyen antikor", C_GREEN), ("5", "LOS", "endotoksin: şiddetli iltihap", GOLD), ("6", "IgA1 proteaz", "mukoza antikorunu keser", C_GREEN),
         ("7", "Beta-laktamaz", "periplazmada penisilini parçalar", ACC)]
    for i, (n, a, b, r) in enumerate(A):
        y = 12 + i * 26
        _no(s, xa + 6, y, n, r)
        s.text(xa + 18, y + 1, a, 8.8, "Sans-Sb", "start", INK)
        s.text(xa + 18, y + 11, b, 7.8, "Sans", "start", INK2)
    s.rect(xa, 196, mw, 34, colors.HexColor("#FDFCFA"), ACC, 1.0, 4)
    s.text(xa + 8, 210, "Polisakkarit kapsül YOK", 8.8, "Sans-Sb", "start", ACC)
    s.text(xa + 8, 222, "(kapsül meningokokta vardır)", 7.8, "Sans", "start", INK2)
    return s.done()


@fig
def hucre_zarflari():
    s = Sekil(188)
    pw = (W - 18) / 4
    AD = [("Gram-pozitif", "örnek: Staphylococcus"), ("Gram-negatif", "örnek: gonokok"), ("Klamidya", "Gram-negatif tipte zarf"), ("Mikoplazma, Ureaplasma", "hücre duvarı yok")]
    ALT = [("Peptidoglikan kalın", "Beta-laktam etkili olabilir"), ("Peptidoglikan ince", "Beta-laktam dış membranı geçmeli"),
           ("Duvar var, peptidoglikan tabakası yok", "İlk seçenek doksisiklin"), ("Yalnız zar (sterollü)", "Beta-laktam hiç etki etmez")]
    for i in range(4):
        x = 2 + i * (pw + 4.6); zx = x + 10; zw = pw - 20; yb = 110
        s.rect(x, 2, pw, 182, colors.HexColor("#FDFCFA"), RULE, 0.7, 4)
        s.text(x + pw / 2, 17, AD[i][0], 9.0 if i < 3 else 8.4, "Sans-Sb")
        s.text(x + pw / 2, 28, AD[i][1], 7.4, "Sans", fill=INK2)
        # ic zar (hepsinde)
        s.rect(zx, yb, zw, 9, ZAR, None, r=0)
        s.text(x + pw / 2, yb + 20, "sitoplazma", 7.2, "Sans", fill=GREY)
        if i == 0:
            for k in range(6): s.rect(zx, yb - 8 - k * 9, zw, 6.5, PG, None, r=1)
            s.text(x + pw / 2, yb - 62, "peptidoglikan", 7.4, "Sans-Md", fill=PG)
        elif i == 1:
            s.rect(zx, yb - 20, zw, 5, PG, None, r=0); s.rect(zx, yb - 44, zw, 9, DZAR, None, r=0)
            s.text(x + pw / 2, yb - 8, "", 7); s.text(x + pw / 2, yb - 25, "ince peptidoglikan", 7.0, "Sans", fill=PG)
            s.text(x + pw / 2, yb - 49, "dış membran", 7.4, "Sans-Md", fill=DZAR)
        elif i == 2:
            s.rect(zx, yb - 44, zw, 9, DZAR, None, r=0)
            for k in range(9): s.line(zx + 5 + k * (zw - 10) / 8, yb - 46, zx + 5 + k * (zw - 10) / 8, yb - 33, colors.white, 1.3)
            k0 = zx
            while k0 < zx + zw - 3: s.line(k0, yb - 17, k0 + 4, yb - 17, PG, 1.0); k0 += 8
            s.text(x + pw / 2, yb - 22, "peptidoglikan tabakası yok", 6.9, "Sans", fill=PG)
            s.text(x + pw / 2, yb - 60, "dış membran", 7.4, "Sans-Md", fill=DZAR)
            s.text(x + pw / 2, yb - 51, "disülfit bağlarıyla sert", 6.9, "Sans", fill=INK2)
        else:
            for k in range(10): s.circle(zx + 6 + k * (zw - 12) / 9, yb + 4.5, 1.9, ACC, None)
            s.text(x + pw / 2, yb - 8, "zarda sterol", 7.4, "Sans-Md", fill=ACC)
        s.line(x + 8, 142, x + pw - 8, 142, RULE, 0.7)
        s.para(x + pw / 2, 154, ALT[i][0], pw - 10, 7.9, "Sans-Md", "middle", INK, 9.4)
        s.para(x + pw / 2, 172 if i != 2 else 175, ALT[i][1], pw - 8, 7.0, "Sans", "middle", INK2, 8.4)
    return s.done()


@fig
def klamidya_dongusu():
    """Elementer cisim -> retikuler cisim -> elementer cisim"""
    s = Sekil(186)
    n = 5; pw = (W - 4 - 4 * 12) / n
    EB = colors.HexColor("#1E2640"); RB = colors.HexColor("#7FB3B5")
    AD = [("Tutunma", "0. saat", "EB silindirik hücreye bağlanır"), ("Giriş", "ilk saatler", "Fagozom lizozomla birleşmez"), ("Dönüşüm", "6-8. saat", "EB, büyük RB'ye döner"),
          ("Çoğalma", "18-24. saat", "RB ikiye bölünür, inklüzyon büyür"), ("Çıkış", "48-72. saat", "RB yine EB olur, hücre parçalanır")]
    for i, (a, b, c) in enumerate(AD):
        x = 2 + i * (pw + 12); cx = x + pw / 2
        s.text(cx, 12, f"{i + 1}. {a}", 8.8, "Sans-Sb"); s.text(cx, 23, b, 7.6, "Sans-Md", fill=TEAL)
        acik = (i == 4)
        s.rect(x, 40, pw, 92, HUCRE, ACC, 1.0, 9)
        if acik:
            s.rect(x + pw * 0.3, 38, pw * 0.4, 5, colors.white, None, r=0)
        s.circle(x + 15, 116, 8.5, colors.HexColor("#E7B9A9"), ACC, 0.7)           # cekirdek
        if i == 0:
            s.circle(cx + 4, 37, 3.3, EB, None); s.circle(cx + 18, 37, 3.3, EB, None)
        elif i == 1:
            s.circle(cx + 6, 76, 9, colors.white, TEAL, 0.9); s.circle(cx + 6, 76, 3.3, EB, None)
        elif i == 2:
            s.circle(cx + 6, 76, 13, colors.white, TEAL, 0.9); s.circle(cx + 6, 76, 7.5, RB, TEAL, 0.6)
        elif i == 3:
            s.ellipse(cx + 6, 80, 30, 24, colors.white, TEAL, 0.9)
            for dx, dy in ((-16, -4), (-4, -10), (9, -6), (18, 4), (-9, 8), (5, 7), (15, 14), (-2, 18)): s.circle(cx + 6 + dx, 78 + dy, 5.4, RB, TEAL, 0.5)
        else:
            s.ellipse(cx + 2, 84, 32, 26, colors.white, TEAL, 0.9)
            for dx, dy in ((-18, 0), (-10, -12), (0, -4), (10, -14), (19, -2), (-12, 12), (2, 10), (14, 13), (-2, -18), (8, 2)): s.circle(cx + 2 + dx, 84 + dy, 2.9, EB, None)
            for dx, dy in ((-10, 0), (1, -4), (12, 1)): s.circle(cx + dx, 36 + dy, 2.9, EB, None)
        if i < 4: s.arrow(x + pw + 1, 86, x + pw + 11, 86)
        s.para(cx, 144, c, pw + 4, 7.7, "Sans", "middle", INK2, 9.4)
    s.circle(30, 177, 3.3, EB, None); s.text(38, 180, "EB: elementer cisim, küçük, dayanıklı, enfeksiyöz, çoğalmaz", 7.8, "Sans-Md", "start", INK)
    s.circle(290, 177, 5.4, RB, TEAL, 0.5); s.text(300, 180, "RB: retiküler cisim, büyük, çoğalır, bulaşmaz", 7.8, "Sans-Md", "start", INK)
    return s.done()


@fig
def pih_yolu():
    """Serviksten karin boslugna yukari yayilim (sematik)"""
    s = Sekil(212)
    cx = 132
    DK = colors.HexColor("#F3D5CB")
    # uterus (sematik)
    s.path([("M", cx - 44, 44), ("Q", cx, 24, cx + 44, 44), ("Q", cx + 40, 92, cx + 16, 124), ("L", cx + 14, 166), ("L", cx - 14, 166), ("L", cx - 16, 124), ("Q", cx - 40, 92, cx - 44, 44)], DK, ACC, 1.1, close=True)
    s.path([("M", cx - 24, 54), ("Q", cx, 46, cx + 24, 54), ("Q", cx + 16, 90, cx + 3, 120), ("L", cx + 3, 166), ("L", cx - 3, 166), ("L", cx - 3, 120), ("Q", cx - 16, 90, cx - 24, 54)], colors.white, ACC, 0.7, close=True)
    # tubalar
    for d in (-1, 1):
        s.path([("M", cx + d * 42, 46), ("Q", cx + d * 78, 22, cx + d * 100, 52)], None, ACC, 5.5)
        s.path([("M", cx + d * 42, 46), ("Q", cx + d * 78, 22, cx + d * 100, 52)], None, DK, 3.4)
        s.ellipse(cx + d * 92, 76, 16, 10.5, colors.HexColor("#FBF3D6"), GOLD, 1.0)
    # yukari oklar
    s.arrow(cx, 196, cx, 172, TEAL, 1.8, 6); s.arrow(cx, 152, cx, 104, TEAL, 1.8, 6)
    s.arrow(cx + 12, 66, cx + 36, 51, TEAL, 1.6, 5); s.arrow(cx - 12, 66, cx - 36, 51, TEAL, 1.6, 5)
    s.text(cx, 207, "Gonokok, klamidya ve vajina florası", 8.0, "Sans-Md", fill=TEAL)
    _no(s, cx + 24, 150, 1, INK2); _no(s, cx, 84, 2, INK2); _no(s, cx + 74, 26, 3, INK2); _no(s, cx + 92, 76, 4, INK2); _no(s, cx - 100, 104, 5, INK2)
    xa = 274
    A = [("1", "Servisit", "akıntı, ilişki sonrası kanama"), ("2", "Endometrit", "uterus hassasiyeti, ara kanama"), ("3", "Salpenjit", "adneks ağrısı; iyileşirken tuba daralır"),
         ("4", "Tuboovaryen apse", "ateş, ele gelen kitle"), ("5", "Pelvik peritonit, perihepatit", "yaygın karın ağrısı, sağ üst kadran ağrısı")]
    for i, (n, a, b) in enumerate(A):
        y = 18 + i * 31
        _no(s, xa, y, n, INK2)
        s.text(xa + 14, y - 1, a, 9, "Sans-Sb", "start", INK); s.text(xa + 14, y + 10, b, 7.9, "Sans", "start", INK2)
        if i < 4: s.arrow(xa, y + 9, xa, y + 22, GREY, 0.9, 3.5)
    s.rect(xa - 8, 170, W - xa + 4, 38, SOFT["acc"], STRONG["acc"], 1.0, 4)
    s.text(xa, 184, "Geride kalan hasar", 8.6, "Sans-Sb", "start", INK)
    s.text(xa, 198, "infertilite, ektopik gebelik, kronik pelvik ağrı", 8.0, "Sans", "start", INK2)
    return s.done()
