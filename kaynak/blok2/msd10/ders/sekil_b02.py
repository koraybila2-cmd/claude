# -*- coding: utf-8 -*-
# Bolum 2 sekilleri: sendrom agaci, kulucka sureleri, tedavisiz kalmanin sonuclari
from sekil import *
from reportlab.pdfbase import pdfmetrics


@fig
def sendrom_agaci():
    """Yakinmadan sendroma, sendromdan etkene"""
    s = Sekil(244)
    s.box(W / 2 - 120, 2, 240, 26, "Hasta hangi yakınmayla geldi?", tone="ink")
    KOL = [("Akıntı", "teal", ["Erkekte üretrit", "Kadında servisit", "(gonore, klamidya)", "Bölüm 3", "", "Vajinit: vajinoz,", "trikomonas, kandida", "Bölüm 4"]),
           ("Alt karın ağrısı", "acc", ["Kadında pelvik", "inflamatuvar", "hastalık (3.9)", "", "Erkekte testis ağrısı:", "epididimit (3.3)"]),
           ("Ülser", "gold", ["Herpes 5.2", "Şankroid 5.3", "LGV 5.4", "Donovanoz 5.5", "Sifiliz şankrı 6.3", "", "Ağrılı mı, kaç tane,", "lenf düğümü var mı?"]),
           ("Papül, siğil", "plum", ["HPV siğili 5.6", "Molluskum 5.7", "Kondiloma lata", "(sifiliz) 6.4"]),
           ("Yakınma yok ya da sistemik", "green", ["HIV: Bölüm 10-11", "Sifiliz serolojisi:", "Bölüm 7", "Hepatit B ve C", "", "Yalnız testle", "bulunur"])]
    bw = (W - 8 - 4 * 7) / 5
    for i, (ad, ton, sat) in enumerate(KOL):
        x = 4 + i * (bw + 7); xc = x + bw / 2
        s.line(xc, 44, xc, 50, INK2, 1.1)
        s.arrow(xc, 44, xc, 60)
        s.box(x, 62, bw, 36, ad, tone=ton, tsize=8.6)
        s.rect(x, 102, bw, 138, colors.HexColor("#FDFCFA"), RULE, 0.7, 4)
        y = 117
        for l in sat:
            if l: s.text(xc, y, l, 7.9, "Sans-Md" if l.startswith("Bölüm") else "Sans", fill=TEAL if l.startswith("Bölüm") else INK2)
            y += 15
    x1 = 4 + bw / 2; x2 = 4 + 4 * (bw + 7) + bw / 2
    s.line(W / 2, 28, W / 2, 44, INK2, 1.1); s.line(x1, 44, x2, 44, INK2, 1.1)
    return s.done()


@fig
def kulucka_sureleri():
    """Temas ile belirti arasindaki sure (gun)"""
    V = [("Gonore (erkek)", 2, 7, "2-7 gün"), ("Şankroid", 3, 10, "3-10 gün"), ("Gonore (kadın)", 9, 11, "yaklaşık 10 gün"), ("Genital herpes", 2, 20, "2-20 gün"),
         ("Klamidya", 7, 21, "1-3 hafta"), ("Trikomoniyaz", 5, 28, "5-28 gün"), ("Akut HIV sendromu", 14, 28, "2-4 hafta"), ("LGV", 3, 30, "3-30 gün"),
         ("Donovanoz", 8, 80, "8-80 gün"), ("Sifiliz (şankr)", 10, 90, "10-90 gün, çoğu 3 hafta")]
    sat = 15.5; x0, x1 = 118, W - 104; ust = 20
    s = Sekil(ust + sat * len(V) + 8)
    px = lambda g: x0 + (x1 - x0) * g / 90
    for g in (0, 7, 14, 21, 30, 60, 90):
        s.line(px(g), ust - 4, px(g), ust + sat * len(V), RULE, 0.6)
        s.text(px(g), ust - 8, str(g), 7.2, "Sans", fill=GREY)
    s.text(x0 - 8, ust - 8, "gün", 7.2, "Sans", "end", GREY)
    for i, (ad, a, b, e) in enumerate(V):
        y = ust + i * sat
        s.text(x0 - 8, y + 10.5, ad, 8.3, "Sans-Md", "end", INK)
        s.rect(px(a), y + 3.5, px(b) - px(a), 8.5, TEAL, None, r=3)
        s.rect(px(b) + 3, y + 2.5, pdfmetrics.stringWidth(e, "Sans", 7.8) + 4, 10.5, colors.white, None, r=0)   # izgara cizgisi yaziyi kesmesin
        s.text(px(b) + 5, y + 10.5, e, 7.8, "Sans", "start", INK2)
    return s.done()


@fig
def cybe_sonuclari():
    """Tedavi edilmeyen enfeksiyonun bes yolu"""
    SAT = [("Etken yukarı tırmanır", "Serviksten uterusa ve tubalara, erkekte epididime", "İnfertilite, ektopik gebelik, kronik pelvik ağrı", "acc"),
           ("Bebeğe geçer", "Plasentadan, doğum kanalından ya da sütle", "Ölü doğum, yenidoğan göz ve akciğer enfeksiyonu, konjenital sifiliz", "gold"),
           ("Hücreyi değiştirir", "Virüs yıllarca hücrede kalır", "Serviks, anüs ve karaciğer kanseri", "plum"),
           ("Vücuda yayılır, kronikleşir", "Kanla bütün organlara", "AIDS, siroz, nörosifiliz, kardiyovasküler sifiliz", "teal"),
           ("HIV'e kapı açar", "Ülser ve iltihap mukoza engelini bozar", "HIV'i hem almak hem bulaştırmak kolaylaşır", "green")]
    h = 40; s = Sekil(len(SAT) * (h + 6) + 2)
    H = len(SAT) * (h + 6) - 6
    s.box(2, 2 + H / 2 - 44, 92, 88, "Tedavi edilmeyen", ("ya da fark", "edilmeyen", "enfeksiyon"), "ink", tsize=9, bsize=8.6)
    s.line(94, 2 + H / 2, 106, 2 + H / 2, INK2, 1.1)
    s.line(106, 2 + h / 2, 106, 2 + (len(SAT) - 1) * (h + 6) + h / 2, INK2, 1.1)
    for i, (a, b, c, t) in enumerate(SAT):
        y = 2 + i * (h + 6)
        s.arrow(106, y + h / 2, 117, y + h / 2)
        s.rect(119, y, 172, h, SOFT[t], STRONG[t], 1.0, 4)
        s.text(127, y + 14, a, 8.8, "Sans-Sb", "start", INK)
        s.para(127, y + 26, b, 158, 7.8, fill=INK2, lead=9.4)
        s.arrow(291, y + h / 2, 303, y + h / 2)
        s.rect(305, y, W - 307, h, colors.HexColor("#FDFCFA"), RULE, 0.8, 4)
        s.para(313, y + (17 if len(c) < 44 else 14 if len(c) < 68 else 14), c, W - 325, 8.3, "Sans-Md", fill=INK, lead=10.6)
    return s.done()
