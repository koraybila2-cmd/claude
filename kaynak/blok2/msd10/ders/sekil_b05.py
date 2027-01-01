# -*- coding: utf-8 -*-
# Bolum 5 sekilleri (hepsi sematik deri kesiti / akis): bes ulser, herpes dongusu, LGV donemleri, ayirim agaci, papul kesitleri
import math, random
from sekil import *

EP = colors.HexColor("#EDC3B2")
EPK = colors.HexColor("#B9745C")
DE = colors.HexColor("#FBEDE6")
IRIN = colors.HexColor("#E4D58A")
SERT = colors.HexColor("#C8B6BE")
KIRM = colors.HexColor("#C9493B")
SINIR = colors.HexColor("#D9A441")


def _deri(s, x, y, w, h, bosluk=(), ep=9):
    """dermis + epidermis; bosluk: epidermisin olmadigi (x0, x1) araliklari"""
    s.rect(x, y, w, h, DE, None, r=0)
    x0 = x
    for a, b in sorted(bosluk) + [(x + w, x + w)]:
        if a > x0: s.rect(x0, y, a - x0, ep, EP, EPK, 0.6, 0)
        x0 = b


@fig
def ulser_kesitleri():
    s = Sekil(232)
    n = 5; pw = (W - 4 * 6) / n; yt = 62
    AD = ["Genital herpes", "Sifiliz (şankr)", "Şankroid", "LGV", "Donovanoz"]
    SAT = [("Çok sayıda, küçük, sığ", "AĞRILI", "İki taraflı, ağrılı"), ("Tek, temiz taban, sert kenar", "Ağrısız", "Sert, hareketli, ağrısız"),
           ("Oyuk kenar, irinli yumuşak taban", "AĞRILI", "Tek taraflı, ağrılı, irinleşen"), ("Küçük, geçici, çoğu fark edilmez", "Ağrısız", "Ülser geçince büyür, bubo"),
           ("Deriden kabarık, et kırmızısı, kanamalı", "Ağrısız", "Yok")]
    for i in range(n):
        x = i * (pw + 6); cx = x + pw / 2
        s.rect(x, 2, pw, 228, colors.HexColor("#FDFCFA"), RULE, 0.7, 4)
        s.text(cx, 16, AD[i], 9.0, "Sans-Sb")
        a, b = x + 4, pw - 8
        if i == 0:
            _deri(s, a, yt, b, 50, [(x + 20, x + 30), (x + 38, x + 47), (x + 72, x + 80)])
            for p, q in ((20, 30), (38, 47), (72, 80)):
                s.path([("M", x + p, yt), ("Q", x + (p + q) / 2, yt + 15, x + q, yt)], colors.HexColor("#F2A999"), KIRM, 0.8, close=True)
            for p in (55, 64):
                s.path([("M", x + p - 5, yt + 0.5), ("Q", x + p, yt - 13, x + p + 5, yt + 0.5)], colors.HexColor("#CFE3E6"), TEAL, 0.9, close=True)
            s.text(x + 60, yt - 11, "vezikül", 6.9, "Sans", fill=TEAL)
        elif i == 1:
            s.rect(a, yt, b, 50, DE, None, r=0)
            s.ellipse(cx, yt + 15, 31, 17, SERT, None)
            s.rect(a, yt, cx - 20 - a, 9, EP, EPK, 0.6, 0); s.rect(cx + 20, yt, a + b - cx - 20, 9, EP, EPK, 0.6, 0)
            s.rect(cx - 20, yt - 3, 40, 3.5, colors.HexColor("#FDFCFA"), None, r=0)
            kr = [("M", cx - 20, yt), ("L", cx - 17, yt + 12), ("Q", cx, yt + 15, cx + 17, yt + 12), ("L", cx + 20, yt)]
            s.path(kr, colors.HexColor("#FDFCFA"), None, 0, close=True); s.path(kr, None, C_PLUM, 1.2)
            s.text(cx, yt + 26, "sert doku", 6.9, "Sans-Md", fill=C_PLUM)
        elif i == 2:
            _deri(s, a, yt, b, 50, [(cx - 19, cx + 19)])
            kr = [("M", cx - 19, yt), ("L", cx - 26, yt + 13), ("Q", cx - 24, yt + 31, cx, yt + 32), ("Q", cx + 24, yt + 31, cx + 26, yt + 13), ("L", cx + 19, yt)]
            s.path(kr, colors.HexColor("#FDFCFA"), None, 0, close=True)
            s.path([("M", cx - 26, yt + 14), ("Q", cx - 24, yt + 31, cx, yt + 32), ("Q", cx + 24, yt + 31, cx + 26, yt + 14), ("Q", cx, yt + 9, cx - 26, yt + 14)], IRIN, None, 0, close=True)
            s.path(kr, None, KIRM, 1.2); s.text(cx, yt + 25, "irin", 7.0, "Sans-Md", fill=INK)
        elif i == 3:
            _deri(s, a, yt, b, 50, [(cx - 6, cx + 6)])
            s.path([("M", cx - 6, yt), ("Q", cx, yt + 12, cx + 6, yt)], colors.HexColor("#F2C7BB"), C_PLUM, 0.8, close=True)
            s.arrow(cx, yt + 16, cx, yt + 32, TEAL, 1.2, 4); s.text(cx, yt + 43, "lenf düğümüne", 6.9, "Sans-Md", fill=TEAL)
        else:
            _deri(s, a, yt, b, 50, [(cx - 27, cx + 27)])
            s.path([("M", cx - 27, yt + 10), ("L", cx - 27, yt - 5), ("Q", cx - 21, yt - 15, cx - 13, yt - 10), ("Q", cx - 5, yt - 17, cx + 3, yt - 10), ("Q", cx + 12, yt - 17, cx + 20, yt - 10), ("Q", cx + 27, yt - 12, cx + 27, yt - 3), ("L", cx + 27, yt + 10)], KIRM, colors.HexColor("#8E2F25"), 0.9, close=True)
            for dx in (-16, -4, 8, 18): s.circle(cx + dx, yt - 2 + (dx % 3), 1.6, colors.HexColor("#F7C9BF"), None)
        y = 128
        for bas, val, agr in (("Görünüm", SAT[i][0], False), ("Ağrı", SAT[i][1], True), ("Kasık lenf düğümü", SAT[i][2], False)):
            s.text(cx, y, bas, 6.9, "Sans-Md", fill=GREY)
            s.para(cx, y + 11, val, pw - 8, 8.2 if agr else 7.8, "Sans-Sb" if agr else "Sans-Md", "middle", (KIRM if val == "AĞRILI" else INK), 9.4)
            y += 44 if not agr else 26
    return s.done()


