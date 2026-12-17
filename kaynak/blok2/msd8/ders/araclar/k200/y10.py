import sys, re; sys.path.insert(0, "/tmp/claude-0/s/408795241406/scratchpad/k200/yama")
from yama import *
f = Dosya("b10.txt")
f.sil(3)
f.sil(22)
f.sil(98); f.sil(263); f.sil(132); f.sil(232)
f.degis(48, "@DIKKAT Eliminasyon ile eradikasyon aynı şey değildir | ", "")
f.degis(205, "@DIKKAT Klorokin, primakin ve artemisinin: en çok karışan üçlü | ", "**En çok karışan üçlü: klorokin, primakin, artemisinin.** ")
f.sil(265, 276)
f.sil(164, 173)
f.degis(120, "Tersiyana (vivax, ovale) ve kuartana (malariae) bu ritmi gösterir; falciparum'da ritim çoğu zaman düzensizdir", "Eritrositik şizogoni her türde sabit bir sürede biter; ilk günlerde farklı kuşaklar birbirinden bağımsız olduğundan ateş düzensiz olabilir, birkaç döngü sonra parazitler senkronize olup aynı saatte eritrositi patlatır ve periyodik nöbet doğar. Ateşin aralığı bu nedenle parazitin \"iç saatini\" ele verir: ==48 saatte bir (tersiyana) vivax ve ovale; 72 saatte bir (kuartana) malariae==; falciparum'da ritim çoğu zaman ==düzensiz==dir")
f.yeni_sorular(["Duffy antijeni", "Kuartana nefropatisi", "Primakin öncesi", "Hızlı antijen testi", "Babesia ve sıtma"])
f.turs("Parazit kanda olduğu için kan nakli, organ nakli ve ortak enjektör kullanımıyla ve gebelikte anneden bebeğe (konjenital) da geçebilir; bu yollarda karaciğer evresi yoktur, yani hipnozoit oluşmaz ve nüks beklenmez",
       "falciparum 9-14 gün, vivax 12-17 gün (bazı suşlarda aylar), ovale 16-18 gün, malariae 18-40 gün",
       "(1) *soğuk evre*: şiddetli titreme, 15-60 dakika; vücut ısı ayar noktası yükseldiği için hasta üşür; (2) *sıcak evre*: 39-41 °C ateş, baş ağrısı, bulantı, 2-6 saat; (3) *terleme evresi*: ateş düşer, bol terleme ve yorgunluk",
       "vivax'ta dalak rüptürü nadir ama bilinen bir komplikasyondur",
       "*P. malariae*'de ateş 72 saatte bir gelir, parazitemi düşüktür; kronik enfeksiyon yıllarca sürebilir",
       "kuartana nefropatisi (çocuklarda immün kompleks glomerülonefriti ve nefrotik sendrom)",
       "parazit plasentada yapışıp birikir; düşük, ölü doğum, prematürite, düşük doğum ağırlığı, ağır maternal anemi ve konjenital sıtma görülebilir",
       "sürekli sıtmaya maruz kalan bazı kişilerde IgM düzeyi çok yükselir, dev dalak ve anemi gelişir, antimalaryal tedaviyle gerileyebilir",
       "Eritrositler boyama sırasında lize olduğu için aynı alanda çok daha fazla kan taranır",
       "HRP2 tedaviden sonra haftalarca pozitif kalabilir (tedavi yanıtını izlemek için uygun değildir)",
       "bazı bölgelerde HRP2 geni silinmiş falciparum suşları yanlış negatif verir",
       "kulak çınlaması, baş ağrısı, bulantı, görme bulanıklığı, flushing; hızlı IV verildiğinde hipotansiyon ve QT uzaması eklenir",
       "Coartem oral bir ACT'dir: yutamayan ya da bilinci kapalı hastada verilemez ve emilimi yağlı yemeğe bağlıdır",
       "klorokin kanı temizler ama hipnozoit kalır, aylar sonra yeniden kana merozoit salınır",
       "apikoplast üzerinden yardımcı etki gösteren doksisiklin (ya da tetrasiklin) ve klindamisin kinine eklenir",
       "(A) riski bil, yani gidilecek bölgenin sıtma durumunu ve klorokin direncini öğren; (B) ısırığı önle; (C) uygun kemoprofilaksi al; (D) dönüşte ateş olursa hemen tanı ara",
       "alacakaranlıktan şafağa dışarıda kalmamak",
       "karaciğerde yeni giren parazitleri öldüren ilaçlar (atovakuon-proguanil, primakin) bölgeden ayrıldıktan kısa süre sonra kesilebilir",
       "yalnızca kan şizontosidi olanlar (klorokin, meflokin, doksisiklin) ise dönüşte karaciğerden çıkacak son merozoitleri yakalamak için 4 hafta sürdürülür",
       "Sulfadoksin-primetamin, endemik Afrika'da gebelere gebeliğin ikinci ve üçüncü trimestrinde aralıklı koruyucu tedavi (IPTp) olarak verilir",
       "Sıtma bildirimi zorunlu bir hastalıktır",
       "insana *Ixodes* türü kenenin nimfi ısırarak sporozoit verir",
       "bir kene ısırığı birden fazla hastalığı birlikte bulaştırabilir (koenfeksiyon)",
       "dalak, parazitli eritrositleri süzüp temizleyen organdır; yoksa parazit sınırsız çoğalır")
f.yaz()
