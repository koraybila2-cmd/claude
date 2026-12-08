# kaba konu atamasi (plan icin): python3 -I yeni/konu.py [konu_no_dok]
import json, re, collections, sys
d = {f'{o["yil"]}-{o["no"]}': o for o in json.load(open("yeni/sorular.json", encoding="utf-8"))}
K = json.load(open("yeni/kumeler.json"))
def tum(o): return (" ".join(o["kok"]) + " " + " ".join(s for _, s in o["sik"]) + " " + o["cevap_metin"]).replace("İ", "i").replace("I", "ı").lower()
KUR = [
 ("ilac", r"antimalary|antiprotozo|klorokin|meflokin|primakin|artesunat|artemisinin|artemeter|kinin|kinidin|proguanil|atovakuon|pirimetamin|primetamin|sulfadiazin|metronidazol|tinidazol|ornidazol|nitroimidazol|eflornitin|suramin|pentamidin|melarsoprol|nifurtimoks|benznidazol|antimon|stiboglukonat|miltefosin|amfoterisin|paromomisin|paramomisin|emetin|diloksanid|iyodokin|halofantrin|lumefantrin|tedavi(si)?nde kullanıl|ilaç"),
 ("hsm", r"hepatomegali|splenomegali|hepatosplenomegali|dalak|karaciğer büyü"),
 ("nba", r"nedeni bilinmeyen ateş|\bnba\b|nba "),
 ("ates", r"ateş(in)? (patern|tip)|febris|pirojen|prostaglandin|akut faz|hipertermi|rölatif bradikardi|termoregül|hipotalamus|prokalsitonin|crp|intermit|remit|kontinü|ateş türü|tekrarlayan ateş|ateşin|titreme"),
 ("epi", r"vektörlerle bulaşan hastalık|mücadele|dsö|sağlık bakanlığı|ülkemizde ilk|importe|yerli sıtma|strata|küresel ısınma|kentleşme|risk altında|50\. paralel|zikav|zika|kırım kongo|kkka|şark çıbanı|deri.*leişman|leishmania.*(bölge|ülkemiz)|sıtma için yanlış"),
 ("brusella", r"brucella|bruse?l|bruse"),
 ("artropod", r"kene|sivrisinek|tatarcık|phlebotom|lutzomyia|pire|pulex|xenopsylla|ctenoceph|bit\b|pediculus|tabanid|akar|sarcoptes|aedes|anopheles|culex|hyalomma|ixodes|dermacentor|rhipicephal|ornithodoros|triatom|glossina|çeçe|miyaz|myiasis|simulium|chrysops|demodex|trombikul|vektör"),
 ("bakteri", r"francisella|tulare|leptospir|weil|rickettsi|coxiella|q ateşi|anaplasma|ehrlichia|bartonella|borrelia|lyme|yersinia pestis|veba|anthracis|şarbon|chlamyd|psittac|burkholderia|ruam|melioid|spirillum|sodoku|streptobacillus|pasteurella|erysipelothr|listeria|kedi tırmığı|tifüs|zoonot|zoonoz"),
 ("virus", r"hantav|ebola|deng|dang|chikungunya|batı nil|west nile|toskana|napoli|sicilya|arenav|lassa|kanamalı ateş|kuduz|flavivir|bunyav|filovir|sarı humma"),
 ("protozoon", r"plasmodium|malarya|sıtma|babesia|leishmania|leişman|kala-azar|trypanosom|tripanosom|chagas|toxoplasma|toksoplazm|sabin|karasu|encephalitozoon|microspor"),
 ("helmint", r"echinococ|ekinokok|kist hidatik|hymenolep|dicrocoel|trichinella|toxocara|filar|wuchereria|onchocerc|loa loa|brugia|dirofilar|yumurta|protoskoleks|alveolar"),
 ("diger", r".*"),
]
kume_konu = []
for g in K:
    o = d[g[0]]; t = tum(o)
    k = next(n for n, r in KUR if re.search(r, t))
    kume_konu.append((k, g))
c = collections.Counter(); q = collections.Counter()
for k, g in kume_konu: c[k] += 1; q[k] += len(g)
print("kume:", dict(c)); print("soru:", dict(q))
if len(sys.argv) > 1:
    for k, g in kume_konu:
        if k != sys.argv[1]: continue
        o = d[g[0]]; a = dict(o["sik"]).get(o["cevap"], o["cevap_metin"])
        print(f"[{' '.join(g)}] {' / '.join(o['kok'])[:330]} => {a[:110]}")
