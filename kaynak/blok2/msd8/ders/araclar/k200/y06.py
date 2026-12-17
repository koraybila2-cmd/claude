import sys, re; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b06.txt")
def sil_tablo(rx_cap):
    for a in f.bul(rx_cap):
        b = a
        for i in range(a + 1, len(f.L) + 1):
            if f.L[i - 1].startswith("|"): b = i
            else: break
        f.sil(a, b)
f.sil(3); f.sil(13, 14)
for i in f.bul(r"^@GORSEL"): f.sil(i)
f.degis(24, '@BIL Brucella neden "laboratuvarın kâbusu"? | ', "**Laboratuvarda üreme ve güvenlik.** ")
f.sil(82)
f.sil(105)
f.degis(131, '@DIKKAT Virülansın "en önemli" faktörü nedir? | ', "**Virülansın en önemli faktörü.** ")
f.degis(201, "@DIKKAT *B. canis* ve *B. ovis* neden Wright'ta negatif? | ", "**Neden *B. canis* ve *B. ovis* Wright'ta negatiftir?** ")
f.sil(159); f.sil(218)
sil_tablo(r"^\|= Brucella'nın çeşitli ortamlarda canlı kalma süreleri")
f.ekle(73, "Canlı kalma süreleri: sütte 17 gün, tereyağında 4 ay, ==kremada 142 gün==, %10 tuzlu peynirde 45 gün, dondurmada 1 ay, tuzlanmış domuz etinde 3 hafta, suda 15 gün, ahır duvarı ve zemininde 4 ay.\n")
f.sil(118)
sil_tablo(r"^\|= Hücre içi yaşam hastada neyi açıklar")
f.satir(205, "**Ayırıcı tanı.** Dalgalı ateş, hepatosplenomegali ve eklem tutulumu tifo (nispi bradikardi, gül lekeleri), tüberküloz, enfektif endokardit, lenfoma, sıtma, ankilozan spondilit (HLA-B27) ve öteki zoonozlarla (Q ateşi, tularemi, leptospiroz; karşılaştırma tablosu 6.7'de) karışabilir; ayırt ettiren kültür, seroloji ve hayvan temasıdır.")
sil_tablo(r"^\|= Brusellozu taklit eden hastalıklar")
sil_tablo(r"^\|= Bruselloz bir bakışta")
f.yeni_sorular(["Gebelikte bruselloz tedavisi", "Neden iki ilaç ve altı hafta?", "Genç erkekte ateş ve testis ağrısı",
                "Serolojide yalancı pozitiflik", "Tür ayrımı"])
f.turs("*B. melitensis* H₂S yapmaz; *B. abortus* 2. günde, *B. suis* 3-5. günde pozitifleşir",
       "*B. melitensis* hiçbirinden etkilenmeden çoğalır (dirençlidir); *B. abortus* yalnız tionin tarafından, *B. suis* ise tionin dışındaki boyalar (örneğin bazik fuksin) tarafından durdurulur",
       "Brucella penisilinlere dirençlidir; sülfonamid (trimetoprim-sülfametoksazol), streptomisin, tetrasiklin (doksisiklin) ve rifampisine duyarlıdır",
       "Enfeksiyonlu kişilerin bir kısmında belirti hiç görülmez (subklinik bruselloz)",
       "Lökosit formülünde lenfosit ve monosit oranı artar (lenfomonositoz)",
       "*B. melitensis* özellikle gebeliğin ilk üç ayında düşüğe neden olabilir",
       "relaps genellikle tedavinin kesilmesinden 3-6 ay sonra, çoğu kez 12 ay içinde görülür",
       "Kültürler %5-10 CO₂'li ortamda 37 °C'de en çok 30 gün tutulur",
       "IgG üç hafta içinde yükselir ve 6-8 haftada zirve yapar",
       "BOS kültürü az olguda pozitiftir (%5-30)",
       "hücre sayısı orta derecede artar ve lenfosit baskındır (lenfositoz), protein orta derecede yüksektir, glukoz çoğunlukla normal sınırlardadır",
       "*B. abortus* RB51 suşu rifampisine, *B. melitensis* Rev-1 suşu streptomisine dirençlidir",
       "tedavi başarısı klinik iyileşmeyle değerlendirilir, hasta tedavi bittikten sonra en az bir yıl relaps açısından izlenir",
       "peyniri tuzlamak ya da kısa süre olgunlaştırmak yetmez",
       "10-100 bakteri solumak hastalık için yeterlidir",
       "İnsandan insana bulaş çok nadir olduğu için hasta izolasyonu gerekmez",
       "*B. canis* köpeklerden bulaşır; insanda seyrek ve çoğunlukla hafif seyreder",
       "aminoglikozitli ikili, rifampisinli ikiliden daha az relaps verir",
       "doksisiklin ve aminoglikozit verilmez; doğuma yakın TMP-SMX'ten kaçınılır",
       "En az 3 ay (odaklı hastalıkta tedavi uzatılır)",
       "Aylarca (en az 3-6 ay), BOS bulguları düzelene kadar")
f.yaz()
