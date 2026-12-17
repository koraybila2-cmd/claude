import sys; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b11.txt")
f.sil(3); f.sil(5); f.sil(8, 9); f.sil(11); f.sil(13); f.sil(17, 18); f.sil(21, 22)
# ---- 11.1
f.sil(33); f.sil(46); f.sil(51, 53)
f.satir(55, "**Suriye iç savaşı neden hastalığı artırdı?** Suriye'nin kuzeyi savaştan önce de *L. tropica* için endemiktir; yerinden edilenler kalabalık, derme çatma barınaklarda (kerpiç duvar çatlakları tatarcık için üreme ve dinlenme yeridir) yaşar, sağlık hizmeti ve vektör kontrolü çöker, göçmenler parazitle birlikte Türkiye'ye gelir (tatarcık Türkiye'de zaten vardır) ve olgular Güneydoğu'da yoğunlaşıp göçmenlerin yerleştiği başka illere yayılır; sağlık hizmetine ulaşamama lezyonun geç tedavisine ve yüzde kalıcı iz kalmasına yol açar.")
f.sil(56, 60); f.sil(71)
# ---- 11.2
f.sil(76); f.sil(80)
f.satir(93, "**Parazit sineğin içinde nasıl bulaştırıcı hâle gelir?** Tatarcık amastigotlu makrofajları emince parazit sineğin orta bağırsağında promastigota dönüşür ve kanı saran ince zarın (peritrofik matriks) içinde çoğalır; kan sindirilip zar çözülünce parazit atılmamak için bağırsak duvarına tutunur, bölünmeyi sürdürerek ileri doğru (yemek borusu ve hortum yönünde) ilerler ve en sonda bölünmeyen, kısa gövdeli, uzun kamçılı, insan serumundaki bağışıklık proteinlerine dirençli **metasiklik promastigotlar** oluşur; bunlar hortumun kapakçığını tıkar.")
f.sil(94, 97)
# ---- 11.3
f.sil(127); f.sil(129); f.sil(150); f.sil(152)
# ---- 11.4
f.sil(189); f.sil(191); f.sil(193); f.sil(203)
# ---- 11.5
f.sil(206); f.sil(213); f.sil(225, 235); f.sil(237); f.sil(244); f.sil(247)
# ---- 11.6
f.sil(250); f.sil(262); f.sil(265, 275); f.sil(286)
f.degis(264, "Emetin kullanılmaz.", "==Emetin layşmanyazda kullanılmaz.==") if False else None
# ---- 11.7
f.sil(291); f.sil(303); f.sil(306, 318)
# ---- 11.8
f.sil(335); f.sil(347)
# ---- 11.9 - 11.10
f.sil(356, 357); f.sil(381)
f.sil(397, 405); f.sil(408, 419)
# ---- 11.11 - 11.12
f.sil(422); f.sil(460)
f.sil(463); f.sil(473, 482); f.sil(484); f.sil(488); f.sil(491, 501)
# ---- 11.13 - 11.16
f.sil(532); f.sil(551); f.sil(557); f.sil(560); f.sil(570, 571); f.sil(610, 622)
# ---- 11.17
f.sil(639, 646)
# ---- turuncu (gorunen satir parcalari)
f.turs("Kentsel (antroponotik) döngünün başlıca vektörüdür",
       "Lezyon aylar içinde kendiliğinden iyileşir", "Skar kenarından yıllarca nüks eder", "Çok sayıda nodül; iyileşmez",
       "Kala-azar tedavisinden sonra deride makül ve nodüller",
       "Parazitli makrofajlardan salınan TNF-α, IL-1 gibi pirojen sitokinler",
       "miltefosin kontrendikedir; lipozomal amfoterisin B tercih edilir",
       "Kanda dolaşan bulaştırıcı form", "Belirgin (Winterbottom)", "Haftalar-6 ay",
       "iç sıcaklık yaklaşık 67 °C", "Yeni enfeksiyon olasılığı", "Enfeksiyon son 3-4 ayda olmamıştır",
       "Hindistan alt kıtası, Doğu Afrika", "Etiyopya ve Kenya yaylaları", "Giemsa'lı yaymada makrofaj içinde görülür (LD cismi)",
       "Tatarcıkta ve besiyerinde", "Yuvarlak-oval (2-5 mikrometre); serbest kamçı yok",
       "Dev dalak", "Armadillo, oposum, köpek, kemirici (zoonoz)", "Hücre içi amastigot (kalp, düz kas, sinir dokusu) ve kanda tripomastigot",
       "Her zaman hücre dışı: kan, lenf, beyin-omurilik sıvısı", "Çıkarılan kene", "Önce lenf ve kan, sonra santral sinir sistemi",
       "Kedi (son konak)", "Beyin, kas, göz, fetüs", "Primetamin + sulfadiazin + folinik asit, uzun süre (yaklaşık bir yıl)",
       "Enfeksiyondan yaklaşık bir hafta sonra yükselir", "Kadın duyarlıdır (hiç enfekte olmamıştır)")
# ---- kaybolan sari bilgiler metne tasindi
f.degis(258, "layşmanyazda **ağızdan** verilen ilk ilaçtır", "layşmanyazda ==**ağızdan** verilen ilk ilaçtır==")
f.degis(264, "layşmanyazda yeri yoktur", "==layşmanyazda yeri yoktur==")
f.degis(436, "kopyalanarak kılıf değiştirilebilir", "kopyalanarak ==kılıf değiştirilebilir (VSG kılıfı değişir)==")
f.degis(434, "yaklaşık on milyon VSG (değişken yüzey glikoproteini) molekülünden oluşan yoğun bir kılıfla kaplar", "yaklaşık on milyon ==VSG (değişken yüzey glikoproteini)== molekülünden oluşan yoğun bir kılıfla kaplar ve ==bu kılıfı değiştirir (antijenik değişim)==" ) if False else None
f.degis(434, "kılıf altındaki", "kılıf altındaki") if False else None
f.degis(442, "**uyku-uyanıklık döngüsünün bozulması**dır", "==**uyku-uyanıklık döngüsünün bozulması**==dır")
f.degis(518, "**bradizoite** dönüşür ve beyin, kalp ve iskelet kası ile retinada **doku kisti** kurar", "==**bradizoite** dönüşür ve beyin, kalp ve iskelet kası ile retinada **doku kisti** kurar==")
f.yeni_sorular(["Kutanöz lezyondan örnek", "Evre 2 uyku hastalığında ilaç", "Gebelikte toksoplazma serolojisi", "AIDS'te beyin lezyonu", "Folinik asit"])
f.yaz()