@fig
def herpes_dongusu():
    s = Sekil(168)
    # deri
    _deri(s, 4, 46, 128, 62, [(58, 80)])
    for p in (34, 94): s.path([("M", p - 8, 46.5), ("Q", p, 27, p + 8, 46.5)], colors.HexColor("#CFE3E6"), TEAL, 0.9, close=True)
    s.path([("M", 58, 46), ("Q", 69, 66, 80, 46)], colors.HexColor("#F2A999"), KIRM, 0.9, close=True)
    s.text(68, 20, "Genital deri ve mukoza", 8.6, "Sans-Sb"); s.text(68, 100, "dermis", 7.2, "Sans", fill=INK2)
    # sinir
    s.path([("M", 69, 62), ("Q", 84, 84, 132, 84), ("L", 330, 84)], None, SINIR, 3.0)
    for x in (46, 92): s.path([("M", x, 57), ("Q", x + 10, 78, 100, 82)], None, SINIR, 1.4)
    s.text(232, 100, "duyu siniri (akson)", 7.8, "Sans", fill=INK2)
    # ganglion
    s.ellipse(372, 84, 46, 31, colors.HexColor("#FBF3D6"), SINIR, 1.2)
    for dx, dy in ((-24, -4), (-8, -14), (10, -10), (24, 2), (-12, 9), (8, 11)):
        s.circle(372 + dx, 84 + dy, 7.2, colors.white, SINIR, 0.9); s.circle(372 + dx, 84 + dy, 2.2, KIRM if (dx, dy) in ((-24, -4), (10, -10), (8, 11)) else GREY, None)
    s.text(372, 42, "Sakral duyu ganglionu", 8.6, "Sans-Sb"); s.text(372, 128, "virüs DNA'sı çekirdekte uyur", 7.8, "Sans", fill=INK2)
    s.arrow(150, 74, 318, 74, TEAL, 1.5, 5); s.text(232, 68, "2. Akson boyunca gangliona gider", 8.0, "Sans-Md", fill=TEAL)
    s.arrow(318, 112, 150, 112, KIRM, 1.5, 5, dash=(4, 2)); s.text(232, 124, "4. Uyarılınca aynı yoldan geri döner", 8.0, "Sans-Md", fill=KIRM)
    s.text(4, 128, "1. Epitelde çoğalır:", 8.0, "Sans-Md", "start", INK); s.text(4, 139, "vezikül, ardından ülser", 8.0, "Sans", "start", INK2)
    s.text(436, 72, "3. Gizli", 8.0, "Sans-Md", "start", INK); s.text(436, 82, "kalır", 8.0, "Sans-Md", "start", INK)
    s.rect(4, 148, W - 8, 18, SAND, None, r=3)
    s.text(W / 2, 160, "Uyaranlar: ateş, stres, âdet, güneş, travma, bağışıklığın baskılanması", 8.2, "Sans-Md", fill=INK2)
    return s.done()


