# -*- coding: utf-8 -*-
# MSD-9 konu plani: bolum/alt baslik adlari (BASLIK), her kumenin evi (EV: sid -> kume uyeleri),
# sunum kapsami (SUNUM: sid -> (durum, etiket)).
# Kullanim: cd msd9 && python3 -I yeni/plan.py        -> ders/harita.txt ve ders/sunum_harita.txt yazar, denetler
import json, collections, sys
d = {f"{q['yil']}-{q['no']}": q for q in json.load(open("yeni/sorular.json", encoding="utf-8"))}
AT = json.load(open("yeni/atama.json"))
KUME_OF = {k: a["sorular"][0] for a in AT for k in a["sorular"]}

BOLUM = {
 1: "Anne ölümleri ve güvenli annelik",
 2: "Birinci basamakta gebe izlemi",
 3: "Erken gebelik kayıpları",
 4: "Ektopik gebelik",
 5: "Gestasyonel trofoblastik hastalıklar",
 6: "Plasenta previa ve ablasyo plasenta",
 7: "Gebelikte hipertansif hastalıklar",
 8: "TORCH enfeksiyonları",
 9: "Sempatik sistem ve sempatomimetik ilaçlar",
 10: "Sempatolitik ilaçlar",
 11: "Preterm eylem ve tokolitik tedavi",
 12: "Gebelik sonlandırmanın etik ve hukuki boyutu",
}

