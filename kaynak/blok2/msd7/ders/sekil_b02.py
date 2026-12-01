# -*- coding: utf-8 -*-
# Bolum 2 sekilleri
import math
from sekil import *

@fig
def sivi_odalari():
    s = Sekil(212)
    s.title("Vücut ağırlığının yüzdesi olarak su (yaklaşık değerler)")
    X0, K = 118, 3.4   # 100% = 340 pt
    satirlar = [("Yenidoğan", 40, 35, 25, "toplam su ≈ %75"), ("1 yaş", 25, 40, 35, "toplam su ≈ %65"), ("Erişkin", 20, 40, 40, "toplam su ≈ %60")]
    for i, (ad, ecf, icf, kati, tot) in enumerate(satirlar):
        y = 42 + i * 48
        s.text(X0 - 10, y + 19, ad, 9, "Sans-Sb", "end", INK)
        x = X0
        for v, tn, lab in [(ecf, "acc", "hücre dışı"), (icf, "teal", "hücre içi"), (kati, "sand", "su olmayan doku")]:
            s.rect(x, y, v * K - 1.5, 28, SOFT[tn], STRONG[tn], 1.0, r=3)
            s.text(x + v * K / 2, y + 17.5, f"%{v}", 9, "Sans-Sb", "middle", STRONG[tn])
            x += v * K
        s.text(X0 + (ecf + icf) * K, y - 4, tot, 7.2, "Sans-It", "end", GREY)
    ly = 192
    for lx, tn, lab in [(X0, "acc", "hücre dışı sıvı (damar içi + hücreler arası)"), (X0 + 190, "teal", "hücre içi sıvı"), (X0 + 280, "sand", "su olmayan doku")]:
        s.rect(lx, ly - 7, 8, 8, SOFT[tn], STRONG[tn], 0.8, r=2); s.text(lx + 12, ly, lab, 7.2, "Sans", "start", INK2)
    return s.done()

@fig
def dehidratasyon_tip():
    s = Sekil(268)
    s.title("Sodyuma göre dehidratasyon tipleri: su nereye gider?")
    cols = [("İZONATREMİK", "Na⁺ 130-150", "teal", 38, 60, None), ("HİPONATREMİK", "Na⁺ < 130", "plum", 24, 74, "icerge"), ("HİPERNATREMİK", "Na⁺ > 150", "acc", 42, 44, "disarga")]
    for i, (ad, na, tn, ecf_h, icf_h, yon) in enumerate(cols):
        x = 12 + i * 160
        s.text(x + 73, 34, ad, 9, "Sans-Sb", "middle", STRONG[tn]); s.text(x + 73, 46, na, 7.8, "Sans", "middle", GREY)
        # hucre disi
        s.rect(x + 18, 58, 110, 50, None, GREY, 0.7, r=4, dash=(2, 2))
        s.rect(x + 18, 58 + 50 - ecf_h, 110, ecf_h, SOFT["acc"], C_ACC, 1.1, r=4)
        s.text(x + 73, 58 + 50 - ecf_h / 2 + 3, "hücre dışı (ECF)", 7.8, "Sans-Sb", "middle", C_ACC)
        # hucre ici
        s.rect(x + 18, 128, 110, 62, None, GREY, 0.7, r=4, dash=(2, 2))
        s.rect(x + 18, 128, 110, icf_h, SOFT["teal"], C_TEAL, 1.1, r=4)
        s.text(x + 73, 128 + icf_h / 2 + 3, "hücre içi (ICF)", 7.8, "Sans-Sb", "middle", C_TEAL)
        if yon == "icerge":
            s.arrow(x + 73, 112, x + 73, 126, C_PLUM, 1.6, 6); s.text(x + 82, 122, "su içeri", 7, "Sans-It", "start", C_PLUM)
        elif yon == "disarga":
            s.arrow(x + 73, 126, x + 73, 112, C_ACC, 1.6, 6); s.text(x + 82, 122, "su dışarı", 7, "Sans-It", "start", C_ACC)
        else:
            s.text(x + 73, 122, "su hareketi yok", 7, "Sans-It", "middle", GREY)
    notlar = [("Su ve tuz birlikte kayboldu", "Kayıp yalnız hücre dışından. En sık tip."),
              ("Tuz, sudan daha çok kayboldu", "ECF en çok küçülür: şok ERKEN. Beyin hücresi şişer."),
              ("Su, tuzdan daha çok kayboldu", "ECF korunur: bulgular GEÇ, aldatıcı. Beyin büzülür.")]
    for i, (a, b) in enumerate(notlar):
        x = 12 + i * 160
        s.rect(x + 2, 200, 142, 52, SOFT["sand"], None, r=4)
        s.text(x + 73, 214, a, 7.6, "Sans-Sb", "middle", INK)
        s.para(x + 8, 225, b, 130, 7, "Sans", "start", INK2, 8.8)
    s.text(241, 264, "Kesik çizgi = normal boyut. Dolu şekil = dehidratasyondaki hâl.", 6.8, "Sans-It", "middle", GREY)
    return s.done()

