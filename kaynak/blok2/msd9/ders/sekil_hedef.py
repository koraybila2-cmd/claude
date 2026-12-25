# -*- coding: utf-8 -*-
# Öğrenme hedefleri kitabının şekilleri (uret_hedef.py açıkça içe aktarır). Hepsi şematik çizimdir.
from sekil import *

ESKI = False      # True: 36 sayfalık eski sürüm (geçen yılki sunumun hCG sınırı, %66)

ET = colors.HexColor("#E9C9BD")       # miyometriyum
ET2 = colors.HexColor("#C98C78")      # miyometriyum çizgisi
BOS = colors.HexColor("#FBF4F0")      # boşluk
KAN = colors.HexColor("#A8322A")
KESE = colors.HexColor("#CFE3E4")
KOYU = colors.HexColor("#2B3040")     # HSG zemini
BEYAZ = colors.HexColor("#F7F7F2")


# ------------------------------------------------------------------ yardımcılar
def rahim(s, cx, y, k=1.0, os=5.0, bosluk=True, kalin=1.0):
    """Önden (koronal) uterus: cx orta, y fundus üstü, k ölçek; os = servikal kanal genişliği (px)."""
    X = lambda v: cx + v * k
    Yy = lambda v: y + v * k
    s.path([("M", X(-34), Yy(16)), ("Q", X(0), Yy(-10), X(34), Yy(16)), ("Q", X(33), Yy(46), X(16), Yy(66)),
            ("L", X(15), Yy(100)), ("L", X(-15), Yy(100)), ("L", X(-16), Yy(66)), ("Q", X(-33), Yy(46), X(-34), Yy(16))],
           fill=ET, stroke=ET2, sw=0.9 * kalin, close=True)
    if bosluk:
        o = os / 2.0
        s.path([("M", X(-20), Yy(19)), ("Q", X(0), Yy(12), X(20), Yy(19)), ("Q", X(14), Yy(42), X(o), Yy(64)),
                ("L", X(o), Yy(100)), ("L", X(-o), Yy(100)), ("L", X(-o), Yy(64)), ("Q", X(-14), Yy(42), X(-20), Yy(19))],
               fill=BOS, stroke=ET2, sw=0.6 * kalin, close=True)


def damla(s, x, y, r=2.2):
    s.path([("M", x, y - 2.2 * r), ("Q", x + 1.5 * r, y, x, y + r), ("Q", x - 1.5 * r, y, x, y - 2.2 * r)], fill=KAN, close=True)


# ------------------------------------------------------------------ Bölüm 1
@fig
def neden_haritasi():
    s = Sekil(224)
    s.title("İlk trimester kanaması: kan nereden geliyor?")
    s.box(W / 2 - 92, 22, 184, 34, "Gebelik testi pozitif + vajinal kanama", [], "ink", 9.2)
    kol = [
        ("Uterus içindeki gebelik", "teal", ["İmplantasyon kanaması", "Düşük tehdidi ve öteki düşük türleri", "Subkoryonik hematom", "Kaybolan ikiz", "Mol gebeliği"]),
        ("Uterus dışındaki gebelik", "acc", ["Tubal gebelik (en sık)", "Kornual, servikal, ovaryan, abdominal gebelik", "Sezaryen skarı gebeliği*", "Heterotopik gebelik"]),
        ("Serviks, vajina, vulva", "gold", ["Ektropion", "Servisit, vajinit", "Servikal polip", "Travma, ilişki sonrası kanama", "Serviks kanseri"]),
        ("Genital sistem dışı", "plum", ["Kanama bozukluğu", "Antikoagülan, aspirin", "İdrar yolundan kanama", "Rektumdan kanama"]),
    ]
    w = (W - 3 * 9) / 4.0
    for i, (bas, ton, mad) in enumerate(kol):
        x = i * (w + 9)
        s.elbow([(W / 2, 56), (W / 2, 68), (x + w / 2, 68), (x + w / 2, 80)], STRONG[ton], 1.1, 5)
        s.rect(x, 80, w, 118, SOFT[ton], STRONG[ton], 0.9, 4)
        yy = s.para(x + w / 2, 95, bas, w - 10, 8.8, "Sans-Sb", "middle", INK)
        yy = max(yy, 117) + 4
        for m in mad:
            s.circle(x + 9, yy - 2.6, 1.5, STRONG[ton])
            yy = s.para(x + 15, yy, m, w - 20, 7.9, "Sans", "start", INK2, 9.8) + 3.4
    s.text(W / 2, 213, "*Kese uterusun içinde ama eski ameliyat izinin üzerindedir; tehlikesi ektopik gebelik gibidir.", 7.4, "Sans", "middle", GREY)
    return s.done()


@fig
def dusuk_turleri():
    s = Sekil(208)
    s.title("Düşük türleri: serviks açık mı, gebelik nerede, fetüs canlı mı?")
    ad = [("İmminens", "serviks kapalı", "canlı"), ("İncipiens", "serviks açık", "içeride"), ("İncompletus", "serviks açık", "bir kısmı içeride"),
          ("Completus", "serviks kapalı", "uterus boş"), ("Missed", "serviks kapalı", "ölü, içeride")]
    w = W / 5.0
    for i, (b, a1, a2) in enumerate(ad):
        cx = w * i + w / 2; y = 32
        acik = i in (1, 2)
        rahim(s, cx, y, 1.08, 17 if acik else 3.5)
        if i in (0, 4):
            s.ellipse(cx, y + 34, 11, 11, KESE, C_TEAL if i == 0 else GREY, 0.9)
            s.ellipse(cx, y + 35, 4.2, 3, C_TEAL if i == 0 else colors.HexColor("#9AA0A8"))
            if i == 0: s.text(cx + 27, y + 11, "", 6)
        if i == 1:
            s.ellipse(cx, y + 57, 8.4, 13, KESE, C_TEAL, 0.9); s.ellipse(cx, y + 58, 3.4, 3, C_TEAL)
        if i == 2:
            for dx, dy, r in ((-6, 30, 4.5), (4, 34, 5.2), (-1, 42, 4.2), (0, 88, 4.6)):
                s.ellipse(cx + dx, y + dy, r, r * 0.8, colors.HexColor("#B97A6A"), ET2, 0.5)
        n = {0: 1, 1: 3, 2: 4, 3: 1, 4: 0}[i]
        for j in range(n): damla(s, cx + (j - (n - 1) / 2.0) * 9, y + 120 + (4 if j % 2 else 0))
        s.text(cx, 172, b, 9.4, "Sans-Sb", "middle", INK)
        s.text(cx, 185, a1, 8, "Sans-Md", "middle", C_ACC if acik else C_TEAL)
        s.text(cx, 197, a2, 7.8, "Sans", "middle", INK2)
    return s.done()