# sid -> (baslik, [kume uyeleri], sunum durumu, sunum etiketi)
P = [
 ("1.1", "Anne ölümünün tanımları", ["2019-1-3", "2021-48", "2026-3", "2021-3"], "var", "Anne ölümü ve güvenli annelik"),
 ("1.2", "Anne ölümünü ölçmek: oran, hız ve yaşam boyu risk", ["2021-29"], "var", "Anne ölümü ve güvenli annelik"),
 ("1.3", "Dünyada ve Türkiye'de anne ölümleri", ["2021-22-1", "2025-6", "2025-1"], "var", "Anne ölümü ve güvenli annelik"),
 ("1.4", "Anne ölümlerinin nedenleri, dönemi ve yeri", ["2026-2", "2026-4", "2025-4", "2026-6", "2019-1-2", "2025-3", "2022-23-1", "2026-1", "2022-23-3"], "var", "Anne ölümü ve güvenli annelik (grafikler dahil)"),
 ("1.5", "Önlenebilirlik ve üç gecikme modeli", ["2021-28", "2019-2-5", "2021-22-6"], "var", "Anne ölümü ve güvenli annelik"),
 ("1.6", "Güvenli annelik programı ve anne-bebek paketi", ["2025-2", "2019-2-1"], "var", "Anne ölümü ve güvenli annelik"),
 ("2.1", "Doğum öncesi bakımın amacı ve izlem takvimi", ["2026-5"], "var", "Birinci basamakta gebe izlemleri"),
 ("2.2", "Riskli gebelik", [], "var", "Birinci basamakta gebe izlemleri"),
 ("2.3", "İlk izlem: öykü, muayene, laboratuvar ve destek", [], "var", "Birinci basamakta gebe izlemleri"),
 ("2.4", "Gebelikte tetanoz aşılaması", ["2025-5"], "kismen", "Gebe izlemi: ilk doz zamanı var, 5 dozluk aralıklar yok"),
 ("2.5", "Sonraki izlemler, tehlike işaretleri ve sevk", ["2022-23-4"], "var", "Birinci basamakta gebe izlemleri"),
 ("3.1", "Erken gebeliğin fizyolojik temeli", ["2019-2-20"], "kismen", "hCG ve progesteron var; servikal mukus yok"),
 ("3.2", "Abortus: tanım, sınıflama ve klinik türler", ["2026-15", "2022-23-20", "2022-23-21", "2025-25"], "var", "Erken gebelik kanamaları"),
 ("3.3", "Abortusun nedenleri", ["2022-23-22"], "var", "Erken gebelik kanamaları"),
 ("3.4", "Uterus anomalileri ve Müller kanallarının gelişimi", ["2026-11", "2025-28", "2026-18", "2026-13", "2022-23-25"], "kismen", "Yalnız sınıflama şekli; gelişim ve RMKH yok"),
 ("3.5", "Servikal yetmezlik ve serklaj", ["2026-12"], "kismen", "Neden olarak anılır; serklaj yok"),
 ("3.6", "Tekrarlayan gebelik kaybı", ["2025-20", "2021-23", "2019-2-19", "2022-23-29"], "var", "Erken gebelik kanamaları"),
 ("4.1", "Tanım, yerleşim yerleri ve heterotopik gebelik", ["2025-23", "2026-19"], "var", "Erken gebelik kanamaları"),
 ("4.2", "Risk etmenleri", ["2021-36"], "var", "Erken gebelik kanamaları"),
 ("4.3", "Klinik ve tanı", [], "var", "Erken gebelik kanamaları"),
 ("4.4", "Tedavi", ["2026-10"], "yok", "Tedavi seçenekleri sunumda yok"),
 ("5.1", "Trofoblast ve GTH'nin sınıflaması", ["2022-23-46"], "yok", "Patoloji dersi klasörde yok"),
 ("5.2", "Komplet mol", ["2021-32", "2026-45", "2021-22-20", "2019-2-45"], "kismen", "Erken gebelik kanamaları: mol tablosu"),
 ("5.3", "Parsiyel mol", ["2025-26", "2026-17", "2026-16"], "kismen", "Erken gebelik kanamaları: mol tablosu"),
 ("5.4", "Molün kliniği, tanısı, tedavisi ve izlemi", ["2025-22"], "kismen", "Erken gebelik kanamaları: mol tablosu"),
 ("5.5", "İnvaziv mol ve koryokarsinom", ["2026-46", "2026-47", "2021-22-46", "2019-2-46", "2019-2-44"], "yok", "Patoloji dersi klasörde yok"),
 ("5.6", "Plasental bölge tümörleri ve abartılı plasental bölge", ["2025-47", "2021-13", "2019-2-47", "2026-44"], "yok", "Patoloji dersi klasörde yok"),
 ("6.1", "Plasenta previa", ["2021-7", "2025-24", "2026-9"], "yok", "Sunumlarda yok"),
 ("6.2", "Ablasyo plasenta", ["2022-23-18"], "yok", "Sunumlarda yok"),
 ("6.3", "Previa ile ablasyonun ayırımı", ["2021-38"], "yok", "Sunumlarda yok"),
 ("7.1", "Sınıflama ve tanımlar", ["2021-46"], "var", "Preeklampsi"),
 ("7.2", "Preeklampsinin patofizyolojisi", ["2025-17", "2026-7"], "var", "Preeklampsi"),
 ("7.3", "Risk etmenleri ve korunma", ["2025-18"], "var", "Preeklampsi"),
 ("7.4", "Tanı ölçütleri ve ağır bulgular", ["2021-15", "2026-8"], "var", "Preeklampsi"),
 ("7.5", "HELLP sendromu ve eklampsi", ["2022-23-17"], "kismen", "Eklampsi var; HELLP yok"),
 ("7.6", "Yönetim ve doğum zamanlaması", ["2021-10", "2021-5"], "yok", "Doğum endikasyonları sunumda yok"),
 ("8.1", "TORCH kavramı ve konjenital enfeksiyonun serolojisi", ["2022-23-40"], "var", "TORCH"),
 ("8.2", "Toxoplasma gondii: formlar ve yaşam döngüsü", ["2026-39", "2026-38", "2026-32", "2021-27", "2019-2-43"], "var", "TORCH"),
 ("8.3", "Toksoplazmoz: bulaş, klinik ve korunma", ["2026-33", "2026-36", "2021-22-38", "2019-2-35", "2021-20", "2025-33", "2021-44"], "var", "TORCH"),
 ("8.4", "Gebelikte toksoplazmoz: tanı ve tedavi", ["2026-37", "2025-40"], "var", "TORCH"),
 ("8.5", "Rubella", ["2026-34", "2025-38", "2026-35", "2021-22-35", "2019-2-32"], "var", "TORCH"),
 ("8.6", "Sitomegalovirüs", ["2026-43", "2021-33", "2026-31", "2019-2-31", "2019-2-42", "2021-22-32", "2019-1-33"], "var", "TORCH"),
 ("8.7", "Herpes simpleks virüs", ["2026-40"], "var", "TORCH"),
 ("8.8", "Varisella zoster virüs", ["2026-30"], "var", "TORCH"),
 ("8.9", "Parvovirüs B19", ["2026-41", "2022-23-32"], "var", "TORCH"),
 ("8.10", "Listeria, sifiliz ve öteki etkenler", ["2026-42"], "var", "TORCH"),
 ("9.1", "Sempatik sinir ucu: sentez, depolama, salınım ve sonlanma", [], "var", "Sempatomimetik ve sempatolitik ilaçlar"),
 ("9.2", "Adrenerjik reseptörler ve organ yanıtları", ["2022-23-16", "2025-15", "2019-2-14", "2026-29"], "var", "Sempatomimetik ve sempatolitik ilaçlar"),
 ("9.3", "Katekolaminler", ["2021-22-12", "2022-23-15", "2026-24", "2026-26", "2026-27", "2019-1-14", "2021-4", "2026-25", "2022-23-11"], "var", "Sempatomimetik ve sempatolitik ilaçlar (dipivefrin yok)"),
 ("9.4", "α1 agonistler ve nazal dekonjestanlar", ["2021-22", "2026-28", "2026-23", "2022-23-9", "2019-2-15", "2021-22-16"], "kismen", "Fenilefrin, metoksamin var; dekonjestan listesi yok"),
 ("9.5", "β2 agonistler", ["2021-17", "2019-2-9", "2022-23-13"], "var", "Sempatomimetik ve sempatolitik ilaçlar"),
 ("9.6", "Dolaylı ve karışık etkili sempatomimetikler", ["2019-1-13", "2019-2-13", "2021-22-10", "2022-23-8", "2025-16"], "kismen", "Amfetamin, kokain, efedrin var; TAAR1 yok"),
 ("10.1", "Santral etkili sempatolitikler ve glokomda α2 agonistler", ["2021-42", "2021-50", "2019-2-8", "2025-12", "2021-22-11", "2019-2-16", "2021-35"], "kismen", "Klonidin, metildopa var; imidazolin ve glokom ilaçları yok"),
 ("10.2", "α blokerler", ["2025-14", "2022-23-7", "2021-16", "2025-11"], "var", "Sempatomimetik ve sempatolitik ilaçlar"),
 ("10.3", "β blokerler: ortak özellikler ve yan etkiler", ["2019-1-10", "2019-1-9", "2021-22-7"], "var", "Sempatomimetik ve sempatolitik ilaçlar"),
 ("10.4", "α ve β reseptörlerini birlikte bloke edenler: labetalol ve karvedilol", ["2021-21", "2025-13", "2025-9", "2026-22"], "var", "Sempatomimetik ve sempatolitik ilaçlar"),
 ("10.5", "Adrenerjik nöron blokerleri", ["2022-23-10"], "kismen", "Rezerpin, guanetidin var; metitirozin yok"),
 ("11.1", "Preterm doğum ve tokolizin amacı", ["2025-8"], "var", "Tokolitikler"),
 ("11.2", "Miyometriyumun kasılması ve tokolitiklerin etki noktaları", ["2021-41", "2025-7", "2022-23-14"], "var", "Tokolitikler; Sempatomimetikler"),
 ("11.3", "Tokolizin kontrendikasyonları", ["2026-14"], "var", "Tokolitikler"),
 ("11.4", "β-mimetik tokolitikler", ["2022-23-12", "2019-1-12"], "var", "Tokolitikler (fetal ileus yok)"),
 ("11.5", "Kalsiyum kanal blokerleri: nifedipin", ["2021-6"], "kismen", "Nifedipin var; kalsiyum glukonatla atoni yok"),
 ("11.6", "Prostaglandin sentez inhibitörleri: indometazin", ["2026-20"], "var", "Tokolitikler"),
 ("11.7", "Oksitosin reseptör antagonisti: atosiban", ["2019-1-11"], "var", "Tokolitikler"),
 ("11.8", "Magnezyum sülfat ve nitrik oksit vericileri", ["2026-21"], "var", "Tokolitikler"),
 ("12.1", "Üreme hakları", ["2025-49"], "yok", "Sunumlarda yok"),
 ("12.2", "Türkiye'de gebelik sonlandırmanın yasal çerçevesi", ["2022-23-49", "2022-23-50", "2026-49", "2019-2-49"], "yok", "Sunumlarda yok"),
 ("12.3", "Onam: eş, veli ve sterilizasyon", ["2026-48", "2019-1-50"], "yok", "Sunumlarda yok"),
 ("12.4", "Etik tartışmalar ve hekimin tutumu", ["2026-50", "2022-23-48"], "yok", "Sunumlarda yok"),
]

