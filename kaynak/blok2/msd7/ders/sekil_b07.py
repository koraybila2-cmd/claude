# -*- coding: utf-8 -*-
# Bolum 7 sekilleri: toksin kaynakli ishaller
from sekil import *

@fig
def toksin_nerede():
    s = Sekil(270)
    s.title("Toksin nerede yapılıyor? Yemeğe girmeden mi, bağırsağın içinde mi?")
    pw = (W - 12) / 2.0
    # sol panel
    s.rect(0, 22, pw, 36, SOFT["gold"], C_GOLD, 1.0, r=5)
    s.text(pw / 2, 36, "BESİNDE ÖNCEDEN YAPILMIŞ TOKSİN", 8.6, "Sans-Sb", "middle", C_GOLD)
    s.text(pw / 2, 49, "besin zehirlenmesi: kuluçka kısa, ateş yok", 7.2, "Sans-It", "middle", INK2)
    sol = [("S. aureus", "1-6 saat · bulantı, ani kusma", "kremalı pasta, salata, jambon"),
           ("B. cereus (emetik)", "1-6 saat · kusma", "pirinç, kızarmış pilav"),
           ("C. botulinum", "12-72 saat · inen gevşek felç", "konserve, ev yapımı gıda")]
    for i, (a, b, c) in enumerate(sol):
        y = 64 + i * 46
        s.rect(0, y, pw, 40, colors.white, C_GOLD, 0.8, r=4)
        s.text(8, y + 13, a, 8.8, "Sans-Sb", "start", INK)
        s.text(8, y + 25, b, 7.4, "Sans", "start", INK2)
        s.text(8, y + 35, c, 7.0, "Sans-It", "start", GREY)
    # sag panel
    x0 = pw + 12
    s.rect(x0, 22, pw, 36, SOFT["teal"], C_TEAL, 1.0, r=5)
    s.text(x0 + pw / 2, 36, "BAĞIRSAKTA YAPILAN TOKSİN", 8.6, "Sans-Sb", "middle", C_TEAL)
    s.text(x0 + pw / 2, 49, "önce bakteri yerleşir, toksini orada yapar", 7.2, "Sans-It", "middle", INK2)
    sag = [("V. cholerae", "kolera toksini · pirinç suyu gibi ishal"), ("ETEC", "LT ve ST · seyyah ishali"),
           ("C. perfringens", "8-16 saat · sporlanırken enterotoksin"), ("B. cereus (diyare)", "8-16 saat · ısıya duyarlı enterotoksin"),
           ("C. difficile", "antibiyotik sonrası · toksin A ve B"), ("Bebek botulizmi", "bağırsakta çimlenen spor → toksin")]
    for i, (a, b) in enumerate(sag):
        y = 64 + i * 23
        s.rect(x0, y, pw, 20, colors.white, C_TEAL, 0.8, r=3)
        s.text(x0 + 7, y + 13, a, 8.0, "Sans-Sb", "start", INK)
        s.text(x0 + pw - 6, y + 13, b, 6.8, "Sans", "end", INK2)
    s.rect(0, 206, W, 60, SOFT["sand"], GREY, 0.8, r=5)
    s.text(8, 220, "Neden bu ayrım önemli?", 8.6, "Sans-Sb", "start", INK)
    notes = ["Önceden yapılmış toksin: bakteriyi öldürmek yetmez; S. aureus enterotoksini ve B. cereus emetik toksini ısıya dayanıklıdır, yemek pişse de zehirli kalır.",
             "Botulinum toksini ısıya duyarlıdır (kaynatmak yok eder) ama sporları dayanıklıdır; bu yüzden konserve ve ev yapımı gıdada risk vardır.",
             "Bağırsakta yapılan toksin için canlı bakteriyi yutmak gerekir; “hazır toksin alınmasıyla” hastalık yapmayan örnek C. difficile'dir."]
    y = 232
    for n_ in notes:
        y = s.para(12, y, "• " + n_, W - 20, 7.3, "Sans", "start", INK2, 9.0) + 1.5
    return s.done()

