# -*- coding: utf-8 -*-
# Bolum 6 sekilleri: T. pallidum yapisi, sifilizin zaman cizelgesi, konjenital sifiliz
import math
from sekil import *

SPIR = colors.HexColor("#8A5C86")
DIS = colors.HexColor("#CFE3E6")
PEP = colors.HexColor("#E4D58A")
SIT = colors.HexColor("#F3E3E8")


@fig
def treponema_yapisi():
    s = Sekil(196)
    s.text(W / 2, 14, "Treponema pallidum: ince sarmal ve kesiti", 9.4, "Sans-Sb")

    # --- sol: sarmal govde
    x0, x1, ym = 14, 268, 58
    pts = [("M", x0, ym)]
    n = 240
    for i in range(1, n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append(("L", x, ym + 15 * math.sin(i / n * 7.4 * 2 * math.pi)))
    s.path(pts, None, SPIR, 1.6)
    # uclardaki endoflagellum
    s.path([("M", x0, ym), ("Q", x0 - 8, ym + 9, x0 - 2, ym + 18)], None, C_TEAL, 1.0, dash=(1.6, 1.6))
    s.path([("M", x1, ym), ("Q", x1 + 8, ym - 9, x1 + 2, ym - 18)], None, C_TEAL, 1.0, dash=(1.6, 1.6))
    s.line(x0, ym + 30, x1, ym + 30, GREY, 0.6)
    s.line(x0, ym + 27, x0, ym + 33, GREY, 0.6); s.line(x1, ym + 27, x1, ym + 33, GREY, 0.6)
    s.text((x0 + x1) / 2, ym + 41, "uzunluk 6-20 µm · kalınlık 0,1-0,2 µm · 6-14 kıvrım", 7.4, "Sans", fill=INK2)
    s.text((x0 + x1) / 2, ym - 30, "Kıvrımların sayısı ve aralığı hareket sırasında değişmez", 7.6, "Sans-It", fill=INK2)

    # --- sag: enine kesit
    cx, cy = 378, 62
    s.circle(cx, cy, 40, DIS, C_TEAL, 1.2)
    s.circle(cx, cy, 31, PEP, colors.HexColor("#B7862B"), 1.0)
    s.circle(cx, cy, 25, SIT, None)
    for a in (40, 100, 160, 220, 280, 340):
        r = math.radians(a)
        s.circle(cx + 35.5 * math.cos(r), cy + 35.5 * math.sin(r), 3.2, C_TEAL, None)
    s.text(cx, cy + 2, "sitoplazma", 7.0, "Sans", fill=INK2)
    s.text(cx, cy - 52, "Enine kesit", 8.2, "Sans-Md")

    et = [(cx - 40, cy - 28, "dış membran", "start"), (cx + 42, cy - 10, "peptidoglikan duvar", "start"),
          (cx + 42, cy + 24, "endoflagellum", "start")]
    s.line(cx - 28, cy - 28, cx - 48, cy - 34, GREY, 0.6); s.text(cx - 50, cy - 32, "dış membran", 7.0, "Sans", anchor="end", fill=C_TEAL)
    s.line(cx + 22, cy - 22, cx + 44, cy - 30, GREY, 0.6); s.text(cx + 46, cy - 28, "hücre duvarı", 7.0, "Sans", anchor="start", fill=colors.HexColor("#8A6518"))
    s.line(cx + 26, cy + 24, cx + 44, cy + 32, GREY, 0.6); s.text(cx + 46, cy + 34, "endoflagellum", 7.0, "Sans", anchor="start", fill=C_TEAL)

    s.box(14, 116, 224, 66, "Boyanmaz, üretilemez",
          ("Gram ve Giemsa ile boyanmaz: çok incedir, ışık mikroskobunda görülmez.",
           "Cansız besiyerinde ve hücre kültüründe üretilemez.",
           "Canlı hâlde karanlık alan mikroskobunda izlenir."), "teal")
    s.box(246, 116, 222, 66, "Dış yüzü neden ele geçmez?",
          ("Dış membranda LPS ve çok az protein vardır: antikorun tutunacağı hedef azdır.",
           "Yüzey konağın fibronektini ile kaplanır.",
           "Sialik asit kompleman etkinleşmesini durdurur."), "plum")
    return s.done()


@fig
def sifiliz_zaman():
    s = Sekil(214)
    s.text(W / 2, 13, "Tedavi edilmeyen sifilizin seyri", 9.4, "Sans-Sb")
    y = 34
    ad = [("Bulaş", "", "sand"), ("Primer\n10-90 gün", "Şankr: tek, ağrısız,\nsert tabanlı ülser;\n4-6 haftada iyileşir", "acc"),
          ("Sekonder\n4-12 hafta", "Döküntü, kondiloma\nlata, yaygın LAP;\nkendiliğinden geçer", "gold"),
          ("Latent\nerken / geç", "Belirti yok, test\npozitif. Sınır: 1 yıl\n(CDC) ya da 2 yıl", "teal"),
          ("Geç (tersiyer)\nyıllar sonra", "Gom, kardiyovasküler\nsifiliz, nörosifiliz\n(hastaların 1/3'ü)", "plum")]
    xw = (W - 4 * 9) / 5
    for i, (b, g, t) in enumerate(ad):
        x = i * (xw + 9)
        s.rect(x, y, xw, 62, SOFT[t], STRONG[t], 1.0, 4)
        for j, sat in enumerate(b.split("\n")):
            s.text(x + xw / 2, y + 14 + j * 10, sat, 8.4 if j == 0 else 7.4, "Sans-Sb" if j == 0 else "Sans", fill=STRONG[t])
        for j, sat in enumerate(g.split("\n")):
            if sat: s.text(x + xw / 2, y + 36 + j * 8.4, sat, 6.9, "Sans", fill=INK2)
        if i < 4: s.arrow(x + xw + 1, y + 31, x + xw + 8, y + 31, INK2, 1.0, 5)

    # bulasicilik seridi
    yb = 112
    s.text(0, yb - 6, "Bulaştırıcılık", 7.8, "Sans-Md", anchor="start", fill=INK)
    seg = [(0, 1, "yok", "#E8E6E0"), (1, 3, "yüksek", "#D98C7A"), (3, 4, "erken latentte sürer", "#E8C08A"), (4, 5, "çok seyrek", "#E8E6E0")]
    for a, b, lab, c in seg:
        xa = a * (xw + 9); xb = b * (xw + 9) - 9
        s.rect(xa, yb, xb - xa, 15, colors.HexColor(c), None, r=2)
        s.text((xa + xb) / 2, yb + 10.5, lab, 7.0, "Sans-Md", fill=INK)
    s.text(W, yb + 27, "Gebeden bebeğe geçiş erken dönemde en yüksektir, geç latentte de sürer.", 7.2, "Sans-It", anchor="end", fill=INK2)

    s.box(0, 150, 234, 58, "Ülser neden kendiliğinden kapanır?",
          ("Bakteri bölgesel bağışıklıkla azalır, ama kan yoluyla yayılmış olanlar kalır.",
           "Yara iyileşmesi hastalığın bittiği anlamına gelmez; tedavi edilmezse sonraki evre gelir."), "acc")
    s.box(248, 150, 234, 58, "Evreler neden üst üste binebilir?",
          ("HIV ile yaşayanlarda şankr ile sekonder döküntü birlikte görülebilir.",
           "Latent dönemdeki hastaların dörtte birinde sekonder belirtiler yeniden çıkar."), "teal")
    return s.done()


@fig
def konjenital_sifiliz():
    s = Sekil(244)
    s.text(W / 2, 13, "Konjenital sifiliz: zaman ve bulgular", 9.4, "Sans-Sb")

    s.box(0, 24, 150, 104, "Gebelikte geçiş",
          ("Plasentadan geçiş her dönemde olabilir, bulgular çoğunlukla 5-6. aydan sonra başlar.",
           "Önce fetüsün iltihap yanıtı zayıftır; iltihap plasentada kalır: kalın, sert, soluk plasenta.",
           "Annenin hastalığı ne kadar yeniyse risk o kadar yüksektir."), "plum", bsize=7.2)

    s.box(166, 24, 150, 104, "Erken (ilk 2 yıl)",
          ("Rinit: en erken bulgu, 2-3. hafta",
           "Avuç içi ve tabanda bül (pemfigus sifilitikus), bakır kırmızısı döküntü, ağız çevresinde ragat",
           "Buruşuk deri, düşük doğum ağırlığı, anemi, hepatosplenomegali",
           "Parrot psödoparalizisi: kemik ağrısından hareketsizlik"), "acc", bsize=7.2)

    s.box(332, 24, 150, 104, "Geç (2 yıldan sonra)",
          ("Hutchinson üçlüsü: kesici dişler, interstisyel keratit, 8. sinir sağırlığı",
           "Semer burun, kılıç kını tibia, Higoumenakis belirtisi, buldog çenesi",
           "Clutton eklemi: ağrısız diz şişliği",
           "Deri bulguları erişkin geç sifilize benzer (gom)"), "teal", bsize=7.2)

    s.arrow(152, 76, 164, 76, INK2, 1.1, 5)
    s.arrow(318, 76, 330, 76, INK2, 1.1, 5)

    # annenin donemi - risk
    y = 146
    s.text(0, y - 2, "Annenin dönemi bebeğe geçiş riskini belirler", 8.4, "Sans-Sb", anchor="start")
    bar = [("Primer / sekonder", 85, "#C9493B"), ("Erken latent", 40, "#D99A3C"), ("Geç latent", 10, "#6E9C8C")]
    for i, (ad, v, c) in enumerate(bar):
        yy = y + 12 + i * 22
        s.text(0, yy + 11, ad, 7.6, "Sans-Md", anchor="start", fill=INK)
        s.rect(110, yy, 300, 15, colors.HexColor("#F0EDE6"), None, r=2)
        s.rect(110, yy, 300 * v / 100, 15, colors.HexColor(c), None, r=2)
        s.text(418, yy + 11, "%%%d" % v if v != 85 else "%70-100", 7.6, "Sans-Sb", anchor="start", fill=INK)
    s.text(0, y + 84, "Şankr yalnız cinsel bulaşta görülür: konjenital sifilizde ve kan yoluyla bulaşta giriş kapısı olmadığı için şankr oluşmaz.", 7.4, "Sans-It", anchor="start", fill=INK2)
    return s.done()
