# kompakt kume listesi (harita plani icin): python3 -I yeni/liste.py konu [konu...]
import json, re, sys
exec(open("yeni/konu.py", encoding="utf-8").read().split("kume_konu = []")[0])
sec = sys.argv[1:]
for g in K:
    o = d[g[0]]; t = tum(o)
    k = next(n for n, r in KUR if re.search(r, t))
    if sec and k not in sec: continue
    a = dict(o["sik"]).get(o["cevap"], o["cevap_metin"]) if o["sik"] else o["cevap_metin"]
    kok = re.sub(r"\s+", " ", " ".join(o["kok"])).replace("Aşağıdakilerden hangisi", "AH").replace("aşağıdakilerden hangisi", "AH")
    print(f"{g[0]}{'+'+str(len(g)-1) if len(g)>1 else ''} | {kok[:150]} => {a.replace("*","")[:70]}")
