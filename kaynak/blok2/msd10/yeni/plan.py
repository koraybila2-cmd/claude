# -*- coding: utf-8 -*-
# MSD-10 konu plani: bolum/alt baslik adlari, her basligin soru kumeleri (ayni bilgiyi soran sorular
# tek kumedir; kumeler sorular tek tek okunarak elle kuruldu) ve sunum kapsami.
# Kullanim: cd msd10 && python3 -I yeni/plan.py
#   -> yeni/atama.json, ders/harita.txt, ders/sunum_harita.txt, ders/plan.json yazar ve kapsami denetler
import json, collections, os

d = {f"{q['yil']}-{q['no']}": q for q in json.load(open("yeni/sorular.json", encoding="utf-8"))}
DISARIDA = {"2023-24-39"}            # dosyada "Soru yok" yazan bos kayit
SIRA = ["2026", "2024-25", "2023-24", "2022-23", "2021", "2019", "2021-22"]

BOLUM = {
 1: "Deri muayenesi ve elementer lezyonlar",
 2: "Cinsel yolla bulaşan enfeksiyonlara genel yaklaşım",
 3: "Üretrit, servisit ve pelvik inflamatuvar hastalık",
 4: "Vajinal flora ve vajinitler",
 5: "Genital ülserler ve papüller",
 6: "Sifiliz: etken, evreler ve tedavi",
 7: "Sifilizin laboratuvar tanısı",
 8: "HIV: yapı, genom ve replikasyon",
 9: "HIV immünopatogenezi",
 10: "HIV enfeksiyonu ve AIDS: epidemiyoloji, bulaş ve klinik",
 11: "HIV enfeksiyonunun laboratuvar tanısı",
 12: "Candida ve kandidoz",
 13: "Antifungal ilaçlar",
 14: "Tetrasiklinler ve makrolidler",
 15: "Etik ilkelerin çatışması ve dört kutu yöntemi",
}
PROPED, CYBE, SIFK, SIFT, REPL, IMMU, AIDS, LAB, KAND, TETM, ANTF, BIRB, ETIK = (
    "Dermatoloji propedötik", "CYBE'ye genel yaklaşım", "Sifiliz", "Sifiliz tanı testleri",
    "HIV viral özellikler ve replikasyon", "HIV immünopatogenez", "AIDS", "HIV laboratuvar tanı",
    "Kandidalar", "Tetrasiklinler ve makrolidler", "Antifungal ilaçlar",
    "Birinci basamakta CYBH", "Etik ilkeler, etik sorunlar")

