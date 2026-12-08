# -*- coding: utf-8 -*-
# Her kumeyi (anahtar = kumenin ilk sorusu) tek bir bolum.alt-basliga (sid) atar.
# Once anahtar kelime kurallari, sonra elle duzeltme (OVR) uygulanir.
# Kullanim: python3 -I yeni/plan.py            -> sid'e gore gruplu dokum
#           python3 -I yeni/plan.py harita     -> harita.txt bicimi (stdout)
#           python3 -I yeni/plan.py denetle     -> atanmayan / coklu uyarilari
import json, re, sys, collections
d = {f'{o["yil"]}-{o["no"]}': o for o in json.load(open("yeni/sorular.json", encoding="utf-8"))}
K = json.load(open("yeni/kumeler.json"))
KEYS = [g[0] for g in K]
KUME = {g[0]: g for g in K}
def t(k):
    o = d[k]
    return (" ".join(o["kok"]) + " || " + " ".join(s for _, s in o["sik"]) + " || " + o["cevap_metin"]).replace("İ", "i").replace("I", "ı").lower()

# ---- bolum basliklari (sid -> baslik)  [uret icin b*.txt'de yeniden yazilacak; burada yalniz plan]
BASLIK = {
 "1.1":"Vücut ısısı ve termoregülasyon","1.2":"Pirojenler ve ateşin oluşumu","1.3":"Akut faz yanıtı",
 "1.4":"Ateş tipleri (paternler)","1.5":"Nabız–ateş ilişkisi","1.6":"Ateşin etkileri, hipertermi, hiperpireksi",
 "2.1":"NBA tanımı ve sınıfları","2.2":"NBA'da tanısal yaklaşım",
 "3.1":"Muayene ve Traube alanı","3.2":"Hepatomegali nedenleri","3.3":"Splenomegali nedenleri",
 "4.1":"Vektör kavramı ve tipleri","4.2":"VBH epidemiyolojisi ve artış nedenleri","4.3":"Sıtma epidemiyolojisi",
 "4.4":"Şark çıbanı epidemiyolojisi","4.5":"Korunma ve mücadele",
 "5.1":"Sivrisinekler ve tatarcıklar","5.2":"Keneler","5.3":"Pireler, bit ve kan emen sinekler","5.4":"Akar, uyuz, miyaz ve tahtakurusu",
 "6.1":"Brucella: etken ve özellikleri","6.2":"Brusellozda klinik ve bulaş","6.3":"Brusellozda tanı testleri",
 "7.1":"Rickettsia ve Orientia","7.2":"Coxiella (Q ateşi)","7.3":"Anaplasma ve Ehrlichia","7.4":"Bartonella","7.5":"Francisella (tularemi)",
 "8.1":"Borrelia","8.2":"Leptospira","8.3":"Yersinia pestis ve Bacillus anthracis","8.4":"Diğer zoonotik bakteriler","8.5":"Zoonoz kavramı ve kontrolü",
 "9.1":"KKKA","9.2":"Hantavirüs","9.3":"Dang, chikungunya, Zika","9.4":"Tatarcık/Toskana ve diğer arbovirüsler","9.5":"VHF genel, Ebola, MERS",
 "10.1":"Plasmodium: döngü ve formlar","10.2":"Sıtmada tür ayrımı ve tanı","10.3":"Babesia",
 "11.1":"Leishmania","11.2":"Trypanosoma","11.3":"Toxoplasma","11.4":"Diğer kan-doku protozoonları",
 "12.1":"Filaryalar","12.2":"Echinococcus ve sestodlar","12.3":"Trematodlar","12.4":"Doku nematodları ve parazit-kanser",
 "13.1":"Antimalaryal ilaçlar: etki mekanizmaları","13.2":"Antimalaryal ilaçlar: klinik kullanım","13.3":"Sıtma profilaksisi ve gebelik",
 "14.1":"Antiamebik ve nitroimidazoller","14.2":"Antileishmanial ve antitripanozomal ilaçlar","14.3":"Antitoksoplazma ve diğer protozoon ilaçları",
}

