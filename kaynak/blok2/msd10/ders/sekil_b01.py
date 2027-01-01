# -*- coding: utf-8 -*-
# Bolum 1 sekilleri: deri kesiti, lezyon kesitleri, karar agaci, diyaskopi, dizilim
import math
from sekil import *

DERI = colors.HexColor("#F3D9C6")      # epidermis
KORN = colors.HexColor("#E3BFA3")      # stratum korneum
DERM = colors.HexColor("#FAEEE6")      # dermis
YAG = colors.HexColor("#FBF3D6")       # subkutan yag
DAMAR = colors.HexColor("#C0392B")
SIVI = colors.HexColor("#CFE5EE")
IRIN = colors.HexColor("#F0E2A0")
SOLID = colors.HexColor("#D98E73")


@fig
def deri_kesiti():
    s = Sekil(212)
    x0, w, u = 10, 250, 6                # u: ust kenar
    s.rect(x0, u, w, 12, KORN, None, r=0)
    s.rect(x0, u + 12, w, 32, DERI, None, r=0)
    s.rect(x0, u + 44, w, 84, DERM, None, r=0)
    s.rect(x0, u + 128, w, 50, YAG, None, r=0)
    n = 12; ad = w / n                   # epidermis-dermis siniri (dalgali)
    pts = [("M", x0, u + 44)]
    for i in range(n):
        pts += [("Q", x0 + ad * (i + 0.25), u + 54, x0 + ad * (i + 0.5), u + 44), ("Q", x0 + ad * (i + 0.75), u + 34, x0 + ad * (i + 1), u + 44)]
    s.path(pts, None, INK2, 1.3)
    for i in range(24):                  # bazal hucreler + melanositler
        xx = x0 + 5 + i * (w - 10) / 23
        yy = u + 38 + 4.6 * math.sin(2 * math.pi * (xx - x0) / ad)
        mel = i in (4, 11, 18)
        s.circle(xx, yy, 2.7, colors.HexColor("#6B4A2B") if mel else colors.white, colors.HexColor("#6B4A2B") if mel else ACC, 0.6)
    for cx in (52, 112, 172, 232):       # kapillerler
        s.path([("M", cx - 7, u + 94), ("L", cx - 7, u + 62), ("Q", cx, u + 52, cx + 7, u + 62), ("L", cx + 7, u + 94)], None, DAMAR, 1.3)
    s.line(x0 + 8, u + 95, x0 + w - 8, u + 95, DAMAR, 2.2)
    for i in range(9):                   # yag lobulleri
        s.circle(x0 + 16 + i * 27.3, u + 146 + (i % 2) * 14, 10.5, colors.HexColor("#FFFBEA"), GOLD, 0.6)
    s.rect(x0, u, w, 178, None, INK2, 0.9, r=0)
    xa = x0 + w + 14; mw = W - xa - 2
    def etk(y, hedef, bas, acik):
        s.line(xa - 3, y - 3, x0 + w + 1, hedef, GREY, 0.6)
        s.text(xa, y, bas, 8.8, "Sans-Sb", "start", INK)
        s.para(xa, y + 10.5, acik, mw, 7.7, fill=INK2, lead=9.6)
    etk(14, u + 6, "Stratum korneum", "Ölü, çekirdeksiz keratin hücreleri; fazla birikirse skuam")
    etk(46, u + 28, "Epidermis", "Damarsız; en altta bazal hücreler ve aralarında melanositler (koyu)")
    etk(90, u + 84, "Dermis", "Kapiller damarlar, sinirler, kollajen, kıl folikülü ve bezlerin kökü")
    etk(142, u + 154, "Subkutan yağ doku", "Derin nodüllerin yeri (örneğin eritema nodozum)")
    s.para(x0, 198, "Yalnız epidermisi ilgilendiren kayıp iz bırakmadan kapanır; bazal tabakanın altına, dermise inen kayıp skarla iyileşir.", W - 20, 8.2, "Sans-Md", fill=INK)
    return s.done()


def _zemin(s, x, y, w, ust=8, yuk=40):
    """kucuk deri kesiti: epidermis seridi + dermis"""
    s.rect(x, y, w, ust, DERI, None, r=0)
    s.rect(x, y + ust, w, yuk - ust, DERM, None, r=0)
    s.line(x, y + ust, x + w, y + ust, ACC, 0.7)
    s.line(x, y + yuk, x + w, y + yuk, RULE, 0.7)