@fig
def kanama_akis():
    s = Sekil(418)
    s.title("Gebelik testi pozitif, kanaması olan kadına yaklaşım")
    xl, wl, xr, wr = 0, 218, 262, W - 262
    # 1
    s.box(xl, 24, wl, 56, "1. Hemodinamik durum", ["Nabız, tansiyon, bayılma, karında defans, omuz ağrısı"], "ink")
    s.box(xr, 24, wr, 56, "Bozuksa: ektopik rüptürü kabul edilir", ["İki damar yolu, sıvı, kan hazırlığı, acil cerrahi; ayrıntılı tetkik beklenmez"], "acc", 8.6, 7.7)
    s.arrow(xl + wl + 2, 52, xr - 2, 52, C_ACC)
    s.arrow(xl + wl / 2, 81, xl + wl / 2, 95, C_INK); s.text(xl + wl / 2 + 6, 91, "stabil", 7.4, "Sans-It", "start", GREY)
    # 2
    s.box(xl, 96, wl, 56, "2. Spekulum muayenesi", ["Kan nereden geliyor? Serviks açık mı? Kanalda doku var mı?"], "ink")
    s.box(xr, 96, wr, 56, "Kaynak görülüyorsa ya da serviks açıksa", ["Polip, servisit, ektropion, yırtık: nedene yönelik tedavi. Açık serviks: kaçınılmaz ya da tam olmayan düşük"], "gold", 8.6, 7.7)
    s.arrow(xl + wl + 2, 124, xr - 2, 124, C_GOLD)
    s.arrow(xl + wl / 2, 153, xl + wl / 2, 167, C_INK)
    # 3
    s.box(xl, 168, wl, 44, "3. Transvajinal ultrasonografi + β-hCG", ["Kan grubu ve Rh, hemogram aynı kanda istenir"], "ink")
    # dallar
    yb = 240; h = 66; ara = 7; n = 4; w = (W - (n - 1) * ara) / n
    dal = [("Uterus içinde canlı gebelik", ["Düşük tehdidi, subkoryonik hematom: izlem"], "teal"),
           ("Uterus içinde, kesin ölçütlerle cansız gebelik", ["Erken gebelik kaybı: bekle, misoprostol ya da aspirasyon"], "plum"),
           ("Adnekste kese ya da uterus dışı gebelik", ["Ektopik gebelik: metotreksat ya da laparoskopi"], "acc"),
           ("Kar yağışı görünümü, çok yüksek hCG", ["Mol: vakum aspirasyonu, hCG izlemi"], "gold")]
    s.line(xl + wl / 2, 212, xl + wl / 2, 226, C_INK, 1.2)
    s.line(w / 2, 226, W - w / 2, 226, C_INK, 1.2)
    for i, (b, m, t) in enumerate(dal):
        x = i * (w + ara)
        s.arrow(x + w / 2, 226, x + w / 2, yb - 1, C_INK, 1.1, 5)
        s.box(x, yb, w, h, b, m, t, 8, 7.3)
    yp = 322
    s.box(0, yp, W, 24, "Hiçbiri görülmüyorsa: yeri bilinmeyen gebelik → 48 saat arayla β-hCG", [], "ink", 8.8)
    ww = (W - 2 * ara) / 3.0
    sec = [("Yaklaşık %66 ve üzeri artış" if ESKI else "%63’ten fazla artış", ["Büyük olasılıkla normal gebelik; hCG eşiği geçince ultrasonografi yinelenir" if ESKI else "Olası uterus içi gebelik; 7-14 gün içinde ultrasonografi yinelenir"], "teal"),
           ("Yavaş artış ya da plato" if ESKI else "Arada kalan değişim", ["Ektopik gebelik ya da erken kayıp; ektopik dışlanana kadar izlem" if ESKI else "Ektopik gebelik olasılığı; 24 saat içinde yeniden değerlendirme"], "acc"),
           ("%50’den fazla düşüş", ["Büyük olasılıkla kendiliğinden sonlanan gebelik; hCG sıfırlanana kadar izlem" if ESKI else "Kendiliğinden sonlanan gebelik; 14 gün sonra gebelik testi"], "plum")]
    for i, (b, m, t) in enumerate(sec):
        x = i * (ww + ara)
        s.arrow(x + ww / 2, yp + 25, x + ww / 2, yp + 38, C_INK, 1.1, 5)
        s.box(x, yp + 39, ww, 50, b, m, t, 8.3, 7.4)
    return s.done()


