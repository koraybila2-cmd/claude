import sys, re; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b08.txt")
def sil_tablo(rx_cap):
    for a in f.bul(rx_cap):
        b = a
        for i in range(a + 1, len(f.L) + 1):
            if f.L[i - 1].startswith("|"): b = i
            else: break
        f.sil(a, b)
f.sil(3)
for i in f.bul(r"^@GORSEL"): f.sil(i)
f.sil_satir(r"^@DIKKAT Ruam ile melioidoz")
sil_tablo(r"^\|= Lyme hastalığı bir bakışta")
sil_tablo(r"^\|= Leptospiroz bir bakışta")
sil_tablo(r"^\|= Şarbon ve veba bir bakışta")
f.degis(80, "Epidemiyoloji, ayırıcı tanı ve bir bakışta", "Epidemiyoloji ve ayırıcı tanı")
f.yeni_sorular(["Eritema migrans ve tedavi", "Dönek ateşte ateşsiz dönem", "Leptospirozda zamana göre tanı",
                "Melioidozda etken ve tedavi", "Çiğ istiridye sonrası şok"])
f.turs("olguların çoğunda (yaklaşık dörtte üçünde) görülür, ağrısızdır",
       "Tipik eritema migrans varsa tanı klinik olarak konur ve laboratuvar beklenmez",
       "pozitif ya da şüpheli çıkarsa Western blotla doğrulanır",
       "Eritema migrans ve çoğu evrede doksisiklin; sekiz yaş altı çocuk ve gebede amoksisilin; menenjit, karditte ve ileri nörolojik tutulumda seftriakson",
       "insanda kullanılan bir aşı yoktur",
       "ateşsiz dönemde bakteri dolaşımdan çekildiği için yayma negatif olabilir",
       "aynı Giemsa yaymasında sıtmada alyuvarın içinde parazit, dönek ateşte alyuvarların arasında sarmal bakteri görülür",
       "bilirubinin çok yükselmesine karşın transaminazların ancak hafif yükselmesi",
       "Hafif olguda doksisiklin ya da amoksisilin; ağır olguda intravenöz penisilin G ya da seftriakson verilir",
       "Risk gruplarında doksisiklin profilaksisi",
       "dünyada yılda yaklaşık bir milyon olgu ve altmış bin dolayında ölüm tahmin edilir",
       "koruyucu antijen (hücreye giriş kapısı açar), ödem faktörü (hücre içi cAMP'yi artırıp doku ödemi yapar) ve letal faktör (makrofajı öldürür, bağışıklığı çökertir)",
       "Ağrısızlık ayırıcı tanıda önemlidir (stafilokok ve streptokok ülserleri ağrılıdır)",
       "Tedavi siprofloksasin ya da doksisiklindir (duyarlı suşta penisilin)",
       "ölü hayvanın açılmaması (hava ile temas sporu oluşturur)",
       "Tedavisiz bubonik vebanın ölüm oranı yaklaşık %30-60'tır",
       "streptomisin ya da gentamisin; doksisiklin ve siprofloksasin alternatiftir; temaslıya doksisiklin profilaksisi",
       "kemirgenler önce öldürülürse aç kalan pireler yeni konak olarak insana geçer",
       "selektif besiyeri (Ashdown) kullanılır",
       "damar yoluyla seftazidim ya da bir karbapenem (meropenem)",
       "ağızdan trimetoprim-sulfametoksazol (bazı rejimlerde doksisiklinle birlikte)",
       "çift serum örneğinde mikroimmünfloresan ya da kompleman birleşmesi ile antikor titresinde dört kat artış",
       "Kültür laboratuvar çalışanları için tehlikeli olduğundan rutinde yapılmaz",
       "gebe ve çocukta makrolid, örneğin azitromisin",
       "yara enfeksiyonunda ilk 12-24 saatte cerrahi debridman ve gerekirse fasiyotomi yapılır",
       "amoksisilin-klavulanata ve ikinci kuşak sefalosporinlere dirençli olabildiği için profilakside bu ilaçlar seçilmez")
f.yaz()