# ---- siralı anahtar-kelime kuralları (ilk eslesme kazanir)
R = [
 # --- ilaçlar önce (en ozgul) ---
 ("13.1", r"ferriprotoporfirin|hidroksiklorokin.*mekaniz|artemisinin.*ros|artesunat - ros|etki mekaniz.*(klorokin|artesunat|proguanil)|proguanil - dihidrofolat|hemoglobin.*sindiril"),
 ("13.3", r"gebe.*(kontraendike|malar)|profilak|kemoprofilaksi|klorokine dirençli.*bölge"),
 ("13.2", r"antimalary|p\. ?falciparum.*tedavi|komplike.*malar|meflokin|kinin|kinidin|coartem|arilaminoalkol|artemisinin|gametosit.*(tedavi|ilaç)|primakin|hipnozoit.*(etkili|tedavi)|klorokin.*amodiakin|malar(ya|ia).*tedavi"),
 ("14.1", r"metronidazol|nitroimidazol|ornidazol|tinidazol|amebiaz|amibiyaz|emetin|diloksanid|giardiaz.*ilaç|giardiazis enfeksiyon.*ilaç"),
 ("14.2", r"leishmania.*tedavi|kala-azar.*tedavi|stiboglukonat|antimon|meglumin|paramomisin|amfoterisin|tripanosomiaz.*tedavi|uyku hastalığı.*tedavi|melarsoprol|eflornitin|nifurtimoks|benznidazol|suramin|pentamidin izetiyonat|romaña|geç dönem sss"),
 ("14.3", r"primetamin|pirimetamin.*sulfadiazin|sulfadiazin.*toksopl|toksoplaz.*tedavi|pneumocystis.*(ilaç|tmp|atovakuon|pentamidin|tedavi|tercih)|p\. ?carinii.*(ilaç|alternatif|ajan)"),
 # --- ateş ---
 ("1.3", r"akut faz|crp|prokalsitonin|haptoglobin|ferritin|transferrin|hepsidin|albumin|transtiretin"),
 ("1.4", r"intermit|remit|kontinü|remittent|intermittant|undulan|rekürren|tekrarlayan ateş|ateş tipi|ateş.*(aniden yüksel|her gün yüksel|1°c|1 dereceden fazla)|ısı farkı|febris"),
 ("1.5", r"rölatif bradikardi|rölatif taşikardi|nabız"),
 ("1.6", r"hipertermi|hiperpireksi|ateşin.*zararlı|ateşin.*(yarar|etki)|antipiretik|interferon sentez"),
 ("1.2", r"pirojen|prostaglandin|pge2|endojen piroj|eksojen piroj|lipopolisakkarit.*hipotalamus|hipotalamus.*prostagland|monosit-makrofaj.*salgıla"),
 ("1.1", r"vücut ısı|aort kanı|termoregül|hipotalamus.*ısı|ateş.*(doğru|fizyopatoloji)|ısı.*düzenlen"),
 # --- NBA ---
 ("2.2", r"nedeni bilinmeyen ateş.*(tetkik|basamak|tanı)|nba.*(tetkik|basamak|birinci)|kemik iliği aspirasyon.*biyopsi|birinci basamağında istenecek"),
 ("2.1", r"nedeni bilinmeyen ateş|klasik nba|çoban.*ateş|koyun çoban"),
 # --- HSM ---
 ("3.1", r"traube|splenomegalisi olan.*bulgu|perküsyon"),
 ("3.2", r"hepatomegali|budd-chiari|karaciğer büyü"),
 ("3.3", r"splenomegali|dalak|en büyük splenomegali"),
 # --- Brusella ---
 ("6.3", r"brusel.*(test|tanı|coombs|2-merkapto|rose bengal|wright|sta\b|rivanol|aglütinasyon|serolo|indirekt|blokan)|gruber widal|2-merkaptoetanol|coombs testi.*brucella|indirekt coombs"),
 ("6.1", r"brucella.*(özellik|hücre duvar|lps|co_?2|co2|tb faj|h_?2s|tiyonin|ayırt|melitensis.*en ağır|hareket)|brucella spp|bruce?lla abortus.*melitensis"),
 ("6.2", r"brusel|brucella|bruce"),
 # --- epidemiyoloji / korunma (bölüm 4) ---
 ("4.3", r"sıtma için yanlış|sıtma.*(eradikasyon|yerli|importe|ege ve akdeniz|2012|dsö|%9)|yerli sıtma"),
 ("4.4", r"şark çıbanı.*(yanlış|etken|tedavi|epidemiyoloj)|deri.*mukoza.*layşman|deri.*leişman|güneydoğu.*(yara|çıban)|uzun süredir geçmeyen yara"),
 ("4.2", r"vektörlerle bulaşan hastalık.*(yanlış|artış|hakkında)|vbh|artışa katkı|küresel ısınma|kentleşme|risk altında.*%17|sulak alan"),
 ("4.5", r"mücadele|ne yapılmamalıdır|korunma|sulak alanların kurutul"),
 ("4.1", r"vektör.*(kavram|tip|tanım|mekanik|biyolojik)|vektör nedir"),
 # --- virüsler (bölüm 9) ---
 ("9.1", r"kırım kongo|kkka|hyalomma marginatum.*primer vektör|hyalomma.*kkka"),
 ("9.2", r"hantavir|puumala|dobrova|dobrava|peromyscus|renal.*sendrom.*virüs|hemolitik renal"),
 ("9.3", r"\bzika|zikav|chikungunya|\bdang|dengue|konjenital mikrosefali|retroorbital.*peteşi"),
 ("9.4", r"toskana|napoli|sicilya|tatarcık humması|sand fly fever|üç gün hum|bunyaviridae.*tatarcık"),
 ("9.5", r"viral kanamalı|kanamalı humma|vha|ebola|marburg|mers|arenav|lassa|sarı humma"),
 # --- hücre içi zoonotik bakteriler (bölüm 7) ---
 ("7.5", r"francisella|tulare|sistein|f\. ?tularensis|çapraz.*yersinia enterocolitica"),
 ("7.2", r"coxiella|q ateşi|q humması|pastörizasyon.*süt|1 ?× ?0.3|filtrasyon.*intrasellüler vakuol|toz ve damla"),
 ("7.3", r"anaplasma|ehrlichia|fagosit.*enfekte|lökositleri enfekte|phagocytophil|chaffeensis"),
 ("7.4", r"bartonella|warthin-starry|peliozis|basiller anjiyomatoz|kedi tırmığı|verruca|oroya|gümörleme|gomori.*gümüş|anjiyogenez.*indükle|bacilliformis"),
 ("7.1", r"rickettsi|weil-felix|proteus vulgaris|proteus ox|tifüs|prowazekii|typhi|mooseri|conorii|benekli akdeniz|orientia|tsutsugamushi|lekeli grup|eskar|peteşial vaskülit|trombokulid|pediculus.*(prowazekii|biyoterör)|rickettsialpox"),
 # --- spiroketler ve diğer bakteriler (bölüm 8) ---
 ("8.1", r"borrelia|lyme|dönek ateş|recurrentis|ornithodoros.*borrelia"),
 ("8.2", r"leptospir|weil hastalığı|maden|mezbaha|çiftçi.*sarılık|tahıl amb|sarılık.*kanama diyatez"),
 ("8.3", r"yersinia pestis|veba|anthracis|şarbon|anthraks|ortası siyah.*nekrotik|ağrısız.*çevresi ödem|tabanid.*ısır.*nekrot"),
 ("8.4", r"burkholderia|ruam|melioid|pseudomonas mallei|spirillum|sodoku|streptobacillus|pasteurella|chlamyd|psittac|papağan|ötücü kuş|mycobacterium bovis|zoonotik mikobakteri|vibrio vulnificus|erysipelothr|at.*ısır.*nodül|kemirgen.*ısır"),
 ("8.5", r"zoonotik patojen değildir|zoonoz değildir|zoonotik.*(kontrol|enfeksiyon hastalığı değil)|lejyoner|nannizzia|hayvan aşılaması|zoonoz.*en etkili|zoonotik enfeksiyonların kontrol"),
 # --- artropod vektörler (bölüm 5) ---
 ("5.1", r"sivrisinek|anofel|anopheles|aedes|culex|\bc%?pipiens"),
 ("5.2", r"tatarcık|phlebotom|lutzomyia|sergentomyia|kum sineği"),
 ("5.3", r"\bkene\b|ixodes|rhipicephal|haemaphysalis|dermacentor|argas|hyalomma|lyme.*vektör|babesia.*kene"),
 ("5.4", r"\bpire\b|pulex|xenopsylla|ctenocephal|tunga|nosopsyllus|pire.*vektör|pire.*ısır|pire dışkı"),
 ("5.5", r"\bbit\b|pediculus|tabanid|çeçe|glossina|chrysops|simulium|river blind|onchocerca.*vektör"),
 ("5.6", r"sarcoptes|akar|uyuz|demodex|miyaz|myiasis|magot|tahtakurusu|cimex|dermatobia|zorunlu miyaz|tünel açan"),
 # --- Plasmodium / Babesia (bölüm 10) ---
 ("10.3", r"babesia|babesiyoz|intraeritrositik.*rozet|tetrad|talasemi.*vektörel"),
 ("10.1", r"plasmodium.*(form|döngü|gametosit|sporozoit|şizogoni|hepatik|inkübasyon|anofel.*form|midesinde)|gametosit|sporozoit|hipnozoit.*(rol|yok)|retikülosit"),
 ("10.2", r"plasmodium.*(tanı|yayma|morfoloji|zieman|walkman|band|türü|serebral|karasu|favizm)|p\. ?falciparum.*(tanı|özellik|serebral|karasu)|ince yayma|serebral sıtma|karasu hum|intraeritrositer.*(parazit|invazyon)|p\. ?vivax"),
 # --- Leishmania/Trypanosoma/Toxo/diğer protozoon (bölüm 11) ---
 ("11.1", r"leishmania|leişman|kala-azar|kala azar|amastigot|visseral|nnn|tobie|donovan|layşman|pansitopeni.*(tropica|donovani)|diffüz kutanöz"),
 ("11.2", r"trypanosom|tripanosom|chagas|uyku hastalığı|t\. ?cruzi|romaña|miyokard.*fibroz"),
 ("11.3", r"toxoplasma|toksoplazm|sabin-feldman|sabin feldman|takizoit|bradizoit.*(doku|kist)"),
 ("11.4", r"pneumocystis|lophomonas|encephalitozoon|microspor|kan.*doku protozoon|kan ve doku.*(yer|protozoon)|giardia intestinalis.*değil|balantidium|cryptosporidium.*transfüzyon|kan-doku yerleşimli"),
 # --- helmintler (bölüm 12) ---
 ("12.1", r"filar|wuchereria|onchocerca|loa loa|brugia|dirofilar|lenfatik.*blokaj|hidrosel|fil hastalığı|mikrofilar"),
 ("12.2", r"echinococ|ekinokok|kist hidatik|protoskoleks|hymenolep|cüce helmint|taenia|sestod|kaya suyu|germinatif"),
 ("12.3", r"schistosom|clonorchis|paragonimus|dicrocoelium|trematod|safra yolu.*parazit|alabalık.*metaserker|mezenterik ven|rektum.*inen kolon"),
 ("12.4", r"trichinella|trichuris|toxocara|dracunculus|gine solucan|parazit-kanser|mesane.*kanser|kas biyopsi.*larva|eozinofili.*kas"),
]