# ------------------------------------------------------------------ Bölüm 2
@fig
def bulas_yollari():
    s = Sekil(286)
    s.title("Mikrop rahmin içine hangi yollardan ulaşır?")
    cx, ty = W / 2, 34
    # gebe uterus
    s.path([("M", cx - 82, 100), ("Q", cx - 82, 32, cx, 32), ("Q", cx + 82, 32, cx + 82, 100), ("Q", cx + 80, 160, cx + 22, 188),
            ("L", cx + 20, 226), ("L", cx - 20, 226), ("L", cx - 22, 188), ("Q", cx - 80, 160, cx - 82, 100)], fill=ET, stroke=ET2, sw=1, close=True)
    s.path([("M", cx - 68, 100), ("Q", cx - 68, 45, cx, 45), ("Q", cx + 68, 45, cx + 68, 100), ("Q", cx + 66, 150, cx + 8, 184),
            ("L", cx - 8, 184), ("Q", cx - 66, 150, cx - 68, 100)], fill=KESE, stroke=C_TEAL, sw=1.1, close=True)
    # servikal kanal
    s.rect(cx - 3, 184, 6, 42, BOS, None, 0, 0)
    # plasenta (sağ üst)
    s.path([("M", cx + 6, 46), ("Q", cx + 64, 46, cx + 67, 98), ("Q", cx + 52, 100, cx + 47, 88), ("Q", cx + 36, 62, cx + 6, 58), ("L", cx + 6, 46)], fill=colors.HexColor("#A65A56"), stroke=KAN, sw=0.7, close=True)
    # fetus
    s.circle(cx - 27, 92, 15, colors.HexColor("#F3D8C8"), ET2, 0.8)
    s.path([("M", cx - 18, 104), ("Q", cx + 20, 104, cx + 14, 134), ("Q", cx + 2, 156, cx - 22, 142), ("Q", cx - 34, 128, cx - 30, 107)], fill=colors.HexColor("#F3D8C8"), stroke=ET2, sw=0.8, close=True)
    s.path([("M", cx + 8, 118), ("Q", cx + 30, 122, cx + 42, 84)], stroke=C_PLUM, sw=1.8)
    s.text(cx - 25, 163, "amniyon sıvısı", 7.4, "Sans-It", "start", C_TEAL)
    # vajina
    s.path([("M", cx - 32, 218), ("L", cx - 28, 262), ("L", cx + 28, 262), ("L", cx + 32, 218), ("Q", cx, 246, cx - 32, 218)], fill=colors.HexColor("#F3E3E8"), stroke=C_PLUM, sw=0.8, close=True)
    # yollar
    s.box(W - 146, 26, 146, 64, "1. Kan yoluyla, plasentadan", ["Toksoplazma, sifiliz, rubella, CMV, VZV, parvovirüs, Zika, Listeria"], "acc", 8.6, 7.6)
    s.arrow(W - 147, 68, cx + 62, 72, C_ACC, 1.6, 7)
    s.box(0, 186, 146, 64, "2. Aşağıdan yukarı (asendan)", ["Vajina ve serviks bakterileri; zarlar yırtılınca kolaylaşır"], "plum", 8.6, 7.6)
    s.elbow([(147, 232), (cx, 232), (cx, 190)], C_PLUM, 1.8, 7)
    s.box(0, 26, 146, 52, "3. Girişimle", ["Amniyosentez, steril olmayan küretaj, serklaj"], "gold", 8.6, 7.6)
    s.arrow(147, 58, cx - 58, 72, C_GOLD, 1.5, 6)
    s.box(W - 146, 186, 146, 64, "4. Doğum sırasında", ["HSV, HBV, HIV, gonokok, klamidya; rahim içinde değil doğum kanalında"], "teal", 8.6, 7.6)
    s.arrow(W - 147, 240, cx + 27, 246, C_TEAL, 1.5, 6)
    s.text(cx, 277, "vajina", 7.6, "Sans-It", "middle", C_PLUM)
    return s.done()


@fig
def gecis_hasar():
    s = Sekil(170, 400)
    s.title("Toksoplazmada geçiş riski ve hasar ters yönde değişir")
    x0, x1, y0, y1 = 52, 300, 140, 34
    s.line(x0, y0, x1, y0, GREY, 0.8); s.line(x0, y0, x0, y1, GREY, 0.8)
    for i, t in enumerate(("1. trimester", "2. trimester", "3. trimester")):
        s.text(x0 + (i + 0.5) * (x1 - x0) / 3, y0 + 13, t, 7.8, "Sans", "middle", INK2)
        if i: s.line(x0 + i * (x1 - x0) / 3, y0, x0 + i * (x1 - x0) / 3, y1 + 6, RULE, 0.6, [2, 2])
    s.path([("M", x0 + 8, y0 - 24), ("Q", x0 + 120, y0 - 34, x1 - 6, y1 + 26)], stroke=C_ACC, sw=2)
    s.path([("M", x0 + 8, y1 + 16), ("Q", x0 + 90, y1 + 66, x1 - 6, y0 - 12)], stroke=C_TEAL, sw=2)
    s.text(x0 + 14, y0 - 38, "yaklaşık %20", 7.6, "Sans-Md", "start", INK2)
    s.text(x1 - 12, y1 + 18, "yaklaşık %70", 7.6, "Sans-Md", "end", INK2)
    s.text(x1 + 6, y1 + 29, "Fetüse geçiş", 8.4, "Sans-Sb", "start", INK)
    s.line(x1 + 6, y1 + 34, x1 + 58, y1 + 34, C_ACC, 2)
    s.text(x1 + 6, y0 - 10, "Hasarın ağırlığı", 8.4, "Sans-Sb", "start", INK)
    s.line(x1 + 6, y0 - 5, x1 + 72, y0 - 5, C_TEAL, 2)
    s.text(16, y0 - 2, "az", 7.6, "Sans", "start", GREY); s.text(16, y1 + 8, "çok", 7.6, "Sans", "start", GREY)
    return s.done()


# riskli dönem renkleri: tek renk, üç koyuluk
R3, R2, R1 = colors.HexColor("#A9452F"), colors.HexColor("#DB9079"), colors.HexColor("#F3D9CF")


