# -*- coding: utf-8 -*-
# Bolum 8 sekilleri: bagirsak protozoonlari
from sekil import *

@fig
def protozoon_agaci():
    s = Sekil(262)
    s.title("Bağırsak protozoonları: beş büyük grup ve akılda kalacak üyeleri")
    n = 5; g = 5; pw = (W - (n - 1) * g) / n
    gr = [("AMİPLER", "yalancı ayakla hareket", "teal", [("E. histolytica", 1), ("E. dispar", 0), ("E. coli", 0), ("Endolimax, Iodamoeba", 0)]),
          ("KAMÇILILAR", "kamçıyla hareket", "gold", [("Giardia", 1), ("Dientamoeba", 0), ("Chilomastix", 0), ("T. hominis", 0)]),
          ("SİLYALILAR", "kirpikle hareket", "plum", [("Balantidium coli", 1)]),
          ("KOKSİDYUMLAR", "ookist; ARB (+)", "acc", [("Cryptosporidium", 1), ("Cyclospora", 1), ("Cystoisospora", 1)]),
          ("MİKROSPORİDYA", "çok küçük spor", "ink", [("Enterocytozoon", 1), ("Encephalitozoon", 1), ("Vittaforma (göz)", 1)])]
    for k, (ad, alt, tone, uyeler) in enumerate(gr):
        x0 = k * (pw + g)
        s.rect(x0, 22, pw, 34, SOFT[tone], STRONG[tone], 1.0, r=5)
        s.text(x0 + pw / 2, 36, ad, 8.4, "Sans-Sb", "middle", STRONG[tone])
        s.text(x0 + pw / 2, 48, alt, 6.8, "Sans-It", "middle", INK2)
        for i, (u, pat) in enumerate(uyeler):
            y = 64 + i * 26
            s.rect(x0, y, pw, 22, colors.white, STRONG[tone] if pat else GREY, 0.9 if pat else 0.5, r=3)
            s.text(x0 + 6, y + 14, u, 7.4, "Sans-Sb" if pat else "Sans", "start", INK if pat else GREY)
            if pat: s.circle(x0 + pw - 8, y + 11, 2.8, C_ACC, None)
    s.circle(8, 188, 2.8, C_ACC, None)
    s.text(16, 190.5, "hastalık yapan (patojen)", 7.2, "Sans", "start", INK2)
    s.rect(130, 181, 10, 10, colors.white, GREY, 0.5, r=2)
    s.text(145, 190.5, "apatojen (zararsız komensal)", 7.2, "Sans", "start", INK2)
    s.rect(0, 202, W, 52, SOFT["sand"], GREY, 0.8, r=5)
    s.text(8, 216, "Sınavın sevdiği ayrıntılar", 8.4, "Sans-Sb", "start", INK)
    s.para(8, 228, "• Strongyloides stercoralis bir protozoon değil, nematoddur (sporozoa/koksidyum değildir).  • Mikrosporidyumlar bugün mantar sayılır; sınavda “sporozoon” denebilir.  • Dientamoeba adına rağmen amip değil, kamçılıdır ve kisti yoktur.", W - 16, 7.3, "Sans", "start", INK2, 9.2)
    return s.done()

