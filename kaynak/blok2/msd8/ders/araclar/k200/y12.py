import sys, re; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b12.txt")
def sil_tablo(rx_cap):
    for a in f.bul(rx_cap):
        b = a
        for i in range(a + 1, len(f.L) + 1):
            if f.L[i - 1].startswith("|"): b = i
            else: break
        f.sil(a, b)
f.sil(3)
sil_tablo(r"^\|= Filaryalar bir bakışta")
sil_tablo(r"^\|= Sestodlar bir bakışta")
sil_tablo(r"^\|= Antihelmintiklerin hedefleri")
f.yeni_sorular(["Onkoserkiyaz tedavisi", "Hidatik kist", "Sistiserkoz", "Fasciola tedavisi", "İlaç ve hedef"])
f.turs("*W. bancrofti* mikrofilaryaları çoğunlukla gece (yaklaşık 22.00-02.00) çevre kanda çoğalır; gündüz akciğer kılcallarında bekler",
       "Pasifik'te *Aedes* gündüz ısırdığı için orada mikrofilarya gündüz de bulunur",
       "Doksisiklin *Wolbachia*'yı öldürerek erişkin kurtları zayıflatır",
       "Hidrosel cerrahiyle tedavi edilir",
       "ivermektin her 6-12 ayda yinelenir",
       "Doksisiklin *Wolbachia*'yı yok ederek erişkini sterilize eder",
       "İnsan bu döngünün çıkmaz sokağıdır, çünkü kisti köpeğe geçiremez",
       "ELISA gibi seroloji destekleyicidir, ama negatif sonuç dışlamaz",
       "Albendazol işlemden önce ve sonra verilir",
       "*T. saginata* yumurtası insanda sistiserkoz yapmaz",
       "gelişmekte olan ülkelerde edinsel epilepsinin başlıca nedenidir",
       "Görüntülemede kistin içinde skoleksi gösteren bir nokta",
       "Akut tabloda (enfeksiyondan 2-8 hafta sonra, yumurta üretimi başlarken)",
       "yumurta atımı öğlen en yüksektir",
       "olgun kurtlara etkilidir, genç şistozomüllere etkisizdir; bu yüzden akut enfeksiyonda tedavi 4-6 hafta sonra tekrarlanır",
       "Katayama sendromunda steroid gerekebilir",
       "Triklabendazol seçilmiş ilaçtır; prazikuantel burada etkisizdir",
       "Kişi larvalı kopepodları içen suyla alınca mide asidi kopepodu öldürür, larva serbest kalır, bağırsak duvarını geçip karın arkasında erişkin olur",
       "Kas enzimleri (CK) yükselir",
       "Mebendazol neredeyse emilmez; yalnızca bağırsak lümenindeki solucanlara etkir",
       "Gebelikte ve küçük çocukta (yaklaşık 15 kg altı) kaçınılır",
       "mikrofilaryanın yüzeyini fagositlerin tanıyabileceği hâle getirir ve dolaşımdan temizlenmesini sağlar")
f.yaz()
