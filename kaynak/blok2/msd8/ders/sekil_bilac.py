# -*- coding: utf-8 -*-
# Ilac kitabi sekilleri (uret_ilac.py): sitma ilaclarinin donguye gore hedefi
from sekil import *


@fig
def sitma_ilac_hedef():
    s = Sekil(252)
    s.title("Sıtma parazitinin döngüsü ve her ilacın vurduğu evre")
    cw, gap, x0, y0 = 105, 16.3, 5, 26
    xs = [x0 + i * (cw + gap) for i in range(4)]
    asama = [
        ("SİVRİSİNEK", ["tükürükteki sporozoit", "insana, oradan karaciğere"], "ink"),
        ("KARACİĞER", ["sporozoit → şizont →", "merozoit (doku evresi)"], "gold"),
        ("ERİTROSİT", ["halka → trofozoit → şizont;", "eritrosit patlar: ateş"], "acc"),
        ("GAMETOSİT", ["eşeyli form: hastalık", "yapmaz, sivrisineğe geçer"], "plum"),
    ]
    for x, (t, b, tone) in zip(xs, asama):
        s.box(x, y0, cw, 40, t, b, tone, 8.4, 6.8)
    for i in range(3):
        s.arrow(xs[i] + cw + 1, y0 + 20, xs[i + 1] - 1, y0 + 20, C_INK, 1.3, 5)
    # dongu: gametosit -> sivrisinek (alttan geri ok)
    s.elbow([(xs[3] + cw / 2, y0 + 41), (xs[3] + cw / 2, y0 + 47), (xs[0] + cw / 2, y0 + 47), (xs[0] + cw / 2, y0 + 41)], C_INK, 0.8, 4, (2, 2))
    s.text(xs[1] + cw + gap / 2 + 25, y0 + 56, "sivrisinek kan emerken gametositi alır; sivrisinekte eşeyli çoğalma (sporogoni) olur", 6.4, "Sans-It", "middle", GREY)

    bantlar = [
        ("Sporontosit etkisi", "primetamin, proguanil: sivrisinekte sporogoniyi bozar", "ink"),
        ("Doku şizontosidi", "primakin, proguanil, atovakuon: karaciğerdeki parazit eritrosite geçemeden ölür (profilaksi)", "gold"),
        ("Kan şizontosidi", "klorokin, amodiakin, kinin, meflokin, lumefantrin, artemisininler, antifolatlar, atovakuon, doksisiklin, klindamisin", "acc"),
        ("Gametositosit", "primakin (tüm türlerde güçlü), artemisininler: bulaşı keser", "plum"),
    ]
    by = y0 + 40 + 17
    bh = 68
    for x, (t, b, tone) in zip(xs, bantlar):
        s.rect(x, by, cw, bh, SOFT[tone], STRONG[tone], 0.8, 3)
        s.text(x + 5, by + 10, t, 7.4, "Sans-Sb", "start", STRONG[tone])
        s.para(x + 5, by + 21, b, cw - 10, 6.8, "Sans", "start", INK2, 8.3)

    # alt satir 1: hipnozoit
    r2 = by + bh + 13
    s.arrow(xs[1] + cw / 2, by + bh + 1, xs[1] + cw / 2, r2 - 1, C_INK, 1.0, 4, (2, 2))
    s.box(xs[1], r2, cw, 44, "HİPNOZOİT", ["yalnız vivax ve ovale:", "karaciğerde aylarca uyur,", "nüks yapar"], "gold", 8.4, 6.6, 3, 0.9, (3, 2))
    s.rect(xs[1], r2 + 47, cw, 22, SOFT["gold"], STRONG["gold"], 0.8, 3)
    s.text(xs[1] + cw / 2, r2 + 61, "Primakin, tafenokin", 7.4, "Sans-Sb", "middle", STRONG["gold"])

    # alt satir 2: hemozoin mekanizmasi
    mx, mw = xs[2], 2 * cw + gap
    s.rect(mx, r2, mw, 77, SOFT["acc"], STRONG["acc"], 0.8, 3)
    s.text(mx + mw / 2, r2 + 11, "Eritrositin içinde: hemin (FPIX) zehirsizleştirilmesi", 7.4, "Sans-Sb", "middle", STRONG["acc"])
    bw = 58
    bx = [mx + 6, mx + 6 + bw + 21, mx + 6 + 2 * (bw + 21)]
    for x, (t, tone) in zip(bx, [("Hemoglobin", "white"), ("Hem (FPIX): zehirli", "acc"), ("Hemozoin: zararsız", "green")]):
        s.box(x, r2 + 17, bw, 20, t, [], tone, 6.8, 6.4, 3, 0.9)
    s.arrow(bx[0] + bw + 1, r2 + 27, bx[1] - 1, r2 + 27, C_INK, 1.0, 4)
    s.arrow(bx[1] + bw + 1, r2 + 27, bx[2] - 1, r2 + 27, C_INK, 1.0, 4)
    kx = bx[1] + bw + 10.5
    s.line(kx - 4, r2 + 20, kx + 4, r2 + 34, C_ACC, 1.6)       # kirmizi capraz: polimerizasyon durur
    s.line(kx + 4, r2 + 20, kx - 4, r2 + 34, C_ACC, 1.6)
    s.para(mx + 6, r2 + 47, "Klorokin ailesi, kinin ve meflokin hem polimerizasyonunu durdurur: FPIX birikir, parazit kendi atığında ölür.", mw - 12, 6.8, "Sans", "start", INK2, 8.2)
    s.para(mx + 6, r2 + 63, "Artemisinin: hem/demirle tepkimeye girip serbest radikal (ROS) üretir.", mw - 12, 6.8, "Sans", "start", INK2, 8.2)
    return s.done()