@fig
def ors_hazirlama():
    s = Sekil(136)
    s.title("ORS hazırlama: dört adım")
    adimlar = [("1", "Elleri yıka", "sabun ve suyla iyice"), ("2", "1 litre su", "ÖNCE kaynat, soğut (≈ 5 su bardağı)"),
               ("3", "Paketi ekle", "tamamen erisin; temiz kaşıkla karıştır"), ("4", "Kapat, sakla", "serin yerde; 24 saat sonra artanı DÖK")]
    for i, (n, a, b) in enumerate(adimlar):
        x = 8 + i * 118
        s.rect(x, 28, 108, 62, SOFT["teal"] if i != 2 else SOFT["gold"], C_TEAL if i != 2 else C_GOLD, 1.1, r=6)
        s.circle(x + 15, 42, 8, C_TEAL if i != 2 else C_GOLD, None); s.text(x + 15, 45.5, n, 9, "Sans-Sb", "middle", colors.white)
        s.text(x + 60, 45, a, 8.6, "Sans-Sb", "middle", INK)
        s.para(x + 8, 62, b, 94, 7.4, "Sans", "start", INK2, 9)
        if i < 3: s.arrow(x + 109, 59, x + 117, 59, INK2, 1, 4)
    s.rect(126, 100, 232, 28, SOFT["acc"], C_ACC, 1.1, r=5)
    s.text(242, 112.5, "YANLIŞ: paketi ekledikten sonra kaynatmak", 8, "Sans-Sb", "middle", C_ACC)
    s.text(242, 122, "su buharlaşır, karışım yoğunlaşır → hipernatremi riski", 7, "Sans", "middle", INK2)
    return s.done()

@fig
def dehidratasyon_plan():
    s = Sekil(206)
    s.title("Dehidratasyon derecesine göre ilk adım")
    s.box(171, 22, 140, 24, "Dehidratasyon derecesi?", [], "sand", 8.8)
    for x, tn, ad, kaynak in [(20, "teal", "HAFİF (%3-5)", "ORS 50 ml/kg"), (178, "gold", "ORTA (%6-9)", "ORS 100 ml/kg"), (336, "acc", "AĞIR (≥ %10)", "DAMAR YOLU")]:
        s.elbow([(241, 46), (241, 58), (x + 63, 58), (x + 63, 70)], STRONG[tn], 1.1, 5)
        s.box(x, 70, 126, 62, ad, [kaynak, "4-6 saatte içirilir" if tn != "acc" else "önce 20 ml/kg izotonik bolus"], tn, 8.8, 7.8)
    s.rect(20, 148, 442, 52, SOFT["ink"], C_INK, 0.9, r=5)
    s.text(32, 163, "Hepsinde ortak", 8.2, "Sans-Sb", "start", INK)
    s.para(32, 175, "Her sulu dışkıdan sonra kayıp kadar ORS eklenir (2 yaş altı 50-100 ml, 2-10 yaş 100-200 ml). Beslenme ve emzirme kesilmez. Ağır olguda hasta içebilir hâle gelince damar yolundan ORS'ye geçilir.", 420, 7.6, "Sans", "start", INK2, 9.4)
    return s.done()
