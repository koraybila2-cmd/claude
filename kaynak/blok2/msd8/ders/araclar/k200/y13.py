import sys, re; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b13.txt")
def sil_tablo(rx_cap):
    for a in f.bul(rx_cap):
        b = a
        for i in range(a + 1, len(f.L) + 1):
            if f.L[i - 1].startswith("|"): b = i
            else: break
        f.sil(a, b)
f.sil(3)
f.sil(83)
sil_tablo(r"^\|= Amebiyaz bir bakışta")
f.degis(27, "*Entamoeba histolytica* iki yüzlüdür: lümende yaşayan çoğu amipten farklı olarak dokuya da girer.", "*Entamoeba histolytica* iki yüzlüdür: ==hem dokuda hem bağırsak lümeninde yerleşir==; lümende yaşayan çoğu amipten farklı olarak dokuya da girer.")
f.degis(55, "kolonda (en sık çekum ve çıkan kolonda) kitle", "==kolonda (en sık çekum ve çıkan kolonda)== kitle")
f.yeni_sorular(["Amebik karaciğer apsesi tedavisi", "Nitroimidazol mekanizması", "Kriptosporidiyaz", "Pneumocystis tedavisi"])
f.turs("Kist klorlamaya ve soğuğa dayanıklıdır; bu yüzden klorlu su yetmez, su filtre edilmeli ya da kaynatılmalıdır",
       "geçmiş kolit öyküsü olmayabilir",
       "Karaciğer apsesinde nitroimidazolün süresi 5-10 gündür",
       "Asemptomatik kist taşıyıcısında yalnızca lümen amibisiti verilir",
       "Kist soğuk suda aylarca canlı kalır ve klora dirençlidir",
       "mikrovillusları kısaltır, disakkaridaz (laktaz) eksikliğine yol açar ve safra tuzlarını bozarak yağ emilimini engeller",
       "dışkı antijen testi ve PCR en duyarlıdır",
       "tinidazol (tek doz 2 g) ve ornidazol aynı grubun alternatifleridir",
       "Gebelikte paromomisin tercih edilir",
       "Çamaşır ve tuvalet oturağıyla bulaşma çok seyrektir",
       "Cinsel partnerler belirtisiz olsalar da eşzamanlı tedavi edilir; yeniden bulaşın en sık nedeni budur",
       "Bağışıklığı baskılanmış kişide (AIDS, CD4 <100) kronik, kolera benzeri, günde litrelerce su kaybettiren ishal ve safra yolu tutulumu yapabilir",
       "Tinidazol ve ornidazol metronidazolden daha lipofiliktir",
       "bulantı, kusma, kızarma ve çarpıntı olur",
       "(1→3)-β-D-glukan yüksekliği",
       "ilk seçenek **TMP-SMX**'tir (21 gün)",
       "Orta-ağır olguda (PaO<sub>2</sub> <70 mmHg) kortikosteroid eklenir")
f.yaz()
