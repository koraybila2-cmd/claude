import sys; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b01.txt")
# --- giris unsurlari
f.sil(3)                                  # @HEDEF (bu surumde yok)
f.sil(12); f.sil(15, 17)                  # kavram tablosu: hipotermi, NSAII, febril konvulsiyon, hileli ates (metinde satir ici tanimli)
f.degis(69, "Antipiretik (parasetamol, NSAİİ)", "Antipiretik (parasetamol ya da ibuprofen, naproksen gibi non-steroid antienflamatuvar ilaçlar, **NSAİİ**)")
# --- 1.1
D1 = "**ateş, sabahın erken saatlerinde ≥ 37,2 °C (99,0 °F) ya da günün herhangi bir saatinde ≥ 37,8 °C (100 °F) ölçülen ısıdır.**"
f.degis(27, D1, "~~" + D1 + "~~")
f.degis(27, 'Buna karşılık **38,3 °C (101 °F)** daha katı, "kesin klinik ateş" eşiğidir ve', '~~Buna karşılık **38,3 °C (101 °F)** daha katı, "kesin klinik ateş" eşiğidir~~ ve')
f.satir(29, '**Dikkat:** 2025-26 sunumu aynı sayıları ters yönden veriyordu: sabah ≤ 37,2 °C ve öğleden sonra ≤ 37,8 °C normalin üst sınırı, ≥ 38,3 °C klinik ateşti; bazı kaynaklar 38,0 °C kullanır. İki tanım çelişmez: 37,2 / 37,8 "ateş var mı?" sorusunu (duyarlı eşik), 38,3 ise "araştırılması gereken kesin ateş" sorusunu (özgül eşik) yanıtlar.')
# --- 1.1: BIL kutusundaki sari bilgiyi govdeye tasi
f.degis(21, "İkincisi, ateş vücudun ürettiği bir savunma mekanizmasıdır; bunun gerekçesi 1.6'da anlatılıyor.", "İkincisi, ateş ==organizmanın bilinçli ayarladığı bir savunma yanıtıdır==: pek çok mikrobun üreme hızı 37 °C'ye göre optimize olduğundan birkaç derecelik artış hem onları yavaşlatır hem bağışıklık hücrelerini hızlandırır (ayrıntısı 1.6'dadır).")
# --- 1.2
f.satir(50, "1. **Eksojen pirojen gelir.** Dışarıdan gelen ateş yapıcılar: ==Gram-negatif bakterilerin lipopolisakkariti (LPS, endotoksin)==, Gram-pozitiflerin peptidoglikan ve teikoik asidi, ekzotoksinler, virüsler, mantarlar, BCG gibi antijenler, bitki lektinleri, asbest-silika ve bazı ilaçlar. Bunlar ateşi **doğrudan** yapmaz; aracıyı uyarır.")
N1 = "İkincisi **nöral yol**: kana karışan pirojenle ilk karşılaşan hücreler karaciğerin makrofajları olan **Kupffer hücreleridir**; bunlar yerinde PGE₂ üretir ve bu sinyal **vagus sinirinin hepatik dalı** üzerinden beyne taşınır."
f.degis(53, N1, "~~" + N1 + "~~")
f.degis(54, "PGE₂ ateşin **anahtar, son ortak molekülüdür**.", "~~PGE₂ ateşin **anahtar, son ortak molekülüdür**.~~")
# --- 1.3
f.degis(82, "Bakteriyel enfeksiyonda belirgin yükselir", "~~Bakteriyel enfeksiyonda belirgin yükselir~~")
f.degis(91, "CRP inflamasyonun ilk saatlerinde yükselir ve tedaviyle günler içinde düşer.", "~~CRP inflamasyonun ilk saatlerinde yükselir ve tedaviyle günler içinde düşer.~~")
f.degis(91, "Bu birikim yavaş oluştuğu için ESR günlerde yükselir ve haftalarda düşer.", "Bu birikim yavaş oluştuğu için ~~ESR günlerde yükselir ve haftalarda düşer~~.")
# --- 1.4 (tablo madde listesini tekrarliyordu)
f.degis(100, "Fark 3-5 °C'ye çıkarsa **hektik (septik) ateş** denir.", "~~Fark 3-5 °C'ye çıkarsa **hektik (septik) ateş** denir.~~")
f.degis(103, "**subfebril ateş** (37-37,7 °C arası; tüberküloz, fokal enfeksiyonlar, bazı maligniteler)", "~~**subfebril ateş** (37-37,7 °C arası; tüberküloz, fokal enfeksiyonlar, bazı maligniteler)~~")
f.sil(107, 115)
# --- 1.5 (tablo iki paragrafi ve 1.9'u tekrarliyordu)
L5 = "**tifo (*S.* Typhi), tularemi, epidemik tifüs, Lejyoner hastalığı, leptospiroz, psittakoz, bruselloz, mikoplazma pnömonisi, kabakulak, sarı humma ve Q humması**"
f.degis(120, L5, "~~" + L5 + "~~")
f.sil(124, 129)
# --- 1.6
f.sil(140)                                # @BIL
f.degis(147, "**Hiperpireksi** ısının 41 °C'yi aşmasıdır;", "**Hiperpireksi** ~~ısının 41 °C'yi aşmasıdır~~;")
f.satir(177, "| Siroz, pankreatit, miyokard enfarktüsü | Karaciğer glukoz ve ısı üretimini sürdüremez, damarlar genişler (siroz, pankreatit) ya da kalp debisi düşer (enfarktüs)")
f.sil(178, 179)
# --- 1.7
f.satir(184, "**Öykü.** Ateşin başlangıcı ve şekli, enfeksiyonlu biriyle temas, ilaçlar, hastane yatışı, transfüzyon, cerrahi girişim, seyahat, hayvan ve böcek teması, çiğ süt ve süt ürünü tüketimi, alkol ve uyuşturucu kullanımı, aşı öyküsü, cinsel davranış ve kilo kaybı sorulur. Her sorunun bir amacı vardır:")
# --- 1.8
f.degis(206, "Kalp yetmezliği, solunum yetmezliği, nörolojik hastalığı ya da bozulmuş metabolik durumu olanlar ve pulmoner ya da kardiyopulmoner hastalığı olan yaşlılar:", "~~Kalp yetmezliği, solunum yetmezliği, nörolojik hastalığı ya da bozulmuş metabolik durumu olanlar ve pulmoner ya da kardiyopulmoner hastalığı olan yaşlılar~~:")
f.degis(207, "3-4 yaşından küçük ve febril konvülsiyon öyküsü olan çocuklar:", "~~3-4 yaşından küçük ve febril konvülsiyon öyküsü olan çocuklar~~:")
f.degis(208, "Toksik ensefalopati ya da deliryum:", "~~Toksik ensefalopati ya da deliryum~~:")
f.degis(209, "Gebeler:", "~~Gebeler~~:")
f.degis(210, "Ateş 40-41 °C'yi aştığında:", "~~Ateş 40-41 °C'yi aştığında~~:")
f.satir(212, "Sepsis ve septik şoktaki hastalar sunumda ~~normotermik düzeylerde tutulması gereken grup~~ olarak verilir; gerekçe, yüksek ateşin oksijen tüketimini ve kalbin yükünü artırmasıdır. Yoğun bakımda enfeksiyonlu ve ateşli hastalarla yapılan randomize çalışmalarda ateşi parasetamolle düşürmek ölüm oranını ya da yoğun bakımda kalış süresini değiştirmemiştir; bu yüzden normotermi, sağ kalımı artırdığı gösterilmiş bir uygulama değil, oksijen yükünü azaltan destekleyici bir önlemdir.")
f.degis(218, "Tedavi dozunda antipiretikler arasında en güvenilir olandır;", "~~Tedavi dozunda antipiretikler arasında en güvenilir olandır~~;")
f.degis(221, "Ateş tedavisi için kullanılmaz:", "~~Ateş tedavisi için kullanılmaz~~:")
f.degis(223, "Antidot **N-asetilsisteindir**: glutatyon öncüsüdür ve NAPQI'yi bağlar;", "~~Antidot **N-asetilsisteindir**~~: glutatyon öncüsüdür ve NAPQI'yi bağlar;")
f.degis(225, "kanama riski nedeniyle dang humması şüphesinde de NSAİİ ve aspirin kullanılmaz (Bölüm 9)", "~~kanama riski nedeniyle dang humması şüphesinde de NSAİİ ve aspirin kullanılmaz~~ (Bölüm 9)")
f.degis(227, "Bu yüzden çocuklarda ateş düşürmek için aspirin verilmez.", "~~Bu yüzden çocuklarda ateş düşürmek için aspirin verilmez.~~")
f.degis(229, "Hipertermide (set-noktası normal) tek etkili yöntem fiziksel soğutmadır:", "~~Hipertermide (set-noktası normal) tek etkili yöntem fiziksel soğutmadır~~:")
B1 = "**Basit** febril konvülsiyon jeneralizedir, 15 dakikadan kısa sürer ve 24 saat içinde tekrarlamaz; **kompleks** olan odaklı (fokal) başlar, 15 dakikadan uzun sürer ya da 24 saat içinde tekrar eder."
f.degis(232, B1, "~~" + B1 + "~~")
f.degis(232, "Ateş düşürücülerin sonraki febril nöbetleri önlediği gösterilememiştir;", "~~Ateş düşürücülerin sonraki febril nöbetleri önlediği gösterilememiştir~~;")
# --- ozet (ezber ozetine girer): 6 madde
f.sil(259, 266)
f.ekle(258, "- Ateş hastalık değil belirtidir; savunma yanıtıdır. Isı merkezi hipotalamustur; düzenlenen ısı aort kanına eşittir (en yakın ölçüm kulak zarı ve özofagus; oral −0,25, rektal +0,5, aksiller −0,9 °C). Ateş: sabah ≥ 37,2 / her saatte ≥ 37,8 °C; kesin klinik ateş ve NBA eşiği ≥ 38,3 °C.")
f.ekle(258, "- Yolak: eksojen pirojen (LPS…) → makrofaj → endojen pirojen (IL-1, IL-6, TNF, IFN) → OVLT/preoptik alan (ve Kupffer-vagus) → COX-2 → PGE₂ → set-noktası ↑. Yükselirken titreme ve soluk cilt, düşerken terleme. Her 1 °C: metabolizma %10, nabız 10-20/dk.")
f.ekle(258, "- Artan akut faz reaktanları: CRP, ferritin, hepsidin, prokalsitonin, haptoglobin, fibrinojen; azalan: albümin, transferrin, transtiretin. CRP saatlerde, ESR günlerde yükselir.")
f.ekle(258, "- Remittan hiç normale inmez; intermittan en az bir kez iner; kontinü dalga < 1 °C; undulan = bruselloz; dönek = Borrelia. Rölatif bradikardi: tifo, tularemi, bruselloz, Lejyoner, leptospiroz, psittakoz, Q humması, sarı humma, ilaç/santral ateş; rölatif taşikardi: difteri, klostridiyum.")
f.ekle(258, "- Hipertermide set-noktası normal, antipiretik etkisiz (fiziksel soğutma). Malign hipertermi: RYR1, en erken ETCO₂ ↑, dantrolen; nöroleptik malign sendrom: dopamin blokajı, kurşun boru rijiditesi; serotonin sendromu: klonus. Hipotermi ≤ 35 °C; adrenal yetmezlikte hiperpireksi yok.")
f.ekle(258, "- Parasetamol en güvenli (doz aşımı: NAPQI → karaciğer, antidot N-asetilsistein); NSAİİ mide-böbrek-kanama riski; aspirin çocukta Reye. Antipiretik gerekenler: kalp-akciğer hastası yaşlı, febril konvülsiyon öyküsü, deliryum, gebe, > 40-41 °C. Antipiretik febril konvülsiyonu önlemez.")
# --- yeni sorular: 11 -> 5
for a in (280, 320, 330, 350, 360, 370):
    f.sil(a, a + 9)
f.yaz()
