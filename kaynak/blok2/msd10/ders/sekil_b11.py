# -*- coding: utf-8 -*-
# Bolum 11 sekilleri: belirteclerin sirasi, tarama-dogrulama algoritmasi, bebek izlemi
from sekil import *


@fig
def belirtec_sirasi():
    s = Sekil(214)
    s.text(W / 2, 13, "Belirteçler hangi sırayla saptanabilir duruma gelir?", 9.4, "Sans-Sb")
    X0, X1, Y = 28, 454, 150
    s.line(X0, Y, X1, Y, C_INK, 1.2)
    s.arrow(X1 - 6, Y, X1 + 6, Y, C_INK, 1.2, 5)
    s.text(X1 + 10, Y - 7, "gün", 7.0, "Sans", anchor="end", fill=INK2)
    # gun olcegi (0-60)
    for g in (0, 10, 20, 30, 45, 60):
        x = X0 + (X1 - X0 - 14) * g / 60.0
        s.line(x, Y - 4, x, Y + 4, C_INK, 0.9)
        s.text(x, Y + 15, str(g), 7.0, "Sans-Md", fill=INK2)
    # eklips donemi
    xe = X0 + (X1 - X0 - 14) * 10 / 60.0
    s.rect(X0, Y - 92, xe - X0, 92, colors.HexColor("#F2EFE9"), None, r=0)
    s.text((X0 + xe) / 2, Y - 80, "eklips dönemi", 7.4, "Sans-Md", fill=INK2)
    s.text((X0 + xe) / 2, Y - 70, "hiçbir test pozitif değil", 6.8, "Sans-It", fill=INK2)
    ad = [(10, "HIV-1 RNA (NAAT)", "teal", 14),
          (17, "p24 antijeni", "acc", 34),
          (20, "4. kuşak ELISA (Ag/Ab)", "gold", 54),
          (25, "3. kuşak ELISA (IgM+IgG)", "plum", 74),
          (30, "hızlı antikor testleri", "green", 94),
          (55, "Western blot", "ink", 114)]
    for g, ad_, ton, dy in ad:
        x = X0 + (X1 - X0 - 14) * g / 60.0
        y = Y - 140 + dy
        s.circle(x, Y, 3.4, STRONG[ton], None)
        s.line(x, y + 5, x, Y - 3, STRONG[ton], 0.8, dash=(2, 2))
        s.rect(x - 2, y - 7, 9 + 5.4 * len(ad_), 13, SOFT[ton], STRONG[ton], 0.7, 3)
        s.text(x + 3, y + 2, ad_, 7.2, "Sans-Md", anchor="start", fill=STRONG[ton])
    s.rect(0, 176, W, 34, SOFT["acc"], C_ACC, 0.8, 3)
    s.text(8, 188, "Pencere dönemi: virüs bulaşmıştır, ama kullanılan test henüz pozitif değildir.",
           7.4, "Sans-Md", anchor="start", fill=C_ACC)
    s.text(8, 200, "Soru hep aynıdır: en erken pozitifleşen HIV RNA, en geç pozitifleşen Western blot'tur.",
           7.4, "Sans", anchor="start", fill=INK)
    return s.done()


