# -*- coding: utf-8 -*-
# Bolum 9 sekilleri: nematodlar
from sekil import *

@fig
def strongyloides_dongu():
    s = Sekil(270)
    s.title("Strongyloides stercoralis: üç döngü, tek parazit")
    bw = 84; gap = (W - 5 * bw) / 4.0; h = 62
    r1 = [("1  Deri", "Filariform larva ayak derisinden girer", "gold"),
          ("2  Akciğer", "Venöz kanla akciğere; alveolden çıkar", "gold"),
          ("3  Yutma", "Trakeadan öksürülür, yutulur", "gold"),
          ("4  İnce bağırsak", "Dişi erişkin (eşeysiz çoğalır), mukozada yumurta bırakır", "teal"),
          ("5  Dışkı", "Larva mukozada çıkar: dışkıda rabditiform larva (tanı)", "teal")]
    for i, (a, b, t) in enumerate(r1):
        x = i * (bw + gap); s.box(x, 22, bw, h, a, [b], t, 8.4, 6.8)
        if i < 4: s.arrow(x + bw, 22 + h / 2, x + bw + gap, 22 + h / 2, INK2, 1.1, 5)
    x5 = 4 * (bw + gap) + bw / 2
    # serbest yasam
    s.box(0, 130, 232, 78, "Toprakta: serbest yaşam döngüsü", ["Rabditiform larva serbest erkek ve dişi erişkine dönüşür; yumurta bırakır; yeni larvalar filariform olup deriye girer. Nematodlar arasında yalnız Strongyloides'te vardır."], "green", 8.6, 7.0)
    s.elbow([(x5, 22 + h), (x5, 116), (116, 116), (116, 130)], C_GREEN, 1.1, 5)
    s.text(300, 111, "dışkıyla toprağa", 6.8, "Sans-It", "middle", GREY)
    # otoenfeksiyon
    s.box(250, 130, 232, 78, "Bağırsakta: otoenfeksiyon", ["Rabditiform larva bağırsakta ya da anüs çevresinde filariform olur, mukozadan/perianal deriden yeniden girer. Enfeksiyon yıllarca sürer; bağışıklık baskısında larva sayısı patlar: hiperenfeksiyon."], "acc", 8.6, 7.0)
    s.elbow([(x5, 22 + h), (x5, 116), (366, 116), (366, 130)], C_ACC, 1.1, 5)
    s.rect(0, 218, W, 44, SOFT["sand"], GREY, 0.8, r=5)
    s.para(8, 230, "Hiperenfeksiyonda (steroid, HTLV-1, AIDS, kanser, nakil) akciğerde, beyin zarında ve dokularda yoğun larva bulunur; bağırsak bakterilerinin eşlik ettiği sepsis ya da menenjit görülür.", W - 16, 7.4, "Sans", "start", INK2, 9.2)
    s.para(8, 252, "Tanı: dışkıda/balgamda larva, eozinofili, seroloji. Tedavi: ivermektin.", W - 16, 7.4, "Sans-Sb", "start", INK, 9.2)
    return s.done()