OVR = {
 # atanmayanlar
 "2018-19-28": "11.4", "2018-19-32": "11.4",     # ameboma / Trichomonas (bagirsak protozoonu; MSD-7 devri)
 "2021-22-28": "6.3", "2021-22-31": "6.3", "2025-26-24": "6.3",  # brusella serolojisi
 "2021-22-43": "8.4",                             # sülük - Aeromonas
 "2023-24-13": "1.6", "derleme-16": "1.5",        # ates zararli etki / afebril grup
 "derleme-37": "8.5",                             # onermeler belgede eksik; yorumlanamiyor (Notlar)
 # ---- bolum 1 ateş ----
 "2024-25-4": "1.1",
 "2022-23-45": "9.4", "2023-24-44": "12.1",
 # ---- bolum 3 HSM ----
 "2018-19-36": "8.4", "2024-25-37": "12.3",
 # ---- bolum 4 epidemiyoloji ----
 "2025-26-6": "9.1", "2025-26-8": "9.3", "2022-23-15": "9.1", "2022-23-48": "7.1",
 "2023-24-46": "9.4", "2025-26-39": "9.3", "2025-26-10": "4.5", "2019-20-41": "4.4",
 # ---- bolum 5 artropod vektorler ----
 "2023-24-34": "5.1",
 "2025-26-47": "5.2",
 "2022-23-44": "5.3", "derleme-4": "5.3", "2022-23-23": "5.3",
 "2022-23-21": "5.4", "2023-24-21": "5.4", "2025-26-42": "5.4",
 "2018-19-30": "10.1", "2022-23-26": "10.1", "2022-23-33": "10.1", "2023-24-28": "10.1",
 "2024-25-23": "10.1", "2024-25-34": "10.1", "derleme-26": "11.2",
 "2022-23-22": "12.2", "2023-24-41": "12.2", "2025-26-45": "12.3",
 "2023-24-47": "12.4", "2024-25-31": "11.4", "2022-23-34": "11.1", "2024-25-32": "11.4",
 "2025-26-23": "10.3",
 # ---- bolum 6 brusella ----
 "2024-25-36": "6.1", "2021-22-34": "6.1", "2019-20-30": "6.1", "2018-19-31": "6.3", "2018-19-24": "6.3",
 "2018-19-23": "11.2", "2019-20-45": "7.4", "2024-25-38": "7.4", "2025-26-21": "11.1",
 "derleme-3": "7.5", "2023-24-38": "7.1",
 # ---- bolum 7 hücre içi bakteriler ----
 "2022-23-40": "7.3", "2023-24-36": "7.3", "2021-22-37": "7.3", "derleme-32": "7.3", "derleme-41": "7.3", "2024-25-46": "7.3",
 "2019-20-44": "7.1", "2023-24-45": "7.1", "2018-19-47": "7.1", "2018-19-45": "7.1", "2021-22-40": "7.1",
 "2019-20-48": "7.1", "2025-26-43": "7.1", "derleme-18": "7.1", "derleme-38": "7.1",
 "2019-20-40": "7.4", "2019-20-42": "7.4", "2021-22-41": "7.4", "2022-23-35": "7.4", "derleme-30": "7.4",
 "derleme-31": "7.4", "2022-23-37": "7.4", "2023-24-43": "7.4", "2022-23-50": "7.4", "2018-19-48": "7.4",
 "2018-19-42": "10.3",
 # ---- bolum 8 diğer bakteriler ----
 "2018-19-44": "8.3", "2025-26-34": "8.3", "2019-20-49": "8.3",
 "2021-22-39": "8.4", "2022-23-47": "8.4", "2023-24-42": "8.4", "2019-20-46": "8.4", "2018-19-40": "8.4", "2019-20-47": "8.4",
 "2024-25-48": "8.5", "2025-26-27": "8.5",
 # ---- bolum 9 virüsler ----
 "2019-20-35": "9.2",
 "2024-25-35": "9.4", "2022-23-46": "9.4", "2022-23-36": "9.5", "2022-23-42": "9.5",
 # ---- bolum 10 Plasmodium/Babesia ----
 "2018-19-29": "11.4", "2019-20-24": "10.2", "2025-26-32": "10.2",
 "2022-23-49": "10.3", "2024-25-41": "10.3", "2022-23-31": "11.4", "2024-25-49": "12.4",
 "2025-26-26": "11.4", "2025-26-28": "11.1",
 # ---- bolum 11 Leishmania/Tripanosoma/Toxo ----
 "2023-24-26": "11.3", "2019-20-29": "11.4", "2024-25-21": "11.2", "2024-25-26": "11.4",
 "2025-26-33": "11.1", "2019-20-50": "11.1", "derleme-29": "11.1", "2019-20-32": "12.1",
 # ---- bolum 12 helmintler ----
 "2018-19-37": "12.1", "2022-23-43": "12.2", "2025-26-36": "12.3", "2024-25-50": "12.1",
 # ---- bolum 13/14 ilaçlar ----
 "2022-23-5": "14.2", "2018-19-14": "14.2", "2023-24-1": "14.2", "2024-25-10": "14.2", "2025-26-12": "14.2",
 "2023-24-3": "14.3", "2024-25-14": "14.3", "2019-20-8": "14.3", "2018-19-8": "14.3",
}

