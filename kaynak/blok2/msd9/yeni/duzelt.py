# -*- coding: utf-8 -*-
# kumeler.json (otomatik, esik 0.5) -> atama.json (elle duzeltilmis kumeler).
# Kural: kume = ayni bilgiyi soran sorular. Ayni koklu ama farkli anahtarli sorular (liste uyeligi:
# "pakette olmayan", "dogrudan neden olmayan", "tokolize engel olmayan" gibi) tek kumede tutulur; kart
# "Diger yillarda dogru cevap" satiriyla farki gosterir. Genel koklu sorular ("anne olumleri ile ilgili
# dogru/yanlis") ise anahtarlanan bilgiye gore ayrilir.
# Kullanim: cd msd9 && python3 -I yeni/duzelt.py
import json
d = {f"{q['yil']}-{q['no']}": q for q in json.load(open("yeni/sorular.json", encoding="utf-8"))}
K = [list(g) for g in json.load(open("yeni/kumeler.json"))]

def bul(k):
    for g in K:
        if k in g: return g
    raise KeyError(k)

def ayir(*ks):
    """ks'yi bulunduklari kumeden cikarip yeni bir kume yapar."""
    for k in ks: bul(k).remove(k)
    K.append(list(ks))

def birlestir(*ks):
    """ks'nin bulundugu kumeleri tek kumede toplar."""
    hedef = bul(ks[0])
    for k in ks[1:]:
        g = bul(k)
        if g is hedef: continue
        hedef.extend(g); g.clear()

# ---- yanlis birlesmeleri ayir
ayir("2019-1-32", "2019-2-31")                 # periventrikuler kalsifikasyon -> CMV (blueberry kumesinden)
ayir("2026-11", "2022-23-26")                  # Muller: birlesememe -> didelfis (unikornis kumesinden)
ayir("2021-35")                                # BBB'yi GECEN alfa2 -> brimonidin (apraklonidin kumesinden)
ayir("2022-23-1")                              # gebelige bagli olumler en sik postpartum
ayir("2022-23-3")                              # dogumlarin yeri (1. basamak %2,8)

# ---- ayni bilgiyi soran sorulari birlestir
birlestir("2025-26", "2021-22-18")                          # parsiyel mol 69XXY
birlestir("2021-23", "2021-22-19")                          # antikardiyolipin -> otoimmun
birlestir("2026-38", "2021-9", "2021-22-36")                # kedi kesin konak, seksuel cogalma -> ookist
birlestir("2026-37", "2021-31", "2021-22-43")               # IgM/IgG pozitif -> IgG avidite
birlestir("2021-22-37", "2026-41")                          # fetal hidrops -> parvovirus B19
birlestir("2022-23-28", "2026-13")                          # septus -> cerrahi
birlestir("2026-12", "2025-21")                             # serklaj zamani
birlestir("2026-15", "2025-29", "2022-23-23")               # abortus imminens vakalari
birlestir("2026-5", "2022-23-5")                            # ilk izlem en gec 14. hafta
birlestir("2021-22-5", "2019-1-3")                          # anne olumu tanimi
birlestir("2021-22-4", "2021-48")                           # gebelige bagli olum tanimi
birlestir("2021-22-27", "2021-36")                          # ektopik riski en az: oligomenore
birlestir("2025-2", "2019-2-2", "2021-22-2")                # anne-bebek paketinde olmayan
birlestir("2025-4", "2021-12", "2019-1-5")                  # dogrudan neden olmayan (TB, paraziter, neoplazm)
birlestir("2026-14", "2025-27", "2021-22-9")                # tokolize engel olmayan
birlestir("2025-20", "2022-23-19")                          # TGK ilk incelemede gereksiz
birlestir("2025-22", "2025-19")                             # mol vakasi (kar yagisi)
birlestir("2026-47", "2019-1-46")                           # koryokarsinom: yanlis olan
birlestir("2021-21", "2019-2-10", "2021-22-15")             # secici olmayan beta bloker (labetalol/karvedilol)
birlestir("2025-10", "2026-23")                             # halotan/anestezi hipotansiyonu -> metoksamin
birlestir("2021-17", "2021-22-8")                           # tremor beta2 etkisi
birlestir("2019-2-4", "2026-6")                             # tesadufi olumlerde ilk neden trafik kazasi
birlestir("2026-50", "2019-1-48", "2025-50")                # etik tartismada olmayan: tam yasak
birlestir("2021-22-50", "2022-23-48")                       # hekim fetus cinsiyetini dikkate almaz

K = [g for g in K if g]

# ---- kume anahtari: tam sikli, en yeni soru (2021-22 yalniz cevapli ozet, sonra gelir)
SIRA = ["2026", "2025", "2022-23", "2021", "2019-2", "2019-1", "2021-22"]
def yil(k): return k.rsplit("-", 1)[0]
def puan(k):
    q = d[k]
    tam = len(q["sik"]) >= 4 and q["cevap"] in dict(q["sik"])
    return (0 if tam else 1, SIRA.index(yil(k)))
AT = [{"sorular": sorted(g, key=puan)} for g in K]
AT.sort(key=lambda a: (-len(a["sorular"]), a["sorular"][0]))
json.dump(AT, open("yeni/atama.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
gor = [k for a in AT for k in a["sorular"]]
bos = [k for k, q in d.items() if q.get("bos")]          # okunamayan soru (2019-2 S48) kitaba alinmaz, Notlar'da
assert len(gor) == len(set(gor)) == len(d) - len(bos), (len(gor), len(set(gor)), len(d), bos)
import collections
print(len(AT), "kume;", collections.Counter(len(a["sorular"]) for a in AT))
