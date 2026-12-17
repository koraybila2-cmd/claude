import sys, re; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b09.txt")
def sil_basliklar(rx):
    for a in f.bul(rx):
        b = a
        for i, s in f._gecerli():
            if i > a and re.match(r"^(#{1,3} |@OZET|@YENISORULAR|@SORULAR|@/KAVRAMLAR)", s): break
            b = i
        f.sil(a, b)
def sil_tablo(rx_cap):
    for a in f.bul(rx_cap):
        b = a
        for i in range(a + 1, len(f.L) + 1):
            if f.L[i - 1].startswith("|"): b = i
            else: break
        f.sil(a, b)
f.sil(3); f.sil(7); f.sil(10); f.sil(12, 13); f.sil(15)
for i in f.bul(r"^@GORSEL"): f.sil(i)
for i in f.bul(r"^@(BIL|KLINIK) "): f.sil(i)
sil_basliklar(r"^### Ayırıcı tanı")
sil_tablo(r"^\|= .*bir bakışta")

# ---- ikinci tur: tablo kes, yeni sorular, turuncu ----
sil_tablo(r"^\|= Türkiye'de saptanan ya da karşılaşılması olası hantavirüsler")
f.ekle(210, "Türkiye'de Puumala 40. enlemin kuzeyindeki Karadeniz'de ve Marmara'nın doğusunda, Dobrava ve Seoul tüm ülkede, Saaremaa Trakya'nın kuzeyinde, Tula Tuz Gölü'nün doğusundaki Anadolu'da bulunur.\n")
sil_tablo(r"^\|= Ortak mekanizmadan klinik bulguya")
f.yeni_sorular(["KKKA'da erken tanı testi", "Viral kanamalı ateşte şok", "İkinci dang enfeksiyonu",
                "Zika ve mikrosefali", "Ebola hakkında yanlış ifade", "Virüs ailesi eşleştirmesi"])
f.turs("Türkiye'de bildirilen oran yaklaşık %5'tir",
       "Kene ısırığından sonra 1-3 gün (en çok 9 gün)",
       "kan ya da doku temasından sonra 5-6 gün (en çok 13 gün)",
       "Ölüm genellikle hastalığın ikinci haftasında kanama, şok ve çoklu organ yetmezliğiyle olur",
       "hastalığın ilk günlerinde pozitiftir ve en hızlı kesin tanı yoludur",
       "hücre kültüründe virüs üretmek en yüksek biyogüvenlik düzeyini (BSL-4) gerektirir",
       "kas içi enjeksiyondan kaçınılır (hematom riski)",
       "aspirin ve diğer NSAİİ'ler trombosit işlevini bozduğu için verilmez",
       "Yüksek riskli temas sonrasında (iğne batması, mukozaya kan sıçraması) ribavirin ile temas sonrası profilaksi uygulanır",
       "ölüm oranı virüse göre %1'in altından %15'e kadar değişir",
       "Kuluçka 1-5 haftadır",
       "insandan insana bulaşabilen tek hantavirüs",
       "Kuluçka haftalar sürer (2-4 hafta; en çok altı hafta)",
       "Dang virüsünün dört serotipi vardır (DENV-1, 2, 3, 4)",
       "Hastalığın ilk 5-7 gününde NS1 antijeni ve RT-PCR virüsü gösterir",
       "Özgül antiviral yoktur; destek tedavisi (ağrı kesici, ateş düşürücü, sıvı) yeterlidir",
       "Kuluçka 2-21 gündür",
       "Hemorajik ateşlerde hastalık yapmak için 1-10 virüs yeter",
       "sarılık, kanama (kahve telvesi gibi kusma), böbrek yetmezliği ve şok",
       "6 aydan küçük bebeklerde (aşı ensefaliti riski), timus hastalığında ve (aşı virüsü tavuk embriyosunda üretildiği için) ciddi yumurta alerjisinde kullanılmaz",
       "Kuluçka 2-14 gündür (ortalama 5)")
f.yaz()