@fig
def hiv_algoritma():
    s = Sekil(330)
    s.text(W / 2, 13, "Tarama ve doğrulama algoritması (Ulusal rehber)", 9.4, "Sans-Sb")

    def kut(x, y, w, h, b, g, ton, bs=7.8, gs=6.9):
        s.rect(x, y, w, h, SOFT[ton], STRONG[ton], 1.0, 3)
        s.text(x + w / 2, y + 12, b, bs, "Sans-Sb", fill=STRONG[ton])
        yy = y + 22
        for sat in g:
            s.text(x + w / 2, yy, sat, gs, "Sans", fill=INK); yy += 9

    kut(131, 22, 220, 34, "Kan örneği: 4. kuşak ELISA", ("HIV-1/2 antikorları + p24 antijeni",), "teal")
    s.arrow(241, 56, 241, 66, C_INK, 1.0, 5)
    # iki kol
    kut(0, 68, 222, 62, "Nonreaktif", ("Akut bulgu ya da riskli temas YOKSA: negatif.",
                                       "VARSA: HIV-1 RNA iste ya da temasın",
                                       "30. ve 45. gününde testi yinele."), "green")
    kut(260, 68, 222, 62, "Reaktif", ("Aynı ya da farklı günde iki kez yinele.",
                                      "İkisi de nonreaktif → negatif.",
                                      "En az biri reaktif → doğrulama merkezi."), "acc")
    s.arrow(371, 130, 371, 142, C_INK, 1.0, 5)
    kut(131, 144, 220, 34, "HIV-1/2 antikor ayırt edici hızlı doğrulama testi", ("Western blot ve LIA'nın yerini almıştır.",), "gold", 7.4)
    s.line(241, 178, 241, 188, C_INK, 1.0)
    s.line(74, 188, 408, 188, C_INK, 1.0)
    for x in (74, 241, 408):
        s.arrow(x, 188, x, 198, C_INK, 1.0, 5)
    kut(0, 200, 148, 46, "HIV-1 (+)", ("HIV-1 enfeksiyonu",), "plum")
    kut(167, 200, 148, 46, "HIV-2 (+)", ("HIV-2 enfeksiyonu", "(ikisi de pozitifse RNA ile ayır)"), "plum")
    kut(334, 200, 148, 46, "Negatif ya da belirsiz", ("HIV-1 RNA (NAAT) iste",), "acc")
    s.arrow(408, 246, 408, 256, C_INK, 1.0, 5)
    kut(260, 258, 222, 44, "RNA pozitif → akut HIV-1 enfeksiyonu",
        ("RNA negatif → HIV-1 kanıtı yok;", "kuşku sürerse HIV-2 RNA araştırılır."), "teal", 7.4)
    s.text(0, 318, "Tarama testi tek başına tanı koydurmaz; doğrulama testi tek başına akut enfeksiyonu dışlamaz.",
           7.2, "Sans-It", anchor="start", fill=INK2)
    return s.done()


@fig
def bebek_algoritma():
    s = Sekil(168)
    s.text(W / 2, 13, "Annesi HIV pozitif olan 18 aydan küçük bebekte test", 9.4, "Sans-Sb")
    s.box(0, 22, 482, 40, "Neden antikor testi kullanılmaz?",
          ("Annenin IgG'si plasentadan geçer ve bebekte 18 aya kadar kalabilir.",
           "Bu yüzden antikor testi bebeğin değil, annenin durumunu gösterir. Virüsün kendisi aranır:",
           "HIV-1 DNA ya da RNA (nükleik asit testi, NAAT)."), "acc")
    s.text(0, 76, "Örnek alma zamanları", 8.4, "Sans-Sb", anchor="start", fill=C_TEAL)
    sat = [("Düşük riskli bebek", "(anne tedavili, viral yük baskılı)", ["14-21. gün", "1-2. ay", "4-6. ay"], "teal"),
           ("Yüksek riskli bebek", "(anne tedavisiz ya da viral yükü yüksek)", ["doğumda (hemen)", "14-21. gün", "1-2. ay", "4-6. ay"], "acc")]
    for i, (b, alt, zm, ton) in enumerate(sat):
        y = 86 + i * 34
        s.rect(0, y, 482, 30, SOFT[ton], STRONG[ton], 0.8, 3)
        s.text(8, y + 12, b, 7.6, "Sans-Sb", anchor="start", fill=STRONG[ton])
        s.text(8, y + 22, alt, 6.8, "Sans", anchor="start", fill=INK2)
        x = 176
        for z in zm:
            w = 12 + 4.6 * len(z)
            s.rect(x, y + 8, w, 15, colors.white, STRONG[ton], 0.8, 3)
            s.text(x + w / 2, y + 18, z, 7.0, "Sans-Md", fill=INK)
            x += w + 8
    s.text(0, 160, "Kordon kanı tercih edilmez (anne kanıyla kirlenebilir). Pozitif sonuç en kısa sürede yinelenir. "
                   "Anne sütü verilmez.", 7.2, "Sans-It", anchor="start", fill=INK2)
    return s.done()