@fig
def ameba_dongusu():
    s = Sekil(236)
    s.title("Entamoeba histolytica: kistten hastalığa yolculuk")
    bw = 142; gap = (W - 3 * bw) / 2.0; h = 52
    r1 = [("1  Kist yutulur", "Dört çekirdekli kist kirli su ya da besinle ağıza girer (mide asidine dayanıklı)", "sand"),
          ("2  Ekskistasyon", "İnce bağırsakta kist açılır: 1 kistten 8 küçük trofozoit", "gold"),
          ("3  Kalın bağırsak", "Trofozoitler kolon lümenine yerleşir ve çoğalır", "gold")]
    for i, (a, b, t) in enumerate(r1):
        x = i * (bw + gap); s.box(x, 22, bw, h, a, [b], t, 8.4, 6.9)
        if i < 2: s.arrow(x + bw, 22 + h / 2, x + bw + gap, 22 + h / 2, INK2, 1.1, 5)
    xa = 0; xb = W / 2 + 6; bw2 = W / 2 - 6
    s.box(xa, 112, bw2, 62, "Çoğu kişide: lümende kalır (komensal)", ["Trofozoit kist yapar; kist şekilli dışkıyla atılır. Asemptomatik kişi, bulaştırıcılığın başlıca kaynağıdır"], "green", 8.4, 7.0)
    s.box(xb, 112, bw2, 62, "Bir kısmında: dokuya girer (invaziv)", ["Kollajenaz vb. ile mukozayı yıkar: şişe ülser, kanlı-mukuslu ishal; portal kanla karaciğere: amipli karaciğer apsesi"], "acc", 8.4, 7.0)
    x3 = 2 * (bw + gap) + bw / 2
    s.elbow([(x3, 22 + h), (x3, 96), (bw2 / 2, 96), (bw2 / 2, 112)], C_GREEN, 1.1, 5)
    s.elbow([(x3, 96), (xb + bw2 / 2, 96), (xb + bw2 / 2, 112)], C_ACC, 1.1, 5)
    s.rect(0, 186, W, 44, SOFT["sand"], GREY, 0.8, r=5)
    s.para(8, 199, "Kist dayanıklıdır ve bulaştırır; trofozoit dayanıksızdır, çevrede çabuk ölür. Dışkıda kanlı-mukuslu dizanteri varsa trofozoit (eritrosit yutmuş), şekilli dışkıda kist aranır. Mikroskopide E. histolytica ile E. dispar ayırt edilemez.", W - 16, 7.5, "Sans", "start", INK2, 9.4)
    return s.done()

@fig
def ookist_boyut():
    s = Sekil(172)
    s.title("ARB (+) ookistler boyutlarıyla tanınır (kırmızı kan hücresiyle karşılaştırın)")
    k = 5.2  # pt / mikrometre
    y0 = 68
    def etiket(x, ad, boy, alt=""):
        s.text(x, 124, ad, 8.4, "Sans-Sb", "middle", INK)
        s.text(x, 135, boy, 7.4, "Sans", "middle", INK2)
        if alt: s.text(x, 145, alt, 6.9, "Sans-It", "middle", GREY)
    s.circle(52, y0, 3.5 * k, colors.HexColor("#E8B4B0"), colors.HexColor("#C0392B"), 0.8)
    s.circle(52, y0, 1.2 * k, colors.HexColor("#F3D5D2"), None)
    etiket(52, "Eritrosit", "~7 µm", "ölçü referansı")
    s.circle(140, y0, 2.5 * k, colors.HexColor("#E48C9C"), C_PLUM, 1.0)
    for dx, dy in ((-3.5, -3.5), (3.5, -3.5), (-3.5, 3.5), (3.5, 3.5)): s.circle(140 + dx, y0 + dy, 1.7, C_PLUM, None)
    etiket(140, "Cryptosporidium", "4-6 µm", "4 sporozoit; sporokist yok")
    s.circle(238, y0, 4.5 * k, colors.HexColor("#F0A4B4"), C_PLUM, 1.0)
    s.circle(238, y0, 2.0 * k, colors.HexColor("#E48C9C"), C_PLUM, 0.6)
    etiket(238, "Cyclospora", "8-10 µm", "ARB değişken boyanır; UV'de mavi")
    s.ellipse(398, y0, 13.0 * k, 7.5 * k, colors.HexColor("#F7C6B4"), C_ACC, 1.0)
    s.ellipse(398 - 30, y0, 5.6 * k, 3.4 * k, colors.HexColor("#E48C9C"), C_PLUM, 0.8)
    s.ellipse(398 + 30, y0, 5.6 * k, 3.4 * k, colors.HexColor("#E48C9C"), C_PLUM, 0.8)
    etiket(398, "Cystoisospora (Isospora)", "20-33 × 10-19 µm", "2 sporokist; en büyüğü")
    s.line(8, 163, 8 + 10 * k, 163, INK2, 1.4)
    s.text(8 + 10 * k + 6, 166, "10 µm", 7.2, "Sans", "start", INK2)
    return s.done()
