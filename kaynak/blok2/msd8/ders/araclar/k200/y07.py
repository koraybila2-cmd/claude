import sys, re; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b07.txt")
f.sil(3)
for i in f.bul(r"^@GORSEL"): f.sil(i)
f.degis(143, "@DIKKAT Oroya ateşi ve Lutzomyia türü | ", "**Oroya ateşi ve vektörü.** ")
f.yeni_sorular(["Hücre içi yerleşim", "Kronik Q ateşinde serolojik bulgu", "Anaplazmoz tanısı ve tedavisi",
                "HIV hastasında kanayan deri nodülleri", "Tularemi: boğaz ağrısı ve servikal lenfadenopati"])
f.turs("Bit olmadığı sürece başkasına bulaşmaz, ama bit varsa yeni bir salgın başlatabilir",
       "doksisiklin (salgında tek doz yeterlidir)",
       "Asya ve Pasifik'te trombikülid akar larvasının (chigger) ısırığıyla bulaşır",
       "Trakya'da 2003-2009 arasında 128 olgu laboratuvarla doğrulanmıştır",
       "kuruyup toza karışır ve rüzgârla uzaklara taşınır",
       "Enfekte kişilerin yaklaşık yüzde altmışı belirtisizdir",
       "Gebelikte düşük, ölü doğum ve erken doğum yapabilir",
       "en sık kan kültüründe üreme olmayan (kültür negatif) endokarditle ortaya çıkar",
       "akut enfeksiyonda faz II antikorları (IgG ve IgM), kronik enfeksiyonda faz I IgG yüksek bulunur",
       "gebelikte doksisiklin kullanılmaz, trimetoprim-sulfametoksazol verilir",
       "Kronik enfeksiyonda ve endokarditte doksisiklin ile hidroksiklorokin birlikte, en az 18 ay",
       "Döküntü HGA'da seyrektir (olguların yüzde onundan azında)",
       "tanı laboratuvar sonucu beklenmeden, klinik şüpheyle başlanır ve ateş düştükten sonra en az üç gün sürdürülür (toplam 7-14 gün)",
       "Beta-laktamlar, aminoglikozitler ve makrolidler etkisiz ya da güvenilmezdir",
       "kedi tırmığı ya da ısırığından günler sonra ısırık yerinde papül ve bölgesel lenfadenopati; genellikle kendiliğinden geçer",
       "5 günlük ateş atakları ve bacak (kaval) ağrısı yapar",
       "kediden insana asıl yol pire ısırığı değil tırmıktır",
       "streptomisin ya da gentamisin (aminoglikozit); hafif olgularda (özellikle orofaringeal) doksisiklin ya da siprofloksasin",
       "tonsillit ya da farenjit sanılarak beta-laktam antibiyotik alırlar; yanıtsızlık tanıyı düşündürür")
f.yaz()