# sid, baslik, [[kume uyeleri], ...], sunum durumu, sunum etiketi
P = [
 # ---------------------------------------------------------------- 1
 ("1.1", "Derinin yapısı: lezyon hangi katmanda?", [], "yok", "Katmanlar sunumda ayrıca anlatılmıyor"),
 ("1.2", "Dermatolojik öykü", [["2026-3"]], "var", PROPED),
 ("1.3", "Deri muayenesi: bakmak, bastırmak, dokunmak",
  [["2026-1", "2024-25-5"], ["2026-4"], ["2024-25-3"]], "var", PROPED),
 ("1.4", "Elementer lezyon: primer ve sekonder", [["2026-2"]], "var", PROPED),
 ("1.5", "Renk değişiklikleri: makül, yama, eritem, purpura, pigment",
  [["2026-6", "2023-24-1"], ["2024-25-6"], ["2022-23-7"], ["2019-17"], ["2022-23-9", "2019-13"], ["2021-22-4"]], "var", PROPED),
 ("1.6", "Kabarık solid lezyonlar: papül, plak, ürtika, nodül, kist",
  [["2024-25-4", "2023-24-4"], ["2023-24-6"]], "var", PROPED),
 ("1.7", "İçi dolu lezyonlar: vezikül, bül, püstül",
  [["2024-25-1"], ["2024-25-2"], ["2023-24-3"]], "var", PROPED),
 ("1.8", "Doku kaybı: erozyon, ülser, ekskoriasyon, ragat, fissür",
  [["2023-24-5"], ["2022-23-12"]], "var", PROPED),
 ("1.9", "İncelme, sertleşme ve iz: atrofi, skleroz, skar, likenifikasyon",
  [["2026-5", "2023-24-2", "2019-19", "2021-10", "2021-22-3"], ["2019-14"]], "var", PROPED),
 ("1.10", "Yüzeyde biriken madde: skuam ve krut", [["2019-18", "2021-22-2"]], "var", PROPED),
 ("1.11", "Lezyonların şekli, dizilimi ve dağılımı",
  [["2022-23-6"], ["2022-23-10", "2019-20"], ["2021-28"]], "var", PROPED),
 # ---------------------------------------------------------------- 2
 ("2.1", "Tanım, etkenler ve bulaş yolları", [], "var", f"{CYBE}; {BIRB}"),
 ("2.2", "Sıklık, risk grupları ve bulaşı artıran etkenler", [], "var", f"{BIRB}; {CYBE}"),
 ("2.3", "Tedavi edilmezse: komplikasyonlar", [], "var", f"{BIRB}; {CYBE}"),
 ("2.4", "Başvuruda yaklaşım: öykü, muayene, sendromik sınıflama", [], "var", f"{CYBE}; {BIRB}"),
 ("2.5", "Danışmanlık ve güvenli cinsellik", [], "var", BIRB),
 ("2.6", "Korunma: kondom, eş tedavisi, aşı, tarama, sürveyans", [], "var", BIRB),
 ("2.7", "Türkiye'de durum: tarihçe, bildirim ve kurumlar", [], "var", BIRB),
 # ---------------------------------------------------------------- 3
 ("3.1", "Üretrit: gonokoksik ve nongonokoksik ayrımı",
  [["2026-48", "2023-24-40"]], "var", CYBE),
 ("3.2", "Neisseria gonorrhoeae: yapı ve virülans",
  [["2024-25-50", "2022-23-88"], ["2019-47", "2021-22-31"], ["2023-24-47"]], "kismen", "Etken adı var; yapı ve virülans yok"),
 ("3.3", "Gonore kliniği",
  [["2026-11", "2024-25-11", "2023-24-13", "2019-21", "2021-19", "2021-22-7"], ["2023-24-12", "2022-23-17"], ["2019-24"]], "var", CYBE),
 ("3.4", "Gonore tanısı",
  [["2022-23-94", "2021-22-30"], ["2019-34", "2021-18"], ["2024-25-42"]], "kismen", "Gram boyama ve kültür var; duyarlılık, oksidaz-glukoz yok"),
 ("3.5", "Gonore tedavisi ve eşin tedavisi", [], "kismen", "İkili tedavi ilkesi ve eş tedavisi var; ilaç ve doz yok"),
 ("3.6", "Chlamydia trachomatis: yapı ve yaşam döngüsü",
  [["2022-23-96", "2021-22-25"], ["2023-24-48"], ["2021-24"], ["2026-49"], ["2024-25-45"], ["2019-39", "2021-16"]], "yok", "Klamidya mikrobiyolojisi sunumlarda yok"),
 ("3.7", "Klamidya enfeksiyonu: klinik, tanı ve tedavi",
  [["2026-43", "2019-44"]], "kismen", "Klinik kısaca var; tanı yöntemleri ve ilaç şeması yok"),
 ("3.8", "Mycoplasma ve Ureaplasma",
  [["2026-42", "2019-49", "2021-47", "2021-22-23"], ["2022-23-85"]], "kismen", "Yalnız etken olarak anılıyor"),
 ("3.9", "Pelvik inflamatuvar hastalık", [["2021-17"]], "var", f"{CYBE}; {BIRB}"),
 # ---------------------------------------------------------------- 4
 ("4.1", "Vajinanın normal florası ve pH",
  [["2024-25-41", "2022-23-90", "2023-24-44", "2021-22-22"]], "yok", "Flora sunumlarda yok"),
 ("4.2", "Bakteriyel vajinoz",
  [["2026-44", "2024-25-46", "2022-23-86"], ["2023-24-50"], ["2021-36", "2021-22-27"], ["2019-37"]], "kismen", "Yalnız etken adları var; tanı ve tedavi yok"),
 ("4.3", "Trikomoniyaz", [], "kismen", "Yalnız adı geçiyor"),
 ("4.4", "Kandida vajiniti", [["2026-38"]], "var", f"{CYBE}; {KAND}"),
 ("4.5", "Akıntılı hastada ayırım", [], "kismen", "Yalnız yakınmalar var; ayırım yok"),
 # ---------------------------------------------------------------- 5
 ("5.1", "Genital ülsere yaklaşım",
  [["2023-24-42", "2019-41", "2021-23", "2021-22-24"]], "var", CYBE),
 ("5.2", "Genital herpes", [["2026-10"]], "var", CYBE),
 ("5.3", "Şankroid",
  [["2024-25-12", "2023-24-10", "2022-23-15", "2019-22", "2021-49", "2021-22-6"], ["2026-50"],
   ["2024-25-47", "2022-23-87"], ["2023-24-49"]], "kismen", "Klinik var; mikrobiyoloji yok"),
 ("5.4", "Lenfogranüloma venereum",
  [["2026-13", "2024-25-10", "2023-24-11", "2022-23-16"]], "var", CYBE),
 ("5.5", "Granüloma inguinale (donovanoz)",
  [["2021-29", "2021-22-8"], ["2024-25-49", "2019-46"]], "var", CYBE),
 ("5.6", "HPV ve anogenital siğil", [["2021-22-33"]], "var", f"{CYBE}; {BIRB}"),
 ("5.7", "Molluskum kontagiozum", [["2023-24-41"], ["2021-22-32"]], "kismen", "Genel yaklaşımın son slaytında kısaca var; mikrobiyoloji yok"),
 ("5.8", "Beş ülseri ayırt etmek", [], "var", CYBE),
 # ---------------------------------------------------------------- 6
 ("6.1", "Treponema pallidum",
  [["2026-47"], ["2024-25-48"], ["2023-24-46"], ["2022-23-91"], ["2019-42", "2021-22-26"],
   ["2019-45", "2021-44", "2021-22-28"]], "var", SIFT),
 ("6.2", "Bulaş, yayılım ve evrelerin mantığı", [["2021-37"]], "var", f"{SIFK}; {SIFT}"),
 ("6.3", "Primer sifiliz: şankr",
  [["2026-7", "2024-25-7", "2022-23-5", "2021-8"], ["2022-23-14"]], "var", SIFK),
 ("6.4", "Sekonder sifiliz",
  [["2026-12", "2024-25-13", "2019-23", "2021-2", "2021-22-5"], ["2026-8", "2024-25-8", "2023-24-7"],
   ["2026-9", "2023-24-9"], ["2022-23-8"], ["2021-22-1"], ["2022-23-13", "2019-16"], ["2021-27"],
   ["2021-38"], ["2021-48"]], "var", SIFK),
 ("6.5", "Latent sifiliz", [], "var", SIFK),
 ("6.6", "Geç (tersiyer) sifiliz",
  [["2023-24-8"], ["2022-23-11", "2021-9"], ["2019-15"]], "var", SIFK),
 ("6.7", "Konjenital sifiliz", [["2024-25-9"], ["2019-12", "2021-42"]], "var", SIFK),
 ("6.8", "Tedavi ve izlem", [], "var", CYBE),
 # ---------------------------------------------------------------- 7
 ("7.1", "Etkeni doğrudan göstermek",
  [["2026-45", "2022-23-92", "2021-25"], ["2024-25-43", "2023-24-45", "2022-23-93", "2021-20"]], "var", SIFT),
 ("7.2", "Nontreponemal testler: VDRL ve RPR",
  [["2026-46", "2024-25-44"], ["2021-46", "2021-22-34"], ["2022-23-95"], ["2026-39"]], "var", SIFT),
 ("7.3", "Treponemal testler: FTA-ABS, TPHA, TPPA, EIA",
  [["2024-25-38"], ["2024-25-39"]], "var", SIFT),
 ("7.4", "İki testi birlikte okumak",
  [["2026-40", "2022-23-89", "2019-48", "2021-30"], ["2021-22-29"], ["2019-43"]], "var", SIFT),
 ("7.5", "Geleneksel ve ters algoritma",
  [["2022-23-84", "2019-50", "2021-22"], ["2023-24-38"]], "var", SIFT),
 ("7.6", "Gebelik, konjenital sifiliz ve nörosifiliz",
  [["2026-41", "2024-25-40"], ["2023-24-43"]], "var", SIFT),
 # ---------------------------------------------------------------- 8
 ("8.1", "HIV: aile, tipler ve virion yapısı",
  [["2019-38"]], "var", f"{REPL}; {AIDS}"),
 ("8.2", "Genom: dokuz gen ve ürünleri",
  [["2026-35", "2022-23-67", "2019-36"], ["2021-14", "2021-15"], ["2026-36"], ["2024-25-36", "2021-13"],
   ["2021-22-16"], ["2024-25-35"], ["2019-40"]], "var", REPL),
 ("8.3", "Tutunma, koreseptör ve giriş",
  [["2026-34", "2024-25-32"], ["2023-24-36", "2021-22-21"]], "var", f"{REPL}; {AIDS}"),
 ("8.4", "Ters transkripsiyon, çekirdeğe giriş ve integrasyon",
  [["2024-25-33"], ["2021-12"], ["2023-24-33"]], "var", REPL),
 ("8.5", "Transkripsiyon, toplanma, tomurcuklanma ve olgunlaşma",
  [["2022-23-62"]], "var", REPL),
 ("8.6", "Konağın kısıtlama faktörleri ve virüsün yanıtı",
  [["2026-37"], ["2022-23-64", "2019-32"], ["2023-24-32", "2021-22-17"],
   ["2023-24-35", "2022-23-66", "2021-21", "2021-22-19"]], "var", REPL),
 # ---------------------------------------------------------------- 9
 ("9.1", "İlk günler: mukozadan lenf düğümüne ve bağırsağa", [["2019-33"]], "var", f"{IMMU}; {AIDS}"),
 ("9.2", "Doğuştan bağışıklık ve iki yüzlü interferon",
  [["2024-25-37"], ["2022-23-63"]], "var", IMMU),
 ("9.3", "CD4+ T hücreleri neden azalır?", [["2021-11"]], "var", IMMU),
 ("9.4", "Sitotoksik T hücresi ve virüsün kaçışı", [["2026-33", "2019-35"]], "var", IMMU),
 ("9.5", "Antikor yanıtı ve B hücresi", [["2023-24-37"], ["2021-22-20"]], "var", IMMU),
 ("9.6", "Kalıcılık, kronik aktivasyon ve hastalığın seyri", [], "var", f"{IMMU}; {AIDS}"),
 # ---------------------------------------------------------------- 10
 ("10.1", "Tarihçe, köken ve epidemiyoloji", [["2022-23-25"]], "var", AIDS),
 ("10.2", "Bulaş yolları ve bulaşı belirleyen etkenler",
  [["2026-14", "2024-25-15", "2023-24-15", "2021-43"], ["2026-16", "2021-22-11"]], "var", AIDS),
 ("10.3", "Akut retroviral sendrom", [["2019-27", "2021-39", "2021-22-10"], ["2022-23-20"]], "var", AIDS),
 ("10.4", "Kronik dönem, evreleme ve ilerleme", [], "var", AIDS),
 ("10.5", "AIDS tanımlayıcı hastalıklar",
  [["2026-15", "2024-25-14", "2023-24-16", "2022-23-21", "2019-25", "2021-26", "2021-22-9"]], "var", AIDS),
 ("10.6", "CD4 düştükçe: fırsatçı enfeksiyonlar ve sistem tutulumları", [], "var", AIDS),
 ("10.7", "Kime HIV testi yapılır?", [["2024-25-16", "2019-26"]], "var", AIDS),
 ("10.8", "Tedavi ve korunma", [], "kismen", "İlaç sınıfları var; PrEP, PEP ayrıntısı yok"),
 # ---------------------------------------------------------------- 11
 ("11.1", "Belirteçler hangi sırayla ortaya çıkar?", [["2023-24-14"]], "var", f"{LAB}; {AIDS}"),
 ("11.2", "Tarama testleri ve kuşaklar", [], "var", LAB),
 ("11.3", "Doğrulama ve tanı algoritması",
  [["2026-32", "2024-25-34", "2023-24-34", "2022-23-65"]], "var", f"{LAB}; {AIDS}"),
 ("11.4", "Gebe, yenidoğan ve 18 aydan küçük bebek", [["2021-22-18"]], "var", f"{LAB}; {AIDS}"),
 ("11.5", "Tanıdan sonra: izlem testleri", [], "var", LAB),
 # ---------------------------------------------------------------- 12
 ("12.1", "Mantar hücresi ve Candida cinsi", [], "var", KAND),
 ("12.2", "Morfoloji: tomurcuk, yalancı hif, gerçek hif", [["2021-22-14"]], "var", KAND),
 ("12.3", "Virülans faktörleri", [["2024-25-29", "2023-24-30", "2021-4", "2021-22-13"]], "var", KAND),
 ("12.4", "Konak savunması ve kana geçiş yolları", [], "var", KAND),
 ("12.5", "Yüzeyel kandidoz", [["2021-22-15"]], "var", KAND),
 ("12.6", "Kronik mukokutanöz kandidiyazis",
  [["2026-28", "2023-24-28", "2022-23-61", "2019-30", "2021-3"]], "var", KAND),
 ("12.7", "Derin ve sistemik kandidoz", [], "var", KAND),
 ("12.8", "Türler: aynı cinsin farklı davranışları",
  [["2026-30", "2023-24-31", "2022-23-55", "2021-22-12"], ["2026-31", "2024-25-28", "2022-23-52"],
   ["2019-29", "2021-1"], ["2019-28"]], "var", KAND),
 ("12.9", "Candida auris",
  [["2026-29", "2024-25-31", "2023-24-29", "2022-23-60", "2019-31", "2021-50"]], "var", KAND),
 ("12.10", "Laboratuvar tanısı", [], "var", KAND),
 # ---------------------------------------------------------------- 13
 ("13.1", "Mantar enfeksiyonları ve ilacın hedefi", [], "var", ANTF),
 ("13.2", "Mikotoksinler", [["2024-25-19"]], "var", ANTF),
 ("13.3", "Polienler: amfoterisin B ve nistatin", [["2024-25-27"], ["2019-3"]], "var", ANTF),
 ("13.4", "Flusitozin", [["2026-24", "2024-25-23"], ["2023-24-19"]], "var", ANTF),
 ("13.5", "Azoller: ortak özellikler", [], "var", ANTF),
 ("13.6", "Azoller: tek tek ilaçlar",
  [["2026-25", "2024-25-25"], ["2023-24-17"], ["2023-24-20"], ["2019-4", "2021-41"], ["2021-45"], ["2019-7"]], "var", ANTF),
 ("13.7", "Ekinokandinler", [["2019-5"]], "var", ANTF),
 ("13.8", "Griseofulvin ve terbinafin", [["2023-24-18"], ["2021-40"]], "var", ANTF),
 ("13.9", "Topikal ilaçlar ve tırnak mantarı", [], "var", ANTF),
 ("13.10", "Beyne ulaşan antifungal: BOS ve kan-beyin bariyeri",
  [["2022-23-32"], ["2022-23-48"]], "kismen", "İlaçların BOS geçişi var; bariyerin yapısı yok"),
 ("13.11", "Hangi hastada hangi ilaç?",
  [["2026-26"], ["2026-27"], ["2022-23-30"], ["2022-23-31"], ["2022-23-33"], ["2022-23-45"], ["2021-35"]], "var", ANTF),
 # ---------------------------------------------------------------- 14
 ("14.1", "Ribozomu hedeflemek", [], "var", TETM),
 ("14.2", "Tetrasiklinler: üyeler ve etki mekanizması",
  [["2026-21", "2024-25-21", "2019-6"], ["2023-24-24"]], "var", TETM),
 ("14.3", "Tetrasiklin direnci ve tigesiklin", [["2026-20"], ["2019-10"]], "var", TETM),
 ("14.4", "Tetrasiklinlerin farmakokinetiği", [["2026-22"], ["2021-5"]], "var", TETM),
 ("14.5", "Tetrasiklinlerin kullanım alanları",
  [["2024-25-17"], ["2024-25-24"], ["2022-23-27"], ["2022-23-29"], ["2022-23-47"], ["2019-8"]], "var", TETM),
 ("14.6", "Tetrasiklinlerin yan etkileri, gebelik ve çocuk",
  [["2023-24-22", "2021-31"], ["2023-24-25"], ["2021-6"]], "var", TETM),
 ("14.7", "Makrolidler: üyeler, etki mekanizması ve direnç",
  [["2026-23"], ["2026-17"]], "var", TETM),
 ("14.8", "Makrolidlerin farmakokinetiği", [["2023-24-23"], ["2019-9"], ["2022-23-38"]], "var", TETM),
 ("14.9", "Makrolidlerin kullanım alanları",
  [["2026-18"], ["2024-25-22"], ["2019-2"], ["2022-23-26"], ["2022-23-28"], ["2022-23-43", "2021-32"],
   ["2023-24-21"], ["2021-33"], ["2024-25-18"]], "var", TETM),
 ("14.10", "Makrolidlerin yan etkileri ve etkileşimleri",
  [["2019-1"], ["2024-25-20"], ["2023-24-27"]], "var", TETM),
 ("14.11", "Spiramisin ve diritromisin", [["2023-24-26", "2021-7"], ["2024-25-26"]], "var", TETM),
 ("14.12", "Ketolidler: telitromisin", [["2026-19", "2019-11", "2021-34"]], "var", TETM),
 # ---------------------------------------------------------------- 15
 ("15.1", "Etik, ahlak ve ilke", [], "var", ETIK),
 ("15.2", "Dört temel ilke", [], "var", ETIK),
 ("15.3", "Dört ilkeden türeyen kurallar", [], "var", ETIK),
 ("15.4", "Etik sorun, etik ikilem ve ilke çatışması", [], "var", ETIK),
 ("15.5", "Dört kutu yöntemi", [], "var", ETIK),
 ("15.6", "Olgu: yaşam uzatıcı tedavi istemeyen hasta", [], "var", ETIK),
]

