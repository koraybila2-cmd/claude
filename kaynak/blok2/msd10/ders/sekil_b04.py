# -*- coding: utf-8 -*-
# Bolum 4 sekilleri: flora dengesi, mikroskopta dort gorunum, akinti algoritmasi
import math
from sekil import *

EPI = colors.HexColor("#F6D9CC")
EPK = colors.HexColor("#C98A73")
LAKT = colors.HexColor("#2F6F73")
GARD = colors.HexColor("#9C3D54")
CEK = colors.HexColor("#B98A9B")


def _cubuk(s, x, y, a, L=11, w=3.4, c=LAKT):
    dx, dy = math.cos(a) * L / 2, math.sin(a) * L / 2
    s.line(x - dx, y - dy, x + dx, y + dy, c, w)


def _hucre(s, x, y, r=24, nokta=False):
    """yassi epitel hucresi: koseli, soluk, kucuk cekirdekli"""
    pts = []
    for i in range(7):
        a = i * 2 * math.pi / 7 + 0.3
        k = 1.0 if i % 2 else 0.86
        pts.append((x + math.cos(a) * r * k * 1.12, y + math.sin(a) * r * k * 0.9))
    s.poly(pts, EPI, EPK, 0.8)
    s.circle(x, y, r * 0.2, CEK, None)
    if nokta:
        import random
        rnd = random.Random(7)
        n = 0
        while n < 92:
            a = rnd.random() * 2 * math.pi; q = math.sqrt(rnd.random())
            px = x + math.cos(a) * r * q * 1.06; py = y + math.sin(a) * r * q * 0.88
            if (px - x) ** 2 + (py - y) ** 2 < (r * 0.24) ** 2: continue
            s.circle(px, py, 1.25, GARD, None); n += 1
        for i in range(40):
            a = i * 2 * math.pi / 40
            s.circle(x + math.cos(a) * r * 1.04, y + math.sin(a) * r * 0.84, 1.3, GARD, None)


@fig
def flora_denge():
    s = Sekil(206)
    pw = (W - 30) / 2
    for i, (bas, alt) in enumerate((("Dengeli flora", "pH 3,8-4,5"), ("Bakteriyel vajinoz", "pH 4,5'in üstünde"))):
        x = 2 + i * (pw + 26)
        s.rect(x, 2, pw, 202, colors.HexColor("#FDFCFA"), RULE, 0.7, 5)
        s.text(x + pw / 2, 18, bas, 10.2, "Sans-Sb"); s.text(x + pw / 2, 31, alt, 8.6, "Sans-Md", fill=TEAL if i == 0 else ACC)
        # epitel: uc sira yassi hucre
        for r in range(3):
            for k in range(7):
                cx = x + 24 + k * (pw - 48) / 6 + (5 if r % 2 else -2); cy = 122 + r * 14
                s.ellipse(cx, cy, 15.5, 6.6, EPI, EPK, 0.6); s.ellipse(cx, cy, 3.6, 2.2, CEK, None)
        s.text(x + 8, 166, "yassı epitel", 7.2, "Sans", "start", INK2)
        if i == 0:
            import random
            rnd = random.Random(3)
            for _ in range(36): _cubuk(s, x + 16 + rnd.random() * (pw - 32), 50 + rnd.random() * 56, rnd.random() * 3.1)
            _cubuk(s, x + 120, 82, 0.4, c=GARD, L=4)
            s.para(x + pw / 2, 180, "Laktobasiller glikojenden laktik asit yapar; asit öteki bakterileri baskılar.", pw - 16, 8.2, "Sans-Md", "middle", INK, 10.6)
        else:
            import random
            rnd = random.Random(5)
            for _ in range(130):
                px = x + 12 + rnd.random() * (pw - 24); py = 46 + rnd.random() * 66
                s.circle(px, py, 1.5, GARD, None)
            for _ in range(9):
                px = x + 20 + rnd.random() * (pw - 40); py = 52 + rnd.random() * 50
                s.path([("M", px - 5, py), ("Q", px, py - 5, px + 5, py)], None, C_PLUM, 1.5)
            _cubuk(s, x + 60, 62, 0.9); _cubuk(s, x + 170, 90, 2.1)
            for k in range(60): s.circle(x + 9 + k * (pw - 18) / 59, 113.5 + (k % 2) * 1.4, 1.5, GARD, None)
            s.para(x + pw / 2, 180, "Laktobasil azalır, anaeroplar çoğalır ve epitele yapışır. Dokuya girmedikleri için nötrofil gelmez.", pw - 16, 8.2, "Sans-Md", "middle", INK, 10.6)
    s.arrow(2 + pw + 3, 88, 2 + pw + 24, 88, INK2, 1.6, 6)
    return s.done()


