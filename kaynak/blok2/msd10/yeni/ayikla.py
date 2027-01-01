# MSD-10 cikmis soru md dosyasini yapilandirilmis JSON'a cevirir.
# kullanim (msd10 klasorunden): python3 -I yeni/ayikla.py sorular/MSD10_cikmis.md yeni/sorular.json
# Dosyada uc bicim var: (1) "**N.** kok" + "- A) sik" + "> **Doğru Şık:** X" (2026, 2024-25, 2023-24, 2022-23, 2019)
#                       (2) "N. kok -> **cevap**" (2021-22)   (3) "- kok **Cevap: ...**" (2021)
import re, sys, json, collections
t = open(sys.argv[1], encoding="utf-8").read()
YIL = ["2026", "2024-25", "2023-24", "2022-23", "2021-22", "2021", "2019"]      # dosyadaki ## sirasi
SUP = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")
def tex(s):
    s = re.sub(r"\$(.+?)\$", lambda m: m.group(1), s); s = re.sub(r"\\text\{(.*?)\}", r"\1", s)
    for a, b in (("^\\circ", "°"), ("\\circ", "°"), ("\\times", "×"), ("\\%", "%"), ("\\geq", "≥"), ("\\leq", "≤"), ("\\ge", "≥"), ("\\le", "≤"),
                 ("\\mu", "µ"), ("\\alpha", "α"), ("\\beta", "β"), ("\\gamma", "γ"), ("\\rightarrow", "→")):
        s = s.replace(a, b)
    s = re.sub(r"\^\{([0-9+\-]+)\}", lambda m: m.group(1).translate(SUP), s)
    s = re.sub(r"\^([0-9+\-])", lambda m: m.group(1).translate(SUP), s)
    return s.replace("{", "").replace("}", "").replace("\\", "").strip()
bloklar = re.split(r"\n## ", "\n" + t)[1:]
assert len(bloklar) == len(YIL), len(bloklar)
SIK = re.compile(r"^-\s+(?:\*\*)?([A-Ea-e])[).](?:\*\*)?\s*(.*)$")
CEV = re.compile(r"^>?\s*\*\*(?:Doğru [Şş]ık|Cevap|Doğru [Cc]evap|Doğru)\s*:?\s*\*\*\s*:?\s*(.*)$")
out = []
def ekle(bi, n, kok, sik, cev, notlar, tablo, ham):
    harf = ""; cm = tex(cev) if cev else ""
    if cev:
        mh = re.match(r"^([A-Ea-e])(?:\s|$|\)|\.|,)", cev)
        if mh and (len(cev) <= 3 or sik): harf = mh.group(1).upper()
        elif sik:
            es = [h for h, x in sik if x.lower().strip(" .") == cm.lower().strip(" .")]
            if len(es) == 1: harf = es[0]
    out.append(dict(sinav=bi + 1, yil=YIL[bi], no=n, etiket="", kok=[k for k in kok if k], sik=sik, cevap=harf, cevap_metin=cm,
                    notlar=notlar, tablo=tablo, bos=(not kok and not sik), ham=ham.strip()[:3000]))
for bi, blok in enumerate(bloklar):
    y = YIL[bi]
    if y == "2021-22":
        for m in re.finditer(r"^(\d+)\.\s+(.*?)\s*->\s*\*\*(.*?)\*\*\s*$", blok, re.M):
            ekle(bi, int(m.group(1)), [tex(m.group(2))], [], m.group(3).strip(), [], [], m.group(0))
        continue
    if y == "2021":
        for n, m in enumerate(re.finditer(r"^-\s+(.*?)\s*\*\*Cevap:\s*(.*?)\*\*\s*$", blok, re.M), 1):
            ekle(bi, n, [tex(m.group(1))], [], m.group(2).strip(), [], [], m.group(0))
        continue
    for m in re.finditer(r"^\*\*(\d+)\.\*\*\s*(.*?)(?=^\*\*\d+\.\*\*|^---|\Z)", blok, re.S | re.M):
        n, govde = int(m.group(1)), m.group(2)
        kok, sik, cev, notlar, tablo = [], [], None, [], []
        for l in govde.split("\n"):
            s = l.strip()
            if not s or s == "---": continue
            mc = CEV.match(s)
            if mc: cev = mc.group(1).strip().strip("* "); continue
            ms = SIK.match(s)
            if ms and cev is None: sik.append((ms.group(1).upper(), tex(ms.group(2)))); continue
            if cev is not None or s.startswith(">"): notlar.append(s.lstrip("> ").strip()); continue
            if s.startswith("|"):
                if not re.match(r"^\|\s*:?-", s): tablo.append([c.strip().replace("**", "") for c in s.strip("|").split("|")])
                continue
            for nm in re.findall(r"\*\(([^)]*)\)\*", s):
                if re.match(r"Candida ", nm): cev = nm
                else: notlar.append(nm)
            s = re.sub(r"\s*\*\([^)]*\)\*", "", s).strip()
            if s: kok.append(tex(s))
        if (YIL[bi], n) == ("2022-23", 17): cev = "C"; notlar.append("Dosyada cevap yok; ayni soru 2023-24 S12'de C (N. gonorrhoeae) olarak isaretli")
        ekle(bi, n, kok, sik, cev, notlar, tablo, govde)
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), [(y, sum(1 for o in out if o["yil"] == y)) for y in YIL])
print("bos:", [(o["yil"], o["no"]) for o in out if o["bos"]])
print("siksiz:", [(o["yil"], o["no"], o["cevap_metin"][:30]) for o in out if not o["sik"] and o["yil"] not in ("2021", "2021-22")])
print("cevapsiz:", [(o["yil"], o["no"]) for o in out if not o["cevap"] and not o["cevap_metin"]])
print("sik sayisi 5 degil:", [(o["yil"], o["no"], len(o["sik"])) for o in out if o["sik"] and len(o["sik"]) != 5])
print("harf yok ama sik var:", [(o["yil"], o["no"], o["cevap_metin"][:40]) for o in out if o["sik"] and not o["cevap"]])
print("notlu:", [(o["yil"], o["no"], o["notlar"]) for o in out if o["notlar"]])
print("tablolu:", [(o["yil"], o["no"]) for o in out if o["tablo"]])
for y in YIL:
    ns = [o["no"] for o in out if o["yil"] == y]
    print(y, "n", len(ns), "max", max(ns), "eksik", sorted(set(range(1, max(ns) + 1)) - set(ns)), "cift", [k for k, c in collections.Counter(ns).items() if c > 1])
