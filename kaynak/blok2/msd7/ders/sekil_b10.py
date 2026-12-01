# -*- coding: utf-8 -*-
# Bolum 10 sekilleri: sestodlar ve trematodlar
from sekil import *

@fig
def taenia_iki_yol():
    s = Sekil(252)
    s.title("Taenia solium: aynı parazit, iki ayrı hastalık")
    bw = 104; gap = (W - 4 * bw) / 3.0; h = 58
    s.text(0, 22, "A) TAENİAZİS: kistli ET yutulur → bağırsakta erişkin tenya", 8.6, "Sans-Sb", "start", C_GOLD)
    r1 = [("Kistli domuz eti", "Çiğ/az pişmiş etteki larva (Cysticercus) yutulur", "gold"),
          ("Skoleks serbest kalır", "Ince bağırsakta kist açılır, skoleks çıkar", "gold"),
          ("Tutunma", "Skoleks vantuz ve çengelle mukozaya tutunur", "gold"),
          ("Erişkin tenya", "2-7 m; proglottid ve yumurta dışkıyla atılır", "gold")]
    for i, (a, b, t) in enumerate(r1):
        x = i * (bw + gap); s.box(x, 28, bw, h, a, [b], t, 8.4, 6.9)
        if i < 3: s.arrow(x + bw, 28 + h / 2, x + bw + gap, 28 + h / 2, INK2, 1.1, 5)
    s.text(112, 126, "B) SİSTİSERKOZ: YUMURTA yutulur → insan ara konak gibi davranır", 8.6, "Sans-Sb", "start", C_ACC)
    r2 = [("Yumurta yutulur", "Taşıyıcının eli, kirli sebze-su ya da otoenfeksiyon", "acc"),
          ("Onkosfer", "Yumurtadan çıkan larva bağırsak duvarını geçer", "acc"),
          ("Kanla yayılım", "Kas, göz, deri altı ve beyine ulaşır", "plum"),
          ("Kist (sistiserk)", "Beyinde: nörosistiserkoz; nöbet, hidrosefali", "plum")]
    for i, (a, b, t) in enumerate(r2):
        x = i * (bw + gap); s.box(x, 134, bw, h, a, [b], t, 8.4, 6.9)
        if i < 3: s.arrow(x + bw, 134 + h / 2, x + bw + gap, 134 + h / 2, INK2, 1.1, 5)
    # erisken tenya -> yumurta
    s.elbow([(W - bw / 2, 28 + h), (W - bw / 2, 108), (bw / 2, 108), (bw / 2, 134)], INK2, 1.1, 5, (3, 2))
    s.text(W / 2, 105, "yumurtalar dışkıyla çıkar", 6.8, "Sans-It", "middle", GREY)
    s.rect(0, 206, W, 40, SOFT["sand"], GREY, 0.8, r=5)
    s.para(8, 218, "T. saginata (sığır) yalnız taeniazis yapar: insan, T. saginata yumurtasıyla sistiserkoz yapmaz. Sistiserkoz T. solium'a özgüdür. Nörosistiserkoz endemik bölgelerde epilepsinin başlıca nedenidir; epilepsili kişilerde yaklaşık %29'unda saptanmıştır.", W - 16, 7.4, "Sans", "start", INK2, 9.2)
    return s.done()

@fig
def fasciola_dongusu():
    s = Sekil(222)
    s.title("Fasciola hepatica: su bitkisinden karaciğere")
    bw = 108; gap = (W - 4 * bw) / 3.0; h = 56
    r1 = [("Koyun/sığır", "Safra yolundaki erişkin yumurta bırakır; dışkıyla suya karışır", "sand"),
          ("Suda", "Yumurtadan miracidium çıkar ve salyangoza girer", "teal"),
          ("Salyangoz", "Serkerya gelişir ve sudan çıkıp bitkiye yapışır", "teal"),
          ("Su bitkisi", "Kistleşir: metaserkerya (su teresi gibi çiğ bitkide)", "gold")]
    for i, (a, b, t) in enumerate(r1):
        x = i * (bw + gap); s.box(x, 22, bw, h, a, [b], t, 8.4, 6.9)
        if i < 3: s.arrow(x + bw, 22 + h / 2, x + bw + gap, 22 + h / 2, INK2, 1.1, 5)
    r2 = [("İnsan yutar", "Çiğ su bitkisi ya da kirli su ile metaserkerya alınır", "gold"),
          ("Duodenum", "Kist açılır; genç solucan bağırsak duvarını geçer", "acc"),
          ("Karaciğer", "Parankimde 1-3 ay ilerler: akut evre", "acc"),
          ("Safra yolu", "Erişkin olur, yumurta bırakır: kronik evre", "plum")]
    y2 = 112
    for i, (a, b, t) in enumerate(r2):
        x = i * (bw + gap); s.box(x, y2, bw, h, a, [b], t, 8.4, 6.9)
        if i < 3: s.arrow(x + bw, y2 + h / 2, x + bw + gap, y2 + h / 2, INK2, 1.1, 5)
    x4 = 3 * (bw + gap) + bw / 2
    s.elbow([(x4, 22 + h), (x4, 96), (bw / 2, 96), (bw / 2, y2)], INK2, 1.1, 5)
    s.text(W / 2, 93, "yeme", 7, "Sans-It", "middle", GREY)
    s.text(W / 2, 196, "Akut evrede (karaciğerde göç) ateş, sağ üst kadran ağrısı, ürtiker ve belirgin eozinofili görülür; yumurta henüz dışkıda yoktur.", 7.2, "Sans-It", "middle", INK2)
    s.text(W / 2, 208, "Kronik evrede safra yolu belirtileri vardır ve dışkıda yumurta bulunur. İlaç: triklabendazol.", 7.2, "Sans-It", "middle", INK2)
    return s.done()