@fig
def riskli_haftalar():
    sat = [  # ad, [(ilk hafta, son hafta, düzey, yazı)]
        ("Rubella", [(1, 12.5, 3, "çoklu organ kusuru"), (12.5, 16.5, 2, "sağırlık"), (16.5, 20, 1, "")]),
        ("Zika", [(1, 13.5, 3, "ağır mikrosefali"), (13.5, 40, 1, "risk sürer, daha düşük")]),
        ("CMV (primer)", [(1, 13.5, 3, "beyin hasarı, sağırlık"), (13.5, 40, 1, "geçiş sık, hasar seyrek")]),
        ("Toksoplazma", [(1, 13.5, 3, "geçiş %6, hasar ağır"), (13.5, 27.5, 2, "geçiş %40"), (27.5, 40, 1, "geçiş %72, hasar hafif")]),
        ("Suçiçeği", [(1, 12.5, 1, "%0,4"), (12.5, 20.5, 3, "%2"), (39.2, 40.8, 3, "")]),
        ("Parvovirüs B19", [(1, 20.5, 3, "ağır anemi, hidrops, fetüs kaybı"), (20.5, 32, 1, "seyrek")]),
        ("Sifiliz", [(1, 40, 3, "her dönemde geçer; düşük, ölü doğum, konjenital sifiliz")]),
        ("Listeria", [(13.5, 27.5, 1, "seyrek"), (27.5, 40, 3, "erken doğum, sepsis")]),
        ("Herpes simpleks", [(34, 39.2, 2, "ilk atak"), (39.2, 40.8, 3, "")]),
    ]
    rh, y0 = 20, 46
    s = Sekil(y0 + rh * len(sat) + 40)
    s.title("Etkenlere göre tehlikeli dönem (gebelik haftası)")
    x0, x1 = 92, W - 22
    X = lambda h: x0 + (x1 - x0) * h / 40.0
    yb = y0 + rh * len(sat)
    for i, (a, b, ad) in enumerate(((0, 13.5, "1. trimester"), (13.5, 27.5, "2. trimester"), (27.5, 40, "3. trimester"))):
        s.text(X((a + b) / 2), 28, ad, 7.8, "Sans-Md", "middle", INK2)
        if i: s.line(X(a), 32, X(a), yb, GREY, 0.6, [2, 2])
    s.text(X(40), 28, "doğum", 7.8, "Sans-Md", "middle", INK2)
    for i, (ad, par) in enumerate(sat):
        y = y0 + i * rh
        if i % 2 == 0: s.rect(0, y - 2, W, rh, colors.HexColor("#F8F5F0"), None, 0, 0)
        s.text(4, y + 11, ad, 8.2, "Sans-It" if ad == "Listeria" else "Sans-Sb", "start", INK)
        for a, b, dz, yz in par:
            s.rect(X(a) + 0.6, y + 1.5, X(b) - X(a) - 1.2, rh - 7, (None, R1, R2, R3)[dz], None, 0, 1.5)
            if yz: s.text(X((a + b) / 2), y + 10.6, yz, 7.1, "Sans-Md", "middle", colors.white if dz == 3 else INK)
    s.line(X(40), 32, X(40), yb, INK2, 1.0)
    s.line(x0, yb, x1 + 6, yb, GREY, 0.8)
    for h in range(0, 41, 4):
        s.line(X(h), yb, X(h), yb + 3, GREY, 0.7); s.text(X(h), yb + 12, str(h), 7.3, "Sans", "middle", INK2)
    xx = x0
    for r, ad in ((R3, "ağır hasar ya da kayıp riski yüksek"), (R2, "orta"), (R1, "düşük")):
        s.rect(xx, yb + 21, 13, 8, r, None, 0, 1.5); s.text(xx + 17, yb + 28, ad, 7.4, "Sans", "start", INK2)
        xx += 28 + zwidth(ad, "Sans", 7.4)
    return s.done()


@fig
def gecis_hasar2():
    s = Sekil(158, 420)
    s.title("Toksoplazma: annenin enfeksiyon haftasına göre risk")
    x0, x1, y0, y1 = 40, 300, 128, 28
    X = lambda h: x0 + (x1 - x0) * (h - 10) / 28.0
    Yy = lambda v: y0 - (y0 - y1) * v / 80.0
    for v in (0, 20, 40, 60, 80):
        s.line(x0, Yy(v), x1, Yy(v), RULE if v else GREY, 0.5 if v else 0.8)
        s.text(x0 - 5, Yy(v) + 2.6, "%" + str(v), 7.2, "Sans", "end", INK2)
    ha = (13, 26, 36)
    for h in ha: s.text(X(h), y0 + 12, f"{h}. hafta", 7.6, "Sans", "middle", INK2)
    for ds, r, ad, yy in (((6, 40, 72), C_ACC, "Fetüse geçiş", 72), ((61, 25, 9), C_TEAL, "Enfekte fetüste bulgu çıkması", 9)):
        s.path([("M" if i == 0 else "L", X(h), Yy(v)) for i, (h, v) in enumerate(zip(ha, ds))], stroke=r, sw=2)
        for h, v in zip(ha, ds):
            s.circle(X(h), Yy(v), 3.8, r, colors.white, 1.2)
            if v == 6: s.text(X(h) + 8, Yy(v) + 3, "%6", 7.8, "Sans-Sb", "start", INK)
            else: s.text(X(h), Yy(v) + (13 if v == 25 else -7), "%" + str(v), 7.8, "Sans-Sb", "middle", INK)
        s.para(x1 + 4, Yy(yy) + 0.5, ad, 112, 8.2, "Sans-Sb", "start", INK, 10)
    return s.done()