@fig
def mikroskop_dort():
    s = Sekil(190)
    pw = W / 4; R = 52
    AD = [("Normal", "epitel hücresi + laktobasil", "pH 3,8-4,5"), ("Bakteriyel vajinoz", "ipucu hücresi; PNL yok", "pH > 4,5"),
          ("Trikomoniyaz", "hareketli parazit + bol PNL", "pH > 4,5"), ("Kandida vajiniti", "maya ve yalancı hif", "pH ≤ 4,5")]
    for i, (a, b, c) in enumerate(AD):
        cx = pw * i + pw / 2; cy = 74
        s.text(cx, 13, a, 9.4, "Sans-Sb")
        s.circle(cx, cy, R, colors.HexColor("#FBFAF5"), INK2, 1.3)
        if i == 0:
            _hucre(s, cx - 8, cy - 4, 25)
            for px, py, an in ((-36, 8, .5), (-28, 30, 1.9), (-4, 38, .1), (22, 30, 2.4), (32, 8, 1.2), (30, -18, .3), (8, -38, 2.7), (-22, -36, .9), (14, 20, 1.5), (-40, -14, 1.3)): _cubuk(s, cx + px, cy + py, an, 10, 3)
        elif i == 1:
            _hucre(s, cx, cy, 31, True)
            import random
            rnd = random.Random(11)
            for _ in range(34):
                an = rnd.random() * 6.28; q = 38 + rnd.random() * 10
                s.circle(cx + math.cos(an) * q, cy + math.sin(an) * q, 1.3, GARD, None)
        elif i == 2:
            for px, py, an in ((-20, -14, -0.6), (18, 16, 2.4)):
                x, y = cx + px, cy + py
                s.ellipse(x, y, 11, 8, colors.HexColor("#DCE8E8"), TEAL, 1.0); s.ellipse(x + 2, y - 1, 3, 2.2, TEAL, None)
                for k in range(4):
                    b0 = an + math.pi + (k - 1.5) * 0.32
                    x1, y1 = x + math.cos(b0) * 10, y + math.sin(b0) * 7.5
                    x2, y2 = x + math.cos(b0) * 23, y + math.sin(b0) * 21
                    s.path([("M", x1, y1), ("Q", (x1 + x2) / 2 + 4, (y1 + y2) / 2 - 4, x2, y2)], None, TEAL, 0.9)
                s.line(x + math.cos(an) * 10, y + math.sin(an) * 7, x + math.cos(an) * 17, y + math.sin(an) * 13, TEAL, 1.3)
            for px, py in ((16, -24), (-26, 20), (34, -6), (-4, 34), (-2, -38), (-38, 2)):
                x, y = cx + px, cy + py
                s.circle(x, y, 6.6, colors.HexColor("#F3E3E8"), C_PLUM, 0.7)
                for dx, dy in ((-2.3, -1.2), (2, -1.8), (0, 2.2)): s.circle(x + dx, y + dy, 1.9, C_PLUM, None)
        else:
            z = [(-40, 18), (-26, 9), (-11, 3), (4, -4), (19, -12), (33, -20)]
            for (ax, ay), (bx, by) in zip(z, z[1:]): s.line(cx + ax, cy + ay, cx + bx, cy + by, GOLD, 5.2)
            for ax, ay in z[1:-1]: s.circle(cx + ax, cy + ay, 2.1, colors.white, None)
            for (ax, ay), (bx, by) in (((-11, 3), (-6, 20)), ((-6, 20), (3, 35))): s.line(cx + ax, cy + ay, cx + bx, cy + by, GOLD, 5.2)
            s.circle(cx - 6, cy + 20, 2.1, colors.white, None)
            for px, py in ((-22, -24), (-14, -30), (26, 18), (33, 25), (0, -22), (10, 30), (-30, 30)): s.ellipse(cx + px, cy + py, 4.3, 5.2, colors.HexColor("#F6EEDC"), GOLD, 1.0)
        s.text(cx, 142, b, 8.0, "Sans-Md", fill=INK2); s.text(cx, 155, c, 8.4, "Sans-Sb", fill=ACC if i in (1, 2) else TEAL)
    s.line(4, 166, W - 4, 166, RULE, 0.7)
    s.text(W / 2, 180, "İpucu hücresi: yüzeyi bakteriyle kaplandığı için kenarı silik, granüllü görünen epitel hücresi", 8.2, "Sans", fill=INK2)
    return s.done()