@fig
def lezyon_kesitleri():
    """Oniki elementer lezyonun sematik kesiti"""
    kol, sat = 4, 3
    pw, ph = (W - 18) / kol, 92
    s = Sekil(sat * ph + 4)
    AD = [("Makül", "düz; yalnız renk"), ("Papül", "kabarık, solid, <1 cm"), ("Plak", "yayvan, platform, >1 cm"), ("Nodül", "solid, derin, >1 cm"),
          ("Vezikül", "sıvı dolu, <0,5 cm"), ("Bül", "sıvı dolu, >0,5 cm"), ("Püstül", "irin dolu"), ("Ürtika", "dermiste geçici ödem"),
          ("Erozyon", "epidermis kaybı"), ("Ülser", "dermise inen kayıp"), ("Fissür", "çizgisel derin yarık"), ("Atrofi", "incelme, çökme")]
    for i, (ad, alt) in enumerate(AD):
        x = 3 + (i % kol) * (pw + 4); y = 2 + (i // kol) * ph
        s.rect(x, y, pw, ph - 6, colors.HexColor("#FDFCFA"), RULE, 0.6, 4)
        zx, zy, zw = x + 8, y + 26, pw - 16
        _zemin(s, zx, zy, zw)
        m = zx + zw / 2
        if ad == "Makül":
            s.rect(m - 15, zy, 30, 8, colors.HexColor("#A9745A"), None, r=0)
        elif ad == "Papül":
            s.path([("M", m - 11, zy), ("Q", m, zy - 20, m + 11, zy)], SOLID, ACC, 0.8, close=True)
            s.rect(m - 11, zy, 22, 8, SOLID, None, r=0)
        elif ad == "Plak":
            s.path([("M", m - 32, zy), ("Q", m - 30, zy - 9, m - 22, zy - 9), ("L", m + 22, zy - 9), ("Q", m + 30, zy - 9, m + 32, zy)], SOLID, ACC, 0.8, close=True)
            s.rect(m - 32, zy, 64, 8, SOLID, None, r=0)
        elif ad == "Nodül":
            s.path([("M", m - 24, zy), ("Q", m, zy - 15, m + 24, zy)], DERI, ACC, 0.8, close=True)
            s.ellipse(m, zy + 15, 21, 14, SOLID, ACC, 0.8)
        elif ad in ("Vezikül", "Püstül"):
            s.path([("M", m - 11, zy + 4), ("Q", m, zy - 22, m + 11, zy + 4)], IRIN if ad == "Püstül" else SIVI, GOLD if ad == "Püstül" else TEAL, 0.9, close=True)
        elif ad == "Bül":
            s.path([("M", m - 30, zy + 6), ("Q", m, zy - 34, m + 30, zy + 6)], SIVI, TEAL, 0.9, close=True)
        elif ad == "Ürtika":
            s.path([("M", m - 30, zy), ("Q", m - 26, zy - 10, m - 14, zy - 10), ("L", m + 14, zy - 10), ("Q", m + 26, zy - 10, m + 30, zy)], DERI, ACC, 0.8, close=True)
            for dx, dy in ((-20, 14), (-10, 20), (0, 13), (10, 21), (20, 15), (-15, 27), (5, 28), (16, 27)):
                s.circle(m + dx, zy + dy, 2.2, SIVI, TEAL, 0.5)
        elif ad == "Erozyon":
            s.rect(m - 20, zy - 1, 40, 7, colors.HexColor("#FDFCFA"), None, r=0)
            s.line(m - 20, zy + 6, m + 20, zy + 6, ACC, 1.1)
        elif ad == "Ülser":
            s.path([("M", m - 22, zy - 1), ("Q", m - 14, zy + 26, m, zy + 27), ("Q", m + 14, zy + 26, m + 22, zy - 1)], colors.HexColor("#FDFCFA"), ACC, 1.0, close=True)
            s.line(m - 21, zy - 0.6, m + 21, zy - 0.6, colors.HexColor("#FDFCFA"), 1.6)
            for dx in (-9, 0, 9): s.circle(m + dx, zy + 24 - abs(dx) * 0.25, 1.3, DAMAR, None)
        elif ad == "Fissür":
            s.poly([(m - 4, zy - 1), (m + 4, zy - 1), (m, zy + 25)], colors.HexColor("#FDFCFA"), ACC, 0.9)
            s.line(m - 3.4, zy - 0.6, m + 3.4, zy - 0.6, colors.HexColor("#FDFCFA"), 1.6)
            s.circle(m, zy + 27, 1.5, DAMAR, None)
        elif ad == "Atrofi":
            s.rect(m - 28, zy - 1, 56, 9, colors.HexColor("#FDFCFA"), None, r=0)
            s.path([("M", m - 28, zy), ("Q", m, zy + 16, m + 28, zy), ("L", m + 28, zy + 8), ("Q", m, zy + 18, m - 28, zy + 8)], DERI, None, 0.8, close=True)
            s.path([("M", m - 28, zy + 8), ("Q", m, zy + 19, m + 28, zy + 8)], None, ACC, 0.7)
        s.text(x + pw / 2, y + ph - 19, ad, 8.6, "Sans-Sb")
        s.text(x + pw / 2, y + ph - 10, alt, 7.0, "Sans", fill=INK2)
    return s.done()


@fig
def lezyon_agaci():
    """Lezyonu adlandirmak: dort soru"""
    s = Sekil(304)
    c = W / 2
    s.box(c - 110, 2, 220, 24, "Lezyon deriden kabarık mı?", tone="ink")
    s.elbow([(c - 60, 26), (c - 60, 40), (78, 40), (78, 54)]); s.text(c - 66, 36.5, "Hayır, düz", 7.8, "Sans-Md", "end", INK2)
    s.box(8, 56, 140, 24, "Yalnız renk değişmiş", tone="teal")
    s.arrow(44, 80, 44, 106); s.arrow(112, 80, 112, 106)
    s.box(8, 108, 66, 34, "Makül", ("<1 cm",), "teal")
    s.box(82, 108, 66, 34, "Yama", (">1 cm",), "teal")
    s.elbow([(c + 60, 26), (c + 60, 40), (334, 40), (334, 54)]); s.text(c + 66, 36.5, "Evet", 7.8, "Sans-Md", "start", INK2)
    s.box(244, 56, 180, 24, "İçinde sıvı ya da irin var mı?", tone="ink")
    s.elbow([(300, 80), (300, 93), (246, 93), (246, 106)]); s.text(296, 89.5, "Hayır, solid", 7.6, "Sans-Md", "end", INK2)
    s.elbow([(362, 80), (362, 93), (414, 93), (414, 106)]); s.text(366, 89.5, "Evet", 7.6, "Sans-Md", "start", INK2)
    for i, (a, b) in enumerate([("Papül", "<1 cm"), ("Plak", ">1 cm, yayvan"), ("Nodül", ">1 cm, derin")]):
        s.box(158 + i * 60, 108, 57, 34, a, (b,), "acc", bsize=6.9)
    for i, (a, b) in enumerate([("Vezikül", "sıvı, <0,5 cm"), ("Bül", "sıvı, >0,5 cm"), ("Püstül", "irin")]):
        s.box(341 + i * 47, 108, 45, 34, a, (b,), "gold", tsize=8.0, bsize=6.3)
    s.line(8, 158, W - 8, 158, RULE, 0.8)
    s.box(c - 160, 168, 320, 24, "Yüzeyde ne oldu? (çoğu sekonder lezyon)", tone="ink")
    ALT = [("Doku eksik", ["Erozyon: epidermis", "Ülser: dermise iner", "Ekskoriasyon: tırnak izi", "Ragat, fissür: çizgisel"], "acc"),
           ("İnce ya da sert", ["Atrofi: incelmiş", "Skleroz: sertleşmiş", "Skar: yara yerinde iz", "Likenifikasyon: kalın"], "teal"),
           ("Üstünde bir şey var", ["Skuam: kuru keratin pulu", "Krut: kurumuş serum,", "kan ya da irin"], "gold")]
    bw = (W - 32) / 3
    for i, (a, b, t) in enumerate(ALT):
        x = 8 + i * (bw + 8)
        xc = min(max(x + bw / 2, c - 150), c + 150)
        s.arrow(xc, 192, xc, 208)
        s.rect(x, 210, bw, 84, SOFT[t], STRONG[t], 1.0, 4)
        s.text(x + bw / 2, 225, a, 9, "Sans-Sb")
        for j, l in enumerate(b): s.text(x + bw / 2, 241 + j * 13, l, 8, "Sans", fill=INK2)
    return s.done()


@fig
def diyaskopi():
    s = Sekil(176)
    pw = (W - 16) / 2
    for i, (ad, kan_disi) in enumerate([("Eritem: kan damarın içinde", False), ("Purpura: kan damarın dışında", True)]):
        x = 2 + i * (pw + 12)
        s.rect(x, 2, pw, 170, colors.HexColor("#FDFCFA"), RULE, 0.6, 4)
        s.text(x + pw / 2, 17, ad, 9.2, "Sans-Sb")
        yw = (pw - 30) / 2
        for j, bas in enumerate((False, True)):
            zx = x + 10 + j * (yw + 10); zy = 66
            s.text(zx + yw / 2, 32, "Camla bastırınca" if bas else "Bastırmadan önce", 7.8, "Sans-Md", fill=INK2)
            kizar = (not bas) or kan_disi
            s.rect(zx, zy, yw, 9, colors.HexColor("#E08A7B") if kizar else DERI, None, r=0)
            s.rect(zx, zy + 9, yw, 46, DERM, None, r=0)
            for k in range(3):
                cx = zx + yw * (0.2 + 0.3 * k)
                if bas:
                    s.line(cx - 3, zy + 46, cx - 3, zy + 18, colors.HexColor("#D9B2AA"), 0.8); s.line(cx + 3, zy + 46, cx + 3, zy + 18, colors.HexColor("#D9B2AA"), 0.8)
                else:
                    s.path([("M", cx - 6, zy + 46), ("L", cx - 6, zy + 22), ("Q", cx, zy + 10, cx + 6, zy + 22), ("L", cx + 6, zy + 46)], None, DAMAR, 2.2 if not kan_disi else 1.2)
            if kan_disi:
                for a, b in ((0.1, 22), (0.34, 30), (0.5, 20), (0.66, 34), (0.9, 24), (0.42, 42), (0.78, 44), (0.18, 40)):
                    s.circle(zx + yw * a, zy + b, 2.3, DAMAR, None)
            if bas:
                s.rect(zx - 3, zy - 9, yw + 6, 7, colors.HexColor("#DDEBF2"), TEAL, 0.9, 1.5)
                for k in (0.25, 0.75): s.arrow(zx + yw * k, zy - 27, zx + yw * k, zy - 11, TEAL, 1.2, 5)
        son = "Kan yana itilir, kızarıklık kaybolur: diyaskopide solar." if not kan_disi else "Dışarı çıkmış eritrosit itilemez, renk kalır: diyaskopide solmaz."
        s.para(x + pw / 2, 142, son, pw - 20, 8.4, "Sans-Md", "middle", INK)
    return s.done()


@fig
def dizilim_sekilleri():
    kol = 4; pw, ph = (W - 18) / kol, 78
    s = Sekil(2 * ph + 4)
    R = SOLID
    AD = [("Punktat", "nokta gibi"), ("Guttat", "damla büyüklüğünde"), ("Nummuler", "madeni para gibi"), ("Anüler", "halka; ortası açık"),
          ("Arkuat", "yay, yarım halka"), ("Sirsine", "dairesel, kıvrımlı kenarlı"), ("Lineer", "bir çizgi boyunca"), ("Grupe", "kümelenmiş")]
    for i, (ad, alt) in enumerate(AD):
        x = 3 + (i % kol) * (pw + 4); y = 2 + (i // kol) * ph
        s.rect(x, y, pw, ph - 5, colors.HexColor("#FDFCFA"), RULE, 0.6, 4)
        cx, cy = x + pw / 2, y + 25
        if ad == "Punktat":
            for a, b in ((-28, -6), (-16, 8), (-6, -10), (4, 5), (14, -7), (24, 9), (32, -3), (-36, 10)): s.circle(cx + a, cy + b, 1.4, R, None)
        elif ad == "Guttat":
            for a, b in ((-28, -4), (-12, 8), (2, -8), (14, 7), (28, -4)): s.circle(cx + a, cy + b, 4.2, R, None)
        elif ad == "Nummuler":
            for a in (-22, 22): s.circle(cx + a, cy, 13.5, R, None)
        elif ad == "Anüler":
            s.circle(cx, cy, 16, None, R, 5)
        elif ad == "Arkuat":
            s.path([("M", cx - 20, cy + 10), ("Q", cx, cy - 26, cx + 20, cy + 10)], None, R, 5)
        elif ad == "Sirsine":
            s.circle(cx - 20, cy, 11, None, R, 3.6); s.circle(cx, cy - 4, 10, None, R, 3.6); s.circle(cx + 20, cy + 1, 12, None, R, 3.6)
        elif ad == "Lineer":
            for k in range(7): s.circle(cx - 33 + k * 11, cy + 10 - k * 3.2, 3.2, R, None)
        elif ad == "Grupe":
            for a, b in ((-8, -6), (2, -9), (10, -3), (-3, 2), (6, 7), (-10, 8), (-16, 0), (16, 6)): s.circle(cx + a, cy + b, 3.6, SIVI, TEAL, 0.9)
        s.text(cx, y + ph - 18, ad, 8.6, "Sans-Sb")
        s.text(cx, y + ph - 9.5, alt, 7.0, "Sans", fill=INK2)
    return s.done()