@fig
def tokso_akis():
    s = Sekil(330)
    s.title("Gebede toksoplazma: testten tedaviye")
    c = W / 2
    s.box(c - 90, 22, 180, 32, "Gebede IgG ve IgM", ["kuşku ya da tarama"], "ink", 8.8, 7.5)
    w = (W - 24) / 3.0
    ust = [("IgG − / IgM −", ["Duyarlı: korunma anlatılır, gerekirse test yinelenir"], "teal"),
           ("IgG + / IgM −", ["Gebeliğin başındaysa eski enfeksiyon: bebek korunur"], "teal"),
           ("IgG + / IgM +", ["Yeni enfeksiyon olabilir: IgG aviditesi bakılır"], "gold")]
    s.line(c, 54, c, 66, C_INK, 1.1); s.line(w / 2, 66, W - w / 2, 66, C_INK, 1.1)
    for i, (b, m, tn) in enumerate(ust):
        x = i * (w + 12)
        s.arrow(x + w / 2, 66, x + w / 2, 77, C_INK, 1.1, 5)
        s.box(x, 78, w, 44, b, m, tn, 8.8, 7.5)
    xr = 2 * (w + 12)
    s.arrow(xr + w * 0.7, 122, xr + w * 0.7, 147, C_INK, 1.1, 5)
    s.text(xr + w * 0.7 - 5, 137, "düşük avidite", 7.4, "Sans-It", "end", INK2)
    s.elbow([(xr + 14, 122), (xr + 14, 168), (w + 12 + w, 168)], C_TEAL, 1.1, 5)
    s.box(w + 12, 148, w, 40, "Yüksek avidite", ["İlk 12-16 haftada: enfeksiyon gebelikten önce; izlem yeter"], "teal", 8.6, 7.4)
    s.box(xr + 28, 148, w - 28, 40, "Hemen spiramisin", ["3 × 1 g/gün"], "acc", 8.8, 7.6)
    s.elbow([(xr + w * 0.7, 188), (xr + w * 0.7, 202), (c, 202), (c, 211)], C_INK, 1.1, 5)
    s.box(c - 125, 212, 250, 34, "Amniyon sıvısında PCR", ["gebelik en az 18 hafta VE enfeksiyondan en az 4 hafta sonra"], "ink", 8.8, 7.5)
    hw = (W - 20) / 2.0
    s.line(c, 246, c, 256, C_INK, 1.1); s.line(hw / 2, 256, W - hw / 2, 256, C_INK, 1.1)
    for i, (b, m, tn) in enumerate((("PCR negatif", ["Spiramisin doğuma kadar sürer. Bebek yine de 12. aya kadar serolojiyle izlenir"], "teal"),
                                    ("PCR pozitif: fetüs enfekte", ["Spiramisin kesilir; pirimetamin + sulfadiazin + folinik asit, 2-4 haftada bir ultrasonografi. Bebek de tedavi edilir"], "acc"))):
        x = i * (hw + 20)
        s.arrow(x + hw / 2, 256, x + hw / 2, 267, C_INK, 1.1, 5)
        s.box(x, 268, hw, 52, b, m, tn, 8.8, 7.6)
    return s.done()


@fig
def beyin_kalsifikasyon():
    s = Sekil(196)
    s.title("Yenidoğan beyninde kalsifikasyonun yeri")
    bey, kab, su, kal = colors.HexColor("#F4E6DC"), colors.HexColor("#C79A86"), colors.HexColor("#A9CDD3"), colors.HexColor("#D9722E")
    w = W / 3.0

    def beyin(cx, cy, k, vk):
        s.ellipse(cx, cy, 50 * k + 5, 60 * k + 5, colors.HexColor("#E3E0DA"), GREY, 0.7)      # kafatası
        s.ellipse(cx, cy, 50 * k, 60 * k, bey, kab, 2.2)
        s.line(cx, cy - 60 * k, cx, cy - 27 * k, kab, 0.8); s.line(cx, cy + 34 * k, cx, cy + 60 * k, kab, 0.8)
        for sg in (-1, 1):                                                                  # yan karıncıklar
            X = lambda v: cx + sg * v * vk * k
            Yy = lambda v: cy + v * vk * k
            s.path([("M", X(3), Yy(-22)), ("Q", X(17), Yy(-30), X(15), Yy(-12)), ("Q", X(10), Yy(2), X(17), Yy(16)), ("Q", X(20), Yy(32), X(11), Yy(26)),
                    ("Q", X(2), Yy(6), X(3), Yy(-22))], fill=su, stroke=C_TEAL, sw=0.7, close=True)

    def nokta(pts, r=2.1):
        for x, y in pts: s.circle(x, y, r, kal, None, 0)
    cy = 92
    # CMV: karıncık çevresi
    cx = w / 2; beyin(cx, cy, 0.92, 1.12)
    nokta([(cx + sg * a, cy + b) for sg in (-1, 1) for a, b in ((8, -29), (16, -27), (20, -18), (17, -8), (15, 1), (18, 10), (22, 20), (20, 31), (13, 31))])
    # Toksoplazma: dağınık + geniş karıncık
    cx = w * 1.5; beyin(cx, cy, 1.0, 1.62)
    nokta([(cx + a, cy + b) for a, b in ((-40, -14), (-34, 26), (-24, 46), (-37, 8), (-12, -50), (14, -52), (36, -24), (40, 4), (31, 32), (17, 50), (-29, -39), (27, -42), (-4, 40), (39, 20), (4, -44))])
    # Zika: kabuk altı, küçük beyin
    cx = w * 2.5; beyin(cx, cy + 8, 0.66, 1.25)
    nokta([(cx + 26.5 * math.cos(math.radians(g)), cy + 8 + 32.5 * math.sin(math.radians(g))) for g in range(12, 372, 24)], 1.9)
    for i, (b, m) in enumerate((("CMV", "karıncıkların çevresinde (periventriküler), mikrosefali"), ("Toksoplazma", "beyne dağınık, karıncıklar geniş (hidrosefali)"),
                                ("Zika", "kabuğun hemen altında (subkortikal), ağır mikrosefali"))):
        s.text(w * (i + 0.5), 170, b, 9, "Sans-Sb", "middle", INK)
        s.para(w * (i + 0.5), 181, m, w - 14, 7.7, "Sans", "middle", INK2, 9.6)
    return s.done()


