# -*- coding: utf-8 -*-
# Bolum 14 sekilleri: ribozom hedefleri, tetrasiklin emilimi, makrolid doku dagilimi
from sekil import *

RIB30 = colors.HexColor("#DCE9E9")
RIB50 = colors.HexColor("#F0E2DC")


@fig
def ribozom_hedef():
    s = Sekil(234)
    s.text(W / 2, 13, "Bakteri ribozomu: iki alt birim, iki ilaç ailesi", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Bakterinin 70S ribozomu insanın 80S ribozomundan farklıdır; protein sentezini bozan ilaçların seçiciliği buradan gelir.",
           7.2, "Sans-It", fill=INK2)

    # 50S ust, 30S alt
    s.ellipse(168, 62, 96, 26, RIB50, C_ACC, 1.2)
    s.text(168, 60, "50S", 10.5, "Sans-Sb", fill=C_ACC)
    s.text(168, 72, "(23S rRNA)", 6.8, "Sans", fill=INK)
    s.ellipse(168, 104, 106, 22, RIB30, C_TEAL, 1.2)
    s.text(168, 102, "30S", 10.5, "Sans-Sb", fill=C_TEAL)
    s.text(168, 113, "A noktası", 6.8, "Sans", fill=INK)
    s.line(62, 120, 274, 120, C_INK, 1.4)
    s.text(168, 132, "mRNA", 7.0, "Sans-Md", fill=INK2)

    s.rect(0, 150, 160, 36, SOFT["teal"], C_TEAL, 1.0, 3)
    s.text(8, 163, "TETRASİKLİNLER → 30S", 7.6, "Sans-Sb", anchor="start", fill=C_TEAL)
    s.text(8, 174, "Aminoaçil-tRNA'nın A noktasına", 6.9, "Sans", anchor="start", fill=INK)
    s.text(8, 183, "bağlanmasını engeller (geri dönüşümlü).", 6.9, "Sans", anchor="start", fill=INK)
    s.arrow(80, 150, 110, 112, C_TEAL, 1.2, 5)

    s.rect(176, 150, 160, 36, SOFT["acc"], C_ACC, 1.0, 3)
    s.text(184, 163, "MAKROLİDLER → 50S", 7.6, "Sans-Sb", anchor="start", fill=C_ACC)
    s.text(184, 174, "Peptidil-tRNA'nın A'dan P'ye", 6.9, "Sans", anchor="start", fill=INK)
    s.text(184, 183, "translokasyonunu engeller.", 6.9, "Sans", anchor="start", fill=INK)
    s.arrow(256, 150, 226, 74, C_ACC, 1.2, 5)

    s.rect(352, 40, W - 352, 146, SAND, RULE, 0.9, 3)
    s.text(360, 53, "Aynı ribozomu hedefleyen", 7.4, "Sans-Sb", anchor="start", fill=C_INK)
    s.text(360, 63, "öteki ilaçlar", 7.4, "Sans-Sb", anchor="start", fill=C_INK)
    lst = [("30S:", "aminoglikozitler,"), ("", "spektinomisin"),
           ("50S:", "kloramfenikol,"), ("", "klindamisin, linezolid,"), ("", "streptograminler, ketolidler")]
    for i, (a, b) in enumerate(lst):
        s.text(360, 78 + i * 11, a + " " + b, 6.9, "Sans-Md" if a else "Sans", anchor="start", fill=INK)
    s.text(360, 142, "Makrolid, kloramfenikol ve", 6.8, "Sans-It", anchor="start", fill=C_ACC)
    s.text(360, 151, "linkozamidler 50S'de aynı", 6.8, "Sans-It", anchor="start", fill=C_ACC)
    s.text(360, 160, "bölge için yarışır: birlikte", 6.8, "Sans-It", anchor="start", fill=C_ACC)
    s.text(360, 169, "verilmezler.", 6.8, "Sans-It", anchor="start", fill=C_ACC)

    s.rect(0, 196, W, 32, SOFT["gold"], C_GOLD, 0.8, 3)
    s.text(8, 209, "İkisi de bakteriyostatiktir", 7.6, "Sans-Sb", anchor="start", fill=C_GOLD)
    s.text(8, 221, "Bağlanma geri dönüşümlüdür: ilaç kesilince ribozom yeniden çalışır. Bu yüzden bağışıklığı baskılı hastada tek başlarına yetmeyebilir.",
           7.0, "Sans", anchor="start", fill=INK)
    return s.done()


