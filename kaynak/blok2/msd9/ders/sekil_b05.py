# -*- coding: utf-8 -*-
"""5. bölüm şekilleri: molde döllenme."""
from sekil import *


def _yumurta(s, x, y, r, icerik=None, bos=False):
    s.circle(x, y, r, colors.HexColor("#F3D9D3"), ACC, 1.0)
    s.circle(x, y, r * 0.62, colors.white if bos else LAV, INK2, 0.8)
    if icerik: s.text(x, y + 3, icerik, 7.8, "Sans-Sb")


def _sperm(s, x, y, ad):
    s.ellipse(x, y, 8.5, 5, C_TEAL, C_TEAL, 0.5)
    s.path([("M", x - 8, y), ("Q", x - 17, y - 7, x - 24, y), ("Q", x - 31, y + 7, x - 38, y)], None, C_TEAL, 1.1)
    s.text(x - 16, y - 9, ad, 7.6, "Sans-Sb", "middle", C_TEAL)


def _embriyo(s, x, y, ad, tone="acc"):
    s.circle(x, y, 17, SOFT[tone], STRONG[tone], 1.1)
    s.text(x, y + 3, ad, 7.4, "Sans-Sb")


@fig
def mol_dollenme():
    s = Sekil(262)
    s.title("Molde döllenme: kromozomlar kimden gelir?")
    x_sp, x_y, x_e, x_m = 62, 152, 252, 282
    # 1) komplet, tek sperm
    y = 52
    _sperm(s, x_sp, y, "23,X")
    s.arrow(x_sp + 14, y, x_y - 26, y, C_INK, 1.1, 5)
    _yumurta(s, x_y, y, 22, bos=True); s.text(x_y, y + 3, "boş", 7.4, "Sans-It", "middle", GREY)
    s.arrow(x_y + 26, y, x_e - 22, y, C_INK, 1.1, 5); s.text((x_y + x_e) / 2 + 2, y - 6, "ikiye katlanır", 7, "Sans-It", "middle", INK2)
    _embriyo(s, x_e, y, "46,XX")
    s.text(x_m, y - 8, "Komplet mol, yaklaşık %90", 8.8, "Sans-Sb", "start")
    s.para(x_m, y + 4, "Tek sperm kromozomlarını ikiye katlar. 46,YY yaşayamadığı için görülmez.", W - x_m - 4, 7.8, fill=INK2)
    s.line(0, 88, W, 88, RULE, 0.7)
    # 2) komplet, iki sperm
    y = 130
    _sperm(s, x_sp, y - 14, "23,X"); _sperm(s, x_sp, y + 16, "23,Y")
    s.arrow(x_sp + 14, y - 12, x_y - 24, y - 4, C_INK, 1.1, 5); s.arrow(x_sp + 14, y + 14, x_y - 24, y + 6, C_INK, 1.1, 5)
    _yumurta(s, x_y, y, 22, bos=True); s.text(x_y, y + 3, "boş", 7.4, "Sans-It", "middle", GREY)
    s.arrow(x_y + 26, y, x_e - 22, y, C_INK, 1.1, 5)
    _embriyo(s, x_e, y, "46,XY")
    s.text(x_m, y - 8, "Komplet mol, yaklaşık %10", 8.8, "Sans-Sb", "start")
    s.para(x_m, y + 4, "İki sperm boş yumurtayı döller: 46,XY ya da 46,XX. İki yolda da bütün genler babadandır; embriyo oluşmaz.", W - x_m - 4, 7.8, fill=INK2)
    s.line(0, 170, W, 170, RULE, 0.7)
    # 3) parsiyel
    y = 214
    _sperm(s, x_sp, y - 14, "23,X"); _sperm(s, x_sp, y + 16, "23,Y")
    s.arrow(x_sp + 14, y - 12, x_y - 24, y - 4, C_INK, 1.1, 5); s.arrow(x_sp + 14, y + 14, x_y - 24, y + 6, C_INK, 1.1, 5)
    _yumurta(s, x_y, y, 22, "23,X")
    s.arrow(x_y + 26, y, x_e - 22, y, C_INK, 1.1, 5)
    _embriyo(s, x_e, y, "69,XXY", "teal")
    s.text(x_m, y - 8, "Parsiyel mol", 8.8, "Sans-Sb", "start")
    s.para(x_m, y + 4, "İki sperm normal yumurtayı döller: 69,XXY ya da 69,XXX (69,XYY nadir). Anne geni de bulunduğu için embriyo gelişir.", W - x_m - 4, 7.8, fill=INK2)
    s.circle(8, 250, 3.2, colors.white, INK2, 0.8); s.text(15, 253, "çekirdeksiz ya da işlevsiz yumurta", 7.2, "Sans", "start", GREY)
    return s.done()