@fig
def lgv_donemleri():
    s = Sekil(150)
    pw = (W - 2 * 18) / 3
    D = [("1. dönem", "3-30 gün sonra", ("Ağrısız, tek, küçük ülser",), "İz bırakmadan iyileşir; çoğu hasta fark etmez.", "teal"),
         ("2. dönem", "2-6 hafta sonra", ("Kasıkta ağrılı, büyüyen lenf düğümü",), "Yumuşar, irinleşir (bubo) ve birden çok delikten açılır. Ateş, halsizlik.", "gold"),
         ("3. dönem", "aylar, yıllar sonra", ("Lenf akımı durur",), "Penis, skrotum ya da vulvada lenfödem; rektumda darlık ve fistül.", "acc")]
    for i, (a, b, c, d, t) in enumerate(D):
        x = i * (pw + 18)
        s.rect(x + 1, 2, pw - 2, 146, SOFT[t], STRONG[t], 1.0, 5)
        s.text(x + pw / 2, 17, a, 10, "Sans-Sb"); s.text(x + pw / 2, 29, b, 7.9, "Sans-Md", fill=STRONG[t])
        yy = 62; cx = x + pw / 2
        if i == 0:
            _deri(s, cx - 48, yy - 12, 96, 30, [(cx - 6, cx + 6)], 7)
            s.path([("M", cx - 6, yy - 12), ("Q", cx, yy - 2, cx + 6, yy - 12)], colors.HexColor("#F2C7BB"), C_PLUM, 0.8, close=True)
        elif i == 1:
            s.path([("M", cx - 50, yy), ("L", cx - 20, yy)], None, TEAL, 2.0); s.path([("M", cx + 20, yy), ("L", cx + 50, yy)], None, TEAL, 2.0)
            for dx, dy, r in ((-14, 2, 11), (3, -7, 12), (16, 5, 10)): s.circle(cx + dx, yy + dy, r, IRIN, GOLD, 1.0)
            s.text(cx, yy + 2, "irin", 7, "Sans-Md")
        else:
            s.path([("M", cx - 50, yy), ("L", cx - 15, yy)], None, TEAL, 6.0); s.path([("M", cx + 15, yy), ("L", cx + 50, yy)], None, TEAL, 1.0, dash=(3, 2))
            s.circle(cx, yy, 11, SERT, C_PLUM, 1.0); s.text(cx, yy + 2.6, "skar", 6.9, "Sans-Md")
            s.text(cx - 33, yy - 8, "sıvı birikir", 6.9, "Sans", fill=TEAL)
        s.para(cx, 92, c[0], pw - 14, 8.6, "Sans-Sb", "middle", INK, 10.4)
        s.para(cx, 114, d, pw - 14, 7.9, "Sans", "middle", INK2, 9.8)
        if i < 2: s.arrow(x + pw + 1, 62, x + pw + 17, 62)
    return s.done()


@fig
def ulser_agaci():
    s = Sekil(214)
    s.box(166, 2, 150, 26, "Genital ülser ağrılı mı?", (), "ink", 9.6)
    s.elbow([(166, 15), (118, 15), (118, 44)]); s.elbow([(316, 15), (354, 15), (354, 44)])
    s.text(122, 38, "evet", 8.2, "Sans-Sb", "start", ACC); s.text(350, 38, "hayır", 8.2, "Sans-Sb", "end", TEAL)
    s.box(20, 44, 196, 30, "Önce vezikül var mıydı? Kaç tane?", (), "acc", 8.9)
    s.box(252, 44, 222, 30, "Taban sert mi? Lenf düğümü ne durumda?", (), "teal", 8.9)
    L = [(2, 108, "Genital herpes", "küme hâlinde vezikül, çok sayıda sığ ülser; yineler", "HSV PCR", "acc", 60), (116, 108, "Şankroid", "yumuşak taban, irinleşen ağrılı lenf düğümü", "Gram: balık sürüsü", "acc", 166),
         (232, 80, "Sifiliz", "tek, sert, temiz; düğüm ağrısız", "karanlık alan, seroloji", "teal", 272), (318, 78, "LGV", "ülser geçmiş; sonra bubo", "NAAT (L1-L3)", "teal", 357), (402, 78, "Donovanoz", "kabarık, kanamalı; düğüm yok", "Donovan cismi", "teal", 441)]
    for x, w, a, b, c, t, tx in L:
        y0 = 74
        s.elbow([(118 if t == "acc" else 363, y0), (118 if t == "acc" else 363, 86), (tx, 86), (tx, 100)], INK2, 1.0, 5)
        s.rect(x, 100, w, 82, SOFT[t], STRONG[t], 1.0, 4)
        s.text(x + w / 2, 114, a, 9.2, "Sans-Sb")
        n = s.para(x + w / 2, 127, b, w - 8, 7.8, "Sans", "middle", INK2, 9.4)
        s.line(x + 8, 166, x + w - 8, 166, STRONG[t], 0.5)
        s.text(x + w / 2, 176, c, 7.3, "Sans-Sb", fill=STRONG[t])
    s.rect(2, 190, W - 4, 22, SAND, None, r=3)
    s.text(W / 2, 204, "Görünüm yanıltabilir: her genital ülserde sifiliz serolojisi, HSV PCR ve HIV testi istenir.", 8.5, "Sans-Md", fill=INK)
    return s.done()