@fig
def kolera_toksin():
    s = Sekil(196)
    s.title("Kolera toksini: tek bir enzim, hücreyi sürekli “açık” bırakır")
    bw = 142; gap = (W - 3 * bw) / 2.0; h = 54
    r1 = [("1  Toksin salgılanır", "Bakteri ince bağırsağa yerleşir; A-B₅ yapılı kolera toksinini salgılar", "acc"),
          ("2  B₅ bağlanır", "Beş B alt birimi enterosit yüzeyindeki GM1 gangliyozidine tutunur", "gold"),
          ("3  A1 hücreye girer", "Toksin hücreye alınır; enzim parçası (A1) serbest kalır", "gold")]
    for i, (a, b, t) in enumerate(r1):
        x = i * (bw + gap); s.box(x, 22, bw, h, a, [b], t, 8.4, 7.0)
        if i < 2: s.arrow(x + bw, 22 + h / 2, x + bw + gap, 22 + h / 2, INK2, 1.1, 5)
    bw2 = 108; gap2 = (W - 4 * bw2) / 3.0
    r2 = [("4  Gsα kilitlenir", "A1, Gsα proteinini ADP-ribozile eder: hep “açık” kalır", "plum"),
          ("5  cAMP ↑↑", "Adenilat siklaz durmadan cAMP yapar", "plum"),
          ("6  CFTR açılır", "PKA kanalı açar: Cl⁻ lümene; NHE3 kapanır", "teal"),
          ("7  Pirinç suyu", "Na⁺ ve su klorürü izler: kansız, sulu, bol ishal", "teal")]
    y2 = 112
    for i, (a, b, t) in enumerate(r2):
        x = i * (bw2 + gap2); s.box(x, y2, bw2, 56, a, [b], t, 8.4, 6.9)
        if i < 3: s.arrow(x + bw2, y2 + 28, x + bw2 + gap2, y2 + 28, INK2, 1.1, 5)
    x3 = 2 * (bw + gap) + bw / 2
    s.elbow([(x3, 22 + h), (x3, 94), (bw2 / 2, 94), (bw2 / 2, y2)], INK2, 1.1, 5)
    s.text(W / 2, 91, "hücre içinde", 7, "Sans-It", "middle", GREY)
    s.text(W / 2, 184, "Glukoz-Na⁺ taşıyıcısı (SGLT1) sağlam kalır; bu yüzden glukozlu oral sıvı (ORS) emilimi sürdürür (2.6).", 7.6, "Sans-It", "middle", GREY)
    return s.done()

@fig
def botulinum_zinciri():
    s = Sekil(236)
    s.title("Botulinum toksini: bağırsaktan sinir ucuna, oradan felce")
    bw = 148; gap = (W - 3 * bw) / 2.0; h = 52
    r1 = [("Besin botulizmi", "Besinde önceden yapılmış toksin yutulur (konserve, ev yapımı)", "gold"),
          ("Bebek botulizmi", "Sporlar bağırsakta çimlenir, toksin orada yapılır (bal, toz)", "teal"),
          ("Yara botulizmi", "Yarada spor çimlenir, toksin yapar (enjeksiyonla ilaç kullanımı)", "plum")]
    for i, (a, b, t) in enumerate(r1):
        x = i * (bw + gap); s.box(x, 22, bw, h, a, [b], t, 8.4, 6.9)
        if i == 1: s.arrow(x + bw / 2, 22 + h, x + bw / 2, 90, INK2, 1.0, 5)
        elif i == 0: s.elbow([(x + bw / 2, 22 + h), (x + bw / 2, 101), (W / 2 - 90, 101)], INK2, 1.0, 5)
        else: s.elbow([(x + bw / 2, 22 + h), (x + bw / 2, 101), (W / 2 + 90, 101)], INK2, 1.0, 5)
    s.box(W / 2 - 90, 90, 180, 22, "Toksin kana geçer", [], "acc", 8.6)
    s.arrow(W / 2, 112, W / 2, 126, INK2, 1.1, 5)
    bw2 = 108; gap2 = (W - 4 * bw2) / 3.0
    r2 = [("Sinir ucuna bağlanır", "Kolinerjik sinir terminaline girer", "ink"),
          ("SNARE kesilir", "Hafif zincir (çinko endopeptidaz) SNAP-25 ve VAMP gibi SNARE proteinlerini keser", "plum"),
          ("Asetilkolin salınmaz", "Veziküller zarla kaynaşamaz", "plum"),
          ("Gevşek felç", "Kas uyarılmaz: inen, simetrik felç; ateş yok, bilinç açık", "acc")]
    for i, (a, b, t) in enumerate(r2):
        x = i * (bw2 + gap2); s.box(x, 126, bw2, 62, a, [b], t, 8.2, 6.8)
        if i < 3: s.arrow(x + bw2, 126 + 31, x + bw2 + gap2, 126 + 31, INK2, 1.1, 5)
    s.rect(0, 196, W, 34, SOFT["sand"], GREY, 0.8, r=5)
    s.text(8, 210, "Ayırt edin: botulizm aşağı iner (önce göz, yüz, yutma); Guillain-Barré yukarı çıkar (önce ayaklar).", 7.6, "Sans-Sb", "start", INK)
    s.text(8, 223, "Tedavi: antitoksin (kanıtı beklemeden) ve solunum desteği; bebekte insan botulizm immün globülini.", 7.6, "Sans", "start", INK2)
    return s.done()
