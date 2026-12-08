# MSD-8 cikmis soru md dosyasini yapilandirilmis JSON'a cevirir.
# kullanim (msd8 klasorunden): python3 -I yeni/ayikla.py sorular/MSD8_cikmis.md yeni/sorular.json
import re, sys, json, collections
t = open(sys.argv[1], encoding="utf-8").read()
# bolum sirasi dosyadaki ## basliklarinin sirasidir
YIL = ["2025-26", "2024-25", "2023-24", "2022-23", "2021-22", "derleme", "2019-20", "2018-19"]
def tex(s):
    s = re.sub(r"\$(.+?)\$", lambda m: m.group(1), s); s = re.sub(r"\\text\{(.*?)\}", r"\1", s)
    s = s.replace("^\\circ", "°").replace("\\circ", "°").replace("\\times", "×").replace("\\%", "%").replace("\\ge", "≥").replace("\\le", "≤").replace("\\mu", "µ").replace("\\alpha", "α").replace("\\beta", "β").replace("\\gamma", "γ")
    s = s.replace("^{", "").replace("{", "").replace("}", "").replace("\\", "").replace("^", "")
    return s.strip()
bloklar = re.split(r"\n## ", t)[1:]
assert len(bloklar) == len(YIL), len(bloklar)
out = []
SIK = re.compile(r"^\*\s+(?:\*\*)?([A-Ea-e])[).](?:\*\*)?\s*(.*)$")
CEV = re.compile(r"^\*\s+\*\*(?:Doğru [Şş]ık|Cevap|Doğru Cevap)\s*:?\s*(?:\*\*)?\s*(.*)$")
for bi, blok in enumerate(bloklar):
    basl = blok.split("\n", 1)[0].strip()
    for m in re.finditer(r"^\*\*(\d+)\.\s*(\([^)]*\))?\s*\*\*\s*(.*?)(?=^\*\*\d+\.|\Z)", blok, re.S | re.M):
        n, etiket, govde = int(m.group(1)), (m.group(2) or "").strip("()"), m.group(3)
        satirlar = [l.rstrip() for l in govde.split("\n")]
        kok, sik, cev, notlar = [], [], None, []
        for l in satirlar:
            s = l.strip()
            if not s or s == "---": continue
            mc = CEV.match(s)
            if mc:
                c = mc.group(1).strip()
                nm = re.search(r"\*\((.*?)\)\*", c)
                if nm:
                    notlar.append(nm.group(1)); c = c[:nm.start()].strip()
                    # "Belgede bos birakilmis - Dogru cevap: X" / "Harita dagilimina gore B - ..."
                    mm = re.search(r"Doğru cevap:\s*(.+)$", nm.group(1)) or re.search(r"göre\s+([A-E])\b", nm.group(1))
                    if mm and not c.strip("* "): c = mm.group(1).strip()
                cev = c.strip("* ").strip(); continue
            ms = SIK.match(s)
            if ms and cev is None:
                sik.append((ms.group(1).upper(), tex(ms.group(2)))); continue
            if s.startswith("*(") and s.endswith(")*"): notlar.append(s.strip("*()")); continue
            if cev is not None: notlar.append(s); continue
            kok.append(tex(s.lstrip("*").strip() if s.startswith("* ") else s))
        harf = ""
        if cev:
            mh = re.match(r"^([A-Ea-e])(?:\s|$|\)|\.|,)", cev)
            if mh and len(cev) <= 3 or (mh and sik): harf = mh.group(1).upper()
            elif sik:  # cevap sik metni olarak verilmis
                es = [h for h, x in sik if x.lower().strip(" .") == tex(cev).lower().strip(" .")]
                if len(es) == 1: harf = es[0]
        bos = (not kok or any("boş bırakılmış" in x for x in kok)) and not sik and not cev
        out.append(dict(sinav=bi + 1, yil=YIL[bi], no=n, etiket=etiket, kok=kok, sik=sik, cevap=harf,
                        cevap_metin=tex(cev) if cev else "", notlar=notlar, bos=bos, ham=govde.strip()[:3000]))
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), sorted(collections.Counter(o["yil"] for o in out).items(), key=lambda x: YIL.index(x[0])))
print("bos:", [(o["yil"], o["no"]) for o in out if o["bos"]])
print("siksiz (cevap metni var):", collections.Counter(o["yil"] for o in out if not o["sik"] and o["cevap_metin"]))
print("cevapsiz:", [(o["yil"], o["no"]) for o in out if not o["cevap"] and not o["cevap_metin"] and not o["bos"]])
print("sik sayisi 5 degil:", [(o["yil"], o["no"], len(o["sik"])) for o in out if o["sik"] and len(o["sik"]) != 5])
print("harf yok ama sik var:", [(o["yil"], o["no"], o["cevap_metin"][:40]) for o in out if o["sik"] and not o["cevap"]])
for y in YIL:
    ns = [o["no"] for o in out if o["yil"] == y]
    eksik = sorted(set(range(1, max(ns) + 1)) - set(ns))
    print(y, "max", max(ns), "eksik", eksik)