# ------------------------------------------------------------------ Bölüm 3
@fig
def hsg_duzenek():
    s = Sekil(252)
    s.title("Histerosalpingografi: kontrast maddenin izlediği yol")
    cx, y = 190, 44
    k = 1.25
    for sg in (-1, 1):      # tüpler
        pts = [("M", cx + sg * 34 * k, y + 17 * k), ("Q", cx + sg * 72 * k, y + 2 * k, cx + sg * 98 * k, y + 24 * k), ("Q", cx + sg * 112 * k, y + 38 * k, cx + sg * 104 * k, y + 52 * k)]
        s.path(pts, stroke=ET2, sw=9); s.path(pts, stroke=ET, sw=7.4); s.path(pts, stroke=C_TEAL, sw=2.4)
        for dx, dy in ((-9, 9), (-2, 12), (6, 10)):
            s.line(cx + sg * 104 * k, y + 51 * k, cx + sg * 104 * k + dx, y + 51 * k + dy, ET2, 1.4)
        s.ellipse(cx + sg * 80 * k, y + 56 * k, 15, 9, colors.HexColor("#F6EEDC"), C_GOLD, 0.8)
    rahim(s, cx, y, k, 5)
    X = lambda v: cx + v * k
    Yy = lambda v: y + v * k
    s.path([("M", X(-19), Yy(20)), ("Q", X(0), Yy(13.5), X(19), Yy(20)), ("Q", X(13), Yy(42), X(1.8), Yy(64)), ("L", X(1.8), Yy(82)), ("L", X(-1.8), Yy(82)), ("L", X(-1.8), Yy(64)), ("Q", X(-13), Yy(42), X(-19), Yy(20))], fill=C_TEAL, close=True)
    for sg in (-1, 1):      # periton boşluğuna dökülme
        s.path([("M", cx + sg * 104 * k - 12, y + 63 * k), ("Q", cx + sg * 104 * k - 14, y + 82 * k, cx + sg * 104 * k + 3, y + 80 * k), ("Q", cx + sg * 104 * k + 18, y + 76 * k, cx + sg * 104 * k + 10, y + 62 * k)], fill=colors.HexColor("#8FBFC2"), close=True)
    # kanül
    s.rect(cx - 2.6, Yy(82), 5.2, 62, colors.HexColor("#8A8F98"), None, 0, 1)
    s.poly([(cx - 9, Yy(100)), (cx + 9, Yy(100)), (cx + 3, Yy(90)), (cx - 3, Yy(90))], colors.HexColor("#5C6470"))
    s.rect(cx - 7, Yy(82) + 62, 14, 20, SOFT["teal"], C_TEAL, 0.9, 2)
    # etiketler
    def et(x, yy, bas, alt, tx, ty, anc="start"):
        s.line(x, yy, tx, ty, GREY, 0.6)
        ox = 4 if anc == "start" else -4
        s.text(tx + ox, ty + 1, bas, 8.4, "Sans-Sb", anc, INK)
        s.para(tx + ox, ty + 11.5, alt, 128, 7.5, "Sans", anc, INK2, 9.2)
    et(cx + 8, Yy(30), "2. Uterus boşluğu", "ters üçgen; ilk dolum filminde küçük polip ve miyom seçilir", 350, 34)
    et(cx + 98 * k, y + 24 * k, "3. Tüpler", "ince çizgi hâlinde dolar", 350, 82)
    et(cx + 104 * k + 10, y + 72 * k, "4. Periton boşluğuna dökülme", "tüpün ucunun açık olduğunu gösterir", 350, 122)
    et(cx + 5, Yy(98), "1. Kanül ve kontrast", "serviks ağzını kapatır; ılık kontrast yavaşça verilir", 350, 168)
    s.text(cx + 14, Yy(82) + 76, "enjektör", 7.6, "Sans-It", "start", GREY)
    s.text(cx - 80 * k, y + 76 * k, "over", 7.4, "Sans-It", "middle", GREY)
    return s.done()


@fig
def hsg_zaman():
    s = Sekil(92)
    s.title("HSG adet döngüsünün hangi gününde çekilir? (28 günlük döngü)")
    x0, x1 = 14, W - 14
    g = (x1 - x0) / 28.0
    X = lambda d: x0 + (d - 1) * g            # d. günün başı
    y, h = 26, 24
    s.rect(X(1), y, 5 * g, h, colors.HexColor("#E3B4AC"), None, 0, 0)
    s.rect(X(6), y, 7 * g, h, C_TEAL, None, 0, 0)
    s.rect(X(13), y, 3 * g, h, colors.HexColor("#F1DDAF"), None, 0, 0)
    s.rect(X(16), y, 13 * g, h, colors.HexColor("#DADDE6"), None, 0, 0)
    for d in range(1, 29): s.text(X(d) + g / 2, y + h + 10, str(d), 6.6, "Sans", "middle", GREY)
    s.text(X(1) + 2.5 * g, y + 15, "adet", 8, "Sans-Md", "middle", INK)
    s.text(X(6) + 3.5 * g, y + 15, "HSG dönemi", 8.6, "Sans-Sb", "middle", colors.white)
    s.text(X(13) + 1.5 * g, y + 15, "yumurtlama", 6.9, "Sans-Md", "middle", INK)
    s.text(X(16) + 6.5 * g, y + 15, "çekilmez: erken gebelik olabilir, endometriyum kalın", 7.9, "Sans-Md", "middle", INK)
    s.text(X(1), y + h + 26, "Kanama bitmeden çekilirse pıhtı boşlukta polip gibi görünür, kontrast ve endometriyum dokusu damarlara ve tüplere itilebilir.", 7.5, "Sans", "start", INK2)
    return s.done()