def main():
    harita, sorun = [], []
    gor = collections.Counter()
    for sid, bas, uy, dur, et in P:
        ks = []
        for u in uy:
            k = KUME_OF[u]
            if k in ks: sorun.append(f"{sid}: {u} ayni kume iki kez")
            ks.append(k); gor[k] += 1
        harita.append(f"{sid}: {' '.join(ks)}")
    for a in AT:
        k = a["sorular"][0]
        if gor[k] == 0: sorun.append(f"atanmamis kume: {k}  {' '.join(d[k]['kok'])[:60]}")
        if gor[k] > 1: sorun.append(f"birden cok yerde: {k}")
    open("ders/harita.txt", "w", encoding="utf-8").write(
        "# sid: kume anahtarlari (yeni/plan.py uretir; elle degistirme)\n" + "\n".join(harita) + "\n")
    open("ders/sunum_harita.txt", "w", encoding="utf-8").write(
        "# sid | durum (var/kismen/yok/okunamadi) | etiket   (yeni/plan.py uretir)\n" +
        "\n".join(f"{sid} | {dur} | {et}" for sid, bas, uy, dur, et in P) + "\n")
    json.dump({"bolum": BOLUM, "baslik": {sid: bas for sid, bas, *_ in P}},
              open("ders/plan.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = collections.Counter()
    for sid, bas, uy, *_ in P:
        n[sid.split(".")[0]] += sum(len(next(a["sorular"] for a in AT if a["sorular"][0] == KUME_OF[u])) for u in uy)
    print("bolum basina soru:", dict(n), "toplam", sum(n.values()))
    print("SORUN", len(sorun)); [print(" ", s) for s in sorun]

if __name__ == "__main__":
    main()