@fig
def akinti_algoritma():
    s = Sekil(266)
    s.box(150, 2, 182, 32, "Anormal vajinal akıntı", ("Spekulum: akıntı vajinadan mı, serviksten mi?",), "ink", 9.2, 7.7)
    s.elbow([(150, 18), (70, 18), (70, 54)]); s.elbow([(332, 18), (404, 18), (404, 54)])
    s.text(74, 47, "serviksten", 7.8, "Sans-Md", "start", INK2); s.text(400, 47, "vajinadan", 7.8, "Sans-Md", "end", INK2)
    s.box(4, 54, 134, 54, "Servisit", ("Gonokok ve klamidya için NAAT; kanama varsa serviks kanseri dışlanır (3.1)",), "acc", 9, 7.7)
    s.box(330, 54, 148, 30, "pH kâğıdı", ("Vajinanın yan duvarından örnek",), "teal", 9, 7.7)
    s.elbow([(330, 69), (230, 69), (230, 118)]); s.arrow(404, 84, 404, 118)
    s.text(300, 64, "4,5 ya da altı", 8.0, "Sans-Sb", "middle", TEAL); s.text(410, 104, "4,5'in üstünde", 8.0, "Sans-Sb", "start", ACC)
    s.box(158, 118, 144, 46, "KOH yayması", ("Kaşıntı, süt kesiği akıntı; maya ve yalancı hif",), "gold", 9, 7.7)
    s.box(330, 118, 148, 46, "Koku testi + taze yayma", ("%10 KOH damlatılır, serum fizyolojikle mikroskoba bakılır",), "teal", 9, 7.7)
    s.arrow(230, 164, 230, 196); s.elbow([(366, 164), (366, 180), (354, 180), (354, 196)]); s.elbow([(442, 164), (442, 180), (440, 180), (440, 196)])
    s.box(158, 196, 120, 66, "Kandida vajiniti", ("Topikal azol ya da flukonazol 150 mg; eş yalnız belirtisi varsa tedavi edilir",), "gold", 9, 7.6)
    s.box(286, 196, 96, 66, "Bakteriyel vajinoz", ("İpucu hücresi, PNL yok. Metronidazol; eş rutin tedavi edilmez",), "plum", 8.6, 7.4)
    s.box(390, 196, 90, 66, "Trikomoniyaz", ("Hareketli parazit, bol PNL. Metronidazol; eş de tedavi edilir",), "teal", 8.6, 7.4)
    s.box(4, 196, 134, 66, "Hiçbiri değilse", ("Fizyolojik akıntı, atrofik vajinit, yabancı cisim, alerji",), "sand", 9, 7.6)
    s.line(158, 141, 71, 141, GREY, 0.9, dash=(3, 2)); s.arrow(71, 141, 71, 196, GREY, 0.9, 4)
    return s.done()