def _panel(s, x, y, w, h, ad, alt):
    s.rect(x, y, w, h, KOYU, None, 0, 4)
    s.text(x + w / 2, y + h + 12, ad, 8.5, "Sans-Sb", "middle", INK)
    s.para(x + w / 2, y + h + 22, alt, w - 2, 7.3, "Sans", "middle", INK2, 8.8)


def _ucgen(s, cx, y, k=1.0, fill=BEYAZ):
    X = lambda v: cx + v * k
    Yy = lambda v: y + v * k
    s.path([("M", X(-20), Yy(0)), ("Q", X(0), Yy(4), X(20), Yy(0)), ("Q", X(10), Yy(20), X(2.4), Yy(38)), ("L", X(2.4), Yy(56)), ("L", X(-2.4), Yy(56)), ("L", X(-2.4), Yy(38)), ("Q", X(-10), Yy(20), X(-20), Yy(0))], fill=fill, close=True)


def _tup(s, cx, y, sg, dokulme=True, uzun=1.0):
    s.path([("M", cx + sg * 20, y), ("Q", cx + sg * 33, y - 10, cx + sg * (20 + 24 * uzun), y + 4 * uzun)] +
           ([("Q", cx + sg * 53, y + 14, cx + sg * 47, y + 24)] if uzun >= 1 else []), stroke=BEYAZ, sw=1.5)
    if dokulme:
        s.path([("M", cx + sg * 47, y + 24), ("Q", cx + sg * 58, y + 27, cx + sg * 53, y + 36), ("Q", cx + sg * 44, y + 42, cx + sg * 38, y + 34), ("Q", cx + sg * 38, y + 27, cx + sg * 47, y + 24)], fill=colors.HexColor("#B9BCC2"), close=True)


@fig
def hsg_goruntuler():
    s = Sekil(272)
    s.title("HSG’de normal ve anormal görüntüler (şematik; beyaz = kontrast madde)")
    ara = 7; w = (W - 3 * ara) / 4.0; h = 82
    yer = [(i * (w + ara), 22 + j * 128) for j in range(2) for i in range(4)]
    P0 = [("Normal", "ters üçgen, iki tüp ince, iki yanda dökülme"),
          ("Proksimal tıkanıklık", "sol tüp hiç dolmuyor; spazm da aynı görüntüyü verir"),
          ("Hidrosalpenks", "tüp ucu kapalı, sosis gibi geniş, dökülme yok"),
          ("Submukoz miyom, polip", "düzgün kenarlı, yuvarlak dolma defekti"),
          ("Sineşi (Asherman)", "düzensiz, köşeli dolma defektleri"),
          ("Septat uterus", "V biçiminde iki boşluk, dar açı"),
          ("Bikornuat uterus", "iki boynuz, geniş açı; kesin ayırım dış konturla"),
          ("Unikornuat uterus", "bir yana yatık tek boşluk, tek tüp")]
    for i, ((x, y), (a, b)) in enumerate(zip(yer, P0)):
        _panel(s, x, y, w, h, a, b)
        cx = x + w / 2; yu = y + 20
        if i in (0, 1, 2, 3, 4): _ucgen(s, cx, yu)
        if i in (0, 3, 4): _tup(s, cx, yu, -1); _tup(s, cx, yu, 1)
        if i == 1: _tup(s, cx, yu, -1)
        if i == 2:
            _tup(s, cx, yu, -1)
            s.path([("M", cx + 20, yu), ("Q", cx + 29, yu - 9, cx + 37, yu - 2)], stroke=BEYAZ, sw=1.6)
            s.path([("M", cx + 36, yu - 4), ("Q", cx + 58, yu - 4, cx + 55, yu + 18), ("Q", cx + 51, yu + 42, cx + 36, yu + 34), ("Q", cx + 28, yu + 26, cx + 40, yu + 18), ("Q", cx + 42, yu + 8, cx + 36, yu - 4)], fill=BEYAZ, close=True)
        if i == 3: s.circle(cx - 4, yu + 11, 5.6, colors.HexColor("#6E7480"))
        if i == 4:
            s.poly([(cx - 13, yu + 4), (cx - 5, yu + 7), (cx - 9, yu + 13)], KOYU); s.poly([(cx + 3, yu + 3), (cx + 12, yu + 6), (cx + 6, yu + 15), (cx + 2, yu + 10)], KOYU)
            s.poly([(cx - 5, yu + 20), (cx + 2, yu + 17), (cx + 1, yu + 25)], KOYU)
        if i in (5, 6):
            d = 13 if i == 5 else 25; dy = 0 if i == 5 else -5
            for sg in (-1, 1):
                s.path([("M", cx + sg * (d - 6), yu + dy), ("L", cx + sg * (d + 6), yu + dy + 2), ("Q", cx + sg * (d * 0.75), yu + 20, cx + sg * 2.5, yu + 40), ("L", cx, yu + 38 if i == 5 else yu + 34)], fill=BEYAZ, close=True)
                s.path([("M", cx + sg * (d + 5), yu + dy + 1), ("Q", cx + sg * (d + 14), yu - 7 + dy, cx + sg * (d + 20), yu + 9 + dy)], stroke=BEYAZ, sw=1.4)
            s.rect(cx - 2.4, yu + 36, 4.8, 20, BEYAZ, None, 0, 0)
        if i == 7:
            s.path([("M", cx + 15, yu - 3), ("L", cx + 24, yu + 3), ("Q", cx + 14, yu + 22, cx + 2.4, yu + 40), ("L", cx + 2.4, yu + 56), ("L", cx - 2.4, yu + 56), ("L", cx - 2.4, yu + 38), ("Q", cx + 9, yu + 18, cx + 15, yu - 3)], fill=BEYAZ, close=True)
            s.path([("M", cx + 21, yu), ("Q", cx + 36, yu - 12, cx + 43, yu + 6), ("Q", cx + 47, yu + 16, cx + 42, yu + 24)], stroke=BEYAZ, sw=1.5)
    return s.done()