def sidof(k):
    if k in OVR: return OVR[k]
    s = t(k)
    for sid, pat in R:
        if re.search(pat, s): return sid
    return "?"

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else "dok"
    atama = {k: sidof(k) for k in KEYS}
    if arg == "harita":
        g = collections.defaultdict(list)
        for k, sid in atama.items(): g[sid].append(k)
        for sid in sorted(g, key=lambda s: tuple(int(x) for x in s.split(".")) if s != "?" else (99,)):
            print(f"{sid}: " + " ".join(g[sid]))
        return
    if arg == "denetle":
        yok = [k for k, s in atama.items() if s == "?"]
        print("atanmayan:", len(yok))
        for k in yok: print("  ?", k, "=>", d[k]["kok"][0][:90] if d[k]["kok"] else d[k]["cevap_metin"][:90])
        return
    # gruplu dokum
    g = collections.defaultdict(list)
    for k, sid in atama.items(): g[sid].append(k)
    for sid in sorted(g, key=lambda s: tuple(int(x) for x in s.split(".")) if s != "?" else (99,)):
        print(f"\n== {sid} {BASLIK.get(sid,'')} ({len(g[sid])}) ==")
        for k in sorted(g[sid], key=lambda k:(-len(KUME[k]),k)):
            o=d[k]; a=dict(o["sik"]).get(o["cevap"],o["cevap_metin"]) if o["sik"] else o["cevap_metin"]
            kok=re.sub(r"\s+"," "," ".join(o["kok"]))[:85]
            print(f"  {k}{'+'+str(len(KUME[k])-1) if len(KUME[k])>1 else '  '} {kok} => {a.replace(chr(42),'')[:46]}")

if __name__ == "__main__":
    main()
