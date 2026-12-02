# -*- coding: utf-8 -*-
# Ek ders notu (gastroenterit etkenleri ve tedavi) sekilleri. uret_ek.py tarafindan acikca ice aktarilir.
from sekil import *


@fig
def akut_ishal_akis():
    s = Sekil(338)
    s.title("Akut ishalli hastaya yaklaşım: dört soru, dört karar")
    xl, wl = 10, 206          # soru sutunu
    xr, wr = 262, 210         # karar sutunu
    h, adim, y0 = 52, 66, 26
    satirlar = [
        ("1. Dehidratasyon var mı, ne derecede?", ["Genel durum, göz, gözyaşı, ağız, içme isteği, deri turgoru, idrar"],
         "teal", "Sıvı planı", ["Yok: evde ORS, beslenmeye devam (Plan A)", "Hafif-orta: gözlem altında ORS, 4-6 saat (Plan B)", "Ağır ya da şok: damar yolu (Plan C)"]),
        ("2. Sulu mu, inflamatuvar mı?", ["Kan-mukus, ateş, tenezm, dışkıda lökosit"],
         "gold", "Etkeni ara", ["İnflamatuvar, ağır ya da uzayan ishalde dışkı mikroskopisi ve kültürü; basit sulu ishalde çoğu kez gerekmez"]),
        ("3. Kırmızı bayrak ya da risk grubu var mı?", ["Şok, bilinç değişikliği, HÜS bulguları, 3 aydan küçük bebek, ileri yaş, bağışıklığı baskılanmış hasta"],
         "acc", "Yatır, tetkik et, izle", ["Elektrolit, BUN-kreatinin, kan gazı, hemogram; temas önlemleri"]),
        ("4. Antibiyotik gerekli mi?", ["Akut ishalin çoğu kendiliğinden geçer"],
         "plum", "Yalnız seçilmiş hastada", ["Shigella dizanterisi, kolera, ağır turist ishali, risk grubunda Salmonella, C. difficile, amip, Giardia; EHEC'te verilmez"]),
    ]
    for i, (soru, sb, ton, karar, kb) in enumerate(satirlar):
        y = y0 + i * adim
        s.box(xl, y, wl, h, soru, sb, "ink", 8.6, 7.5)
        s.box(xr, y, wr, h, karar, kb, ton, 8.6, 7.5)
        s.arrow(xl + wl + 2, y + h / 2, xr - 2, y + h / 2, STRONG[ton], 1.3, 6)
        if i < len(satirlar) - 1:
            s.arrow(xl + wl / 2, y + h + 1, xl + wl / 2, y + adim - 1, C_INK, 1.1, 5)
    yb = y0 + 3 * adim + h + 14
    s.rect(10, yb, 462, 46, SOFT["sand"], GREY, 0.8, r=5)
    s.text(22, yb + 15, "Her hastada", 8.4, "Sans-Sb", "start", INK)
    s.para(22, yb + 27, "Beslenme ve emzirme kesilmez · çocukta çinko 10-14 gün · çocukta ve kanlı-ateşli ishalde loperamid verilmez · "
           "el hijyeni ve temas önlemleri · bildirimi zorunlu etkende bildirim (Bölüm 2)", 440, 7.6, "Sans", "start", INK2, 9.4)
    return s.done()


@fig
def plan_c():
    s = Sekil(232)
    s.title("DSÖ Plan C: toplam 100 ml/kg Ringer laktat (yoksa serum fizyolojik)")
    x0, x1 = 118, 462            # 0-6 saat
    px = (x1 - x0) / 6.0
    X = lambda saat: x0 + saat * px
    # zaman ekseni
    ya = 136
    s.line(x0, ya, x1, ya, GREY, 0.7)
    for t in range(7):
        s.line(X(t), ya, X(t), ya + 4, GREY, 0.7)
        s.text(X(t), ya + 13, f"{t}" + (" saat" if t == 6 else ""), 7.2, "Sans", "middle", GREY)
    satir = [
        ("12 aydan küçük", 44, 1.0, 6.0, "1 saatte", "70 ml/kg · 5 saatte", "6. saatte yeniden değerlendir"),
        ("12 ay ve üstü", 96, 0.5, 3.0, "30 dakikada", "70 ml/kg · 2,5 saatte", "3. saatte yeniden değerlendir"),
    ]
    bh = 22
    for ad, y, t1, t2, et1, et2, deg in satir:
        s.text(x0 - 10, y + 14.5, ad, 8.4, "Sans-Sb", "end", INK)
        # 1. dilim: 30 ml/kg
        s.rect(X(0), y, X(t1) - X(0), bh, C_ACC, None, 0, r=3)
        s.text(X(0) + 1, y - 5, "30 ml/kg · " + et1, 7.4, "Sans-Sb", "start", C_ACC)
        # 2. dilim: 70 ml/kg
        s.rect(X(t1) + 1.5, y, X(t2) - X(t1) - 1.5, bh, C_TEAL, None, 0, r=3)
        s.text((X(t1) + X(t2)) / 2, y + 14.5, et2, 7.8, "Sans-Sb", "middle", colors.white)
        # yeniden degerlendirme isareti
        xm = X(t2)
        s.poly([(xm, y - 3), (xm + 5, y + bh / 2), (xm, y + bh + 3), (xm - 5, y + bh / 2)], C_GOLD, C_GOLD, 0.5)
        if t2 < 6:
            s.text(xm + 9, y + 14.5, deg, 7.4, "Sans-Md", "start", INK2)
        else:
            s.text(xm - 4, y + bh + 13, deg, 7.4, "Sans-Md", "end", INK2)
    # alt bilgi kutulari
    yk, hk = 170, 56
    kutular = [
        ("Nabız hâlâ zayıfsa", ["İlk 30 ml/kg'dan sonra radyal nabız zayıf ya da alınamıyorsa 30 ml/kg bir kez daha"], "acc"),
        ("Hasta içebilince", ["Saatte ~5 ml/kg ORS eklenir; bebekte genellikle 3-4, çocukta 1-2 saat sonra"], "teal"),
        ("Damar yolu açılamazsa", ["30 dakika içinde açılamıyorsa nazogastrik sondayla ORS: saatte 20 ml/kg, 6 saat"], "gold"),
    ]
    wk = (462 - 10 - 2 * 10) / 3.0
    for j, (t, b, ton) in enumerate(kutular):
        s.box(10 + j * (wk + 10), yk, wk, hk, t, b, ton, 8.4, 7.4)
    return s.done()