# ------------------------------------------------------------------ Bölüm 4
def _buji(s, x, y, boy, cap, renk=colors.HexColor("#C3C9D2"), kenar=colors.HexColor("#6B7482")):
    """Yatay duran, ucu yuvarlak ve hafif kıvrık buji. x sol uç, y eksen, cap çap (pt); boy ucun ucuna kadar."""
    for kal, col in ((cap, kenar), (cap - 1.4, renk)):
        p = Path(fillColor=None, strokeColor=col, strokeWidth=kal, strokeLineCap=1)
        xb = x + boy - cap / 2.0
        p.moveTo(x + cap / 2.0, s.Y(y)); p.lineTo(x + boy * 0.70, s.Y(y))
        p.curveTo(x + boy * 0.82, s.Y(y), x + boy * 0.90, s.Y(y - 3), xb, s.Y(y - 9))
        s.d.add(p)


@fig
def hegar_set():
    s = Sekil(232)
    s.title("Hegar bujileri: numara, milimetre olarak çaptır")
    mm = 2.835           # 1 mm = 2,835 pt: çaplar gerçek boyutta
    nolar = [3, 4, 5, 6, 7, 8, 9, 10]
    y = 36
    for n in nolar:
        cap = n * mm
        y += cap / 2.0
        s.text(28, y + 3, f"No. {n}", 8.6, "Sans-Sb", "middle", C_ACC if n == 8 else INK)
        _buji(s, 54, y, 262, cap)
        s.text(328, y + 3, f"çap {n} mm", 8, "Sans", "start", INK2)
        y += cap / 2.0 + 4.4
    s.para(386, 54, "Çaplar gerçek boyutta çizildi; boylar kısaltıldı.", W - 390, 7.6, "Sans-It", "start", GREY, 9.4)
    s.para(386, 96, "Her adımda çap 1 mm artar (bazı setlerde 0,5 mm).", W - 390, 7.8, "Sans", "start", INK2, 9.6)
    s.para(386, 146, "No. 8: servikal yetmezlik için klasik sınama numarası (4.5).", W - 390, 7.8, "Sans", "start", INK2, 9.6)
    return s.done()


@fig
def hegar_teknik():
    s = Sekil(224)
    s.title("Buji uterusun eksenini izlemelidir")
    w = W / 3.0
    baslik = [("1. Tenakulumla çekilir", "serviks ile uterus gövdesi arasındaki açı düzelir", "teal"),
              ("2. İç ağız geçilir, durulur", "buji iç ağzı 1-2 cm geçince ilerletilmez", "teal"),
              ("Yanlış yön", "eksene uymayan uç duvara girer: yanlış yol, delinme", "acc")]
    for i, (b, a, t) in enumerate(baslik):
        x = i * w; cx = x + w / 2; y = 30
        # yandan görünüş: gövde öne (sola) eğik
        egik = 34 if i in (0, 2) else 12
        s.rect(x + 4, 22, w - 8, 140, colors.HexColor("#FBFAF7"), RULE, 0.6, 4)
        ox, oy = cx + 14, 106        # iç ağız
        top = (ox - egik - 12, y + 22)
        s.path([("M", ox - 11, oy + 2), ("Q", top[0] - 30, top[1] + 34, top[0] - 16, top[1] - 4), ("Q", top[0] + 6, top[1] - 22, top[0] + 28, top[1] + 2),
                ("Q", ox + 18, oy - 26, ox + 11, oy), ("L", ox + 12, oy + 34), ("L", ox - 12, oy + 34)], fill=ET, stroke=ET2, sw=0.9, close=True)
        s.path([("M", ox, oy + 34), ("L", ox, oy), ("Q", ox - 4, oy - 24, top[0] + 6, top[1] + 10)], stroke=BOS, sw=6)
        s.path([("M", ox, oy + 34), ("L", ox, oy), ("Q", ox - 4, oy - 24, top[0] + 6, top[1] + 10)], stroke=ET2, sw=0.5, dash=[2, 2])
        if i == 0:
            s.line(ox + 22, oy + 55, ox + 10, oy + 28, GREY, 2.2); s.arrow(ox + 24, oy + 26, ox + 34, oy + 48, C_TEAL, 1.6, 6); s.text(ox + 16, oy - 1 + 22, "tenakulum", 7.2, "Sans-Md", "start", C_TEAL)
            s.text(ox + 20, oy + 40, "", 7)
        if i == 1:
            s.path([("M", ox, oy + 54), ("L", ox, oy), ("Q", ox - 1, oy - 8, ox - 5, oy - 14)], stroke=colors.HexColor("#6B7482"), sw=5)
            s.line(ox - 24, oy, ox + 24, oy, C_ACC, 0.9, [3, 2]); s.text(ox + 26, oy + 3, "iç ağız", 7.4, "Sans-Md", "start", C_ACC)
        if i == 2:
            s.path([("M", ox, oy + 54), ("L", ox, oy - 2), ("L", ox + 19, oy - 34)], stroke=colors.HexColor("#6B7482"), sw=5)
            s.circle(ox + 19, oy - 34, 8, None, C_ACC, 1.4)
        s.text(cx, 178, b, 8.8, "Sans-Sb", "middle", C_ACC if t == "acc" else INK)
        s.para(cx, 190, a, w - 14, 7.6, "Sans", "middle", INK2, 9.4)
    return s.done()