def puan(k):
    """Kumenin temsilcisi: once bes sikki tam olan soru, sonra yeni -> eski sinav."""
    q = d[k]
    tam = len(q["sik"]) == 5 and all(t.strip() for h, t in q["sik"]) and bool(q["cevap"])
    return (0 if tam else 1, SIRA.index(q["yil"]), int(q["no"]))

def main():
    os.makedirs("ders", exist_ok=True)
    sorun, harita, atama = [], [], []
    gor = collections.Counter()
    for sid, bas, kumeler, dur, et in P:
        ks = []
        for uye in kumeler:
            for u in uye:
                if u not in d: sorun.append(f"{sid}: bilinmeyen soru {u}")
                gor[u] += 1
            uye = sorted((u for u in uye if u in d), key=puan)
            yillar = collections.Counter(d[u]["yil"] for u in uye)
            if max(yillar.values()) > 1 and uye[0] not in AYNI_SINAV:
                sorun.append(f"{sid}: {uye[0]} kumesinde ayni sinavdan iki soru {uye}")
            atama.append({"sorular": uye}); ks.append(uye[0])
        harita.append(f"{sid}: {' '.join(ks)}")
    for k in d:
        if k in DISARIDA: continue
        if gor[k] == 0: sorun.append(f"atanmamis soru: {k}  {' '.join(d[k]['kok'])[:70]}")
        if gor[k] > 1: sorun.append(f"birden cok kumede: {k}")
    json.dump(atama, open("yeni/atama.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    open("ders/harita.txt", "w", encoding="utf-8").write(
        "# sid: kume anahtarlari (yeni/plan.py uretir; elle degistirme)\n" + "\n".join(harita) + "\n")
    open("ders/sunum_harita.txt", "w", encoding="utf-8").write(
        "# sid | durum (var/kismen/yok/okunamadi) | etiket   (yeni/plan.py uretir)\n" +
        "\n".join(f"{sid} | {dur} | {et}" for sid, bas, uy, dur, et in P) + "\n")
    json.dump({"bolum": BOLUM, "baslik": {sid: bas for sid, bas, *_ in P}},
              open("ders/plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = collections.Counter()
    for sid, bas, uy, *_ in P: n[int(sid.split(".")[0])] += sum(len(u) for u in uy)
    print("bolum basina soru:", dict(n), "| toplam", sum(n.values()), "| kume", len(atama))
    print("SORUN", len(sorun)); [print(" ", s) for s in sorun]

# ayni sinavda ayni bilgiyi iki kez soran (elle dogrulanmis) kumeler
AYNI_SINAV = {"2021-14"}

if __name__ == "__main__":
    main()