@fig
def papul_kesitleri():
    s = Sekil(168)
    pw = (W - 14) / 2
    # sigil
    for i, (a, b) in enumerate((("Genital siğil (HPV)", "epitel kalınlaşır, parmaksı uzantılar yapar"), ("Molluskum (poks virüs)", "ortası çukur, içi virüs dolu lobüller"))):
        x = i * (pw + 14); cx = x + pw / 2
        s.rect(x + 1, 2, pw - 2, 164, colors.HexColor("#FDFCFA"), RULE, 0.7, 5)
        s.text(cx, 17, a, 10, "Sans-Sb"); s.text(cx, 29, b, 7.9, "Sans", fill=INK2)
        y = 104
        s.rect(x + 10, y, pw - 20, 34, DE, None, r=0)
        if i == 0:
            s.rect(x + 10, y, 56, 9, EP, EPK, 0.7, 0); s.rect(x + pw - 66, y, 56, 9, EP, EPK, 0.7, 0)
            s.path([("M", cx - 50, y + 9), ("L", cx - 50, y - 14), ("Q", cx - 46, y - 40, cx - 36, y - 16), ("Q", cx - 30, y - 56, cx - 18, y - 20), ("Q", cx - 8, y - 66, cx + 4, y - 20), ("Q", cx + 16, y - 60, cx + 24, y - 18), ("Q", cx + 36, y - 44, cx + 46, y - 14), ("L", cx + 46, y + 9)], EP, EPK, 0.9, close=True)
            for dx in (-33, -13, 10, 31): s.path([("M", cx + dx - 3, y + 10), ("Q", cx + dx, y - 26, cx + dx + 3, y + 10)], DE, EPK, 0.5, close=True)
            for dx, dy in ((-41, -14), (-24, -26), (-5, -33), (17, -28), (37, -18), (-20, -10), (3, -12), (24, -9)):
                s.circle(cx + dx, y + dy, 3.6, colors.white, EPK, 0.6); s.circle(cx + dx, y + dy, 1.5, C_PLUM, None)
            s.text(cx, 152, "Koilosit: boşluklu hücre. Virüs çekirdekte çoğalır.", 7.9, "Sans-Md", fill=INK)
        else:
            s.rect(x + 10, y, 60, 9, EP, EPK, 0.7, 0); s.rect(x + pw - 70, y, 60, 9, EP, EPK, 0.7, 0)
            s.path([("M", cx - 47, y + 9), ("Q", cx - 54, y - 32, cx - 22, y - 36), ("Q", cx - 8, y - 36, cx - 4, y - 18), ("L", cx + 4, y - 18), ("Q", cx + 8, y - 36, cx + 22, y - 36), ("Q", cx + 54, y - 32, cx + 47, y + 9), ("Q", cx + 24, y + 22, cx, y + 10), ("Q", cx - 24, y + 22, cx - 47, y + 9)], EP, EPK, 0.9, close=True)
            rnd = random.Random(4)
            for dx, dy in ((-36, -12), (-27, -24), (-25, -8), (-14, -20), (-14, -4), (-34, 2), (-20, 8), (14, -20), (26, -24), (36, -12), (25, -8), (14, -4), (34, 2), (20, 8), (0, -8), (0, 2)):
                s.ellipse(cx + dx, y + dy, 4.6, 5.4, colors.HexColor("#F3E3E8"), C_PLUM, 0.7); s.ellipse(cx + dx, y + dy, 2.6, 3.2, C_PLUM, None)
            s.arrow(cx, y - 58, cx, y - 24, TEAL, 1.0, 4); s.text(cx, y - 61, "göbek (çukur)", 7.6, "Sans-Md", fill=TEAL)
            s.text(cx, 152, "Molluskum cismi: virüs sitoplazmada çoğalır.", 7.9, "Sans-Md", fill=INK)
    return s.done()