@fig
def tetrasiklin_emilim():
    s = Sekil(224)
    s.text(W / 2, 13, "Tetrasiklin neden aç karnına ve sütsüz içilir?", 9.4, "Sans-Sb")

    s.rect(0, 26, 150, 58, SOFT["teal"], C_TEAL, 1.0, 4)
    s.text(75, 40, "Ağızdan alınır", 7.8, "Sans-Sb", fill=C_TEAL)
    s.text(75, 54, "Emilim yeri: mide ve", 7.0, "Sans", fill=INK)
    s.text(75, 64, "proksimal ince bağırsak", 7.0, "Sans", fill=INK)
    s.text(75, 76, "(pasif difüzyon + aktif taşıma)", 6.6, "Sans-It", fill=INK2)

    s.arrow(150, 55, 176, 55, C_INK, 1.2, 5)
    s.rect(176, 26, 150, 58, SOFT["acc"], C_ACC, 1.0, 4)
    s.text(251, 40, "Çok değerlikli katyon varsa", 7.8, "Sans-Sb", fill=C_ACC)
    s.text(251, 54, "Ca²⁺ (süt, yoğurt), Al³⁺ ve Mg²⁺", 7.0, "Sans", fill=INK)
    s.text(251, 64, "(antasit), Fe²⁺ (demir hapı)", 7.0, "Sans", fill=INK)
    s.text(251, 76, "ilaçla ŞELAT yapar", 7.0, "Sans-Md", fill=C_ACC)

    s.arrow(326, 55, 352, 55, C_INK, 1.2, 5)
    s.rect(352, 26, W - 352, 58, SOFT["plum"], C_PLUM, 1.0, 4)
    s.text((352 + W) / 2, 47, "Emilim DÜŞER", 8.6, "Sans-Sb", fill=C_PLUM)
    s.text((352 + W) / 2, 62, "Tedavi etkisiz kalabilir;", 7.0, "Sans", fill=INK)
    s.text((352 + W) / 2, 72, "ilaç katyonlardan 2 saat ayrı alınır", 6.8, "Sans", fill=INK)

    s.rect(0, 94, W, 58, SAND, RULE, 0.9, 3)
    s.text(8, 107, "Üyeler arasındaki fark", 7.6, "Sans-Sb", anchor="start", fill=C_INK)
    sat = ["Tetrasiklinin biyoyararlanımı yiyecekle yaklaşık %50 azalır; DOKSİSİKLİNİNKİ belirgin etkilenmez.",
           "Doksisiklin ve minosiklin uzun etkilidir: günde 1-2 doz yeter. Kısa etkililer (tetrasiklin, oksitetrasiklin,",
           "klortetrasiklin) günde 2-4 doz ister.",
           "Atılım: doksisiklin ağırlıkla bağırsak-safra yoluyla (dozun ~%90'ı), tigesiklin değişmeden feçesle."]
    for i, t in enumerate(sat):
        s.text(8, 120 + i * 10.5, "• " + t, 7.0, "Sans", anchor="start", fill=INK)

    s.rect(0, 162, W, 56, SOFT["gold"], C_GOLD, 0.8, 3)
    s.text(8, 175, "Bunun klinik karşılığı", 7.6, "Sans-Sb", anchor="start", fill=C_GOLD)
    s.text(8, 188, "Böbrek yetmezliğinde doksisiklin ve tigesiklin doz ayarı gerektirmez, öteki tetrasiklinler kullanılmamalıdır.",
           7.0, "Sans", anchor="start", fill=INK)
    s.text(8, 199, "Ağır karaciğer yetmezliğinde doksisiklin ve tigesiklin için doz ayarı gerekebilir.",
           7.0, "Sans", anchor="start", fill=INK)
    s.text(8, 210, "Tetrasiklinler diyalizle vücuttan atılamaz.", 7.0, "Sans", anchor="start", fill=INK)
    return s.done()


@fig
def makrolid_dagilim():
    s = Sekil(206)
    s.text(W / 2, 13, "Azitromisin: kanda az, dokuda çok", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Serum düzeyine bakarak 'ilaç yetersiz' demek yanılgıdır; makrolidler hücre içine ve dokuya çekilir.",
           7.2, "Sans-It", fill=INK2)

    # basit sutun karsilastirmasi
    taban, tepe = 150, 44
    kol = [("Serum", "× 1", 1, C_INK), ("Akciğerde\nklaritromisin", "6-8 kat", 6, C_TEAL),
           ("Balgam ve akciğerde\nazitromisin", "10-100 kat", 10, C_TEAL),
           ("Alveolar makrofaj\nve nötrofil", "en yüksek", 12, C_ACC)]
    gw = (W - 3 * 16) / 4
    for i, (ad, etiket, kat, renk) in enumerate(kol):
        x = i * (gw + 16)
        h = (taban - tepe) * (kat / 12.0)
        s.rect(x + gw * 0.18, taban - h, gw * 0.64, h, SOFT["teal"] if renk == C_TEAL else (SOFT["acc"] if renk == C_ACC else SAND),
               renk, 1.0, 3)
        s.text(x + gw / 2, taban - h - 5, etiket, 7.6, "Sans-Sb", fill=renk)
        for j, sat in enumerate(ad.split("\n")):
            s.text(x + gw / 2, taban + 12 + j * 9, sat, 6.9, "Sans-Md", fill=INK)
    s.line(0, taban, W, taban, RULE, 0.8)
    s.text(W, taban + 30, "(sütun yükseklikleri şematiktir)", 6.4, "Sans-It", anchor="end", fill=INK2)

    s.rect(0, 174, W, 30, SOFT["gold"], C_GOLD, 0.8, 3)
    s.text(8, 186, "Sonuç", 7.6, "Sans-Sb", anchor="start", fill=C_GOLD)
    s.text(8, 198, "Hücre içi yarı ömrü 40-68 saat olan azitromisin günde tek doz ve 5 günde verilir; bu rejim öteki makrolidlerin 10 günlük tedavisi kadar etkilidir.",
           6.9, "Sans", anchor="start", fill=INK)
    return s.done()
