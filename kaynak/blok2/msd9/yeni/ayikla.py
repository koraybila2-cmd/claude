# MSD-9 cikmis soru md dosyasini yapilandirilmis JSON'a cevirir.
# kullanim (msd9 klasorunden): python3 -I yeni/ayikla.py sorular/MSD9_cikmis.md yeni/sorular.json
import re, sys, json, collections
t = open(sys.argv[1], encoding="utf-8").read()
# dosyadaki ## basliklarinin sirasi (en yeni sinav en ustte)
YIL = ["2026", "2025", "2022-23", "2021-22", "2021", "2019-1", "2019-2"]
def tex(s):
    s = re.sub(r"\$(.+?)\$", lambda m: m.group(1), s); s = re.sub(r"\\text\{(.*?)\}", r"\1", s)
    s = s.replace("^\\circ", "°").replace("\\circ", "°").replace("\\times", "×").replace("\\%", "%").replace("\\ge", "≥").replace("\\le", "≤")
    s = s.replace("\\mu", "µ").replace("\\alpha", "α").replace("\\beta", "β").replace("\\gamma", "γ")
    s = re.sub(r"_\{?(\d)\}?", r"\1", s)            # beta_1 -> beta1 ; temiz() alt simgeye cevirir
    s = s.replace("Ca^{++}", "Ca++").replace("Na^+", "Na+")
    s = s.replace("^{", "").replace("{", "").replace("}", "").replace("\\", "").replace("^", "")
    return s.strip()
bloklar = re.split(r"\n## ", "\n" + t)[1:]
assert len(bloklar) == len(YIL), len(bloklar)
out = []
SIK = re.compile(r"^-\s+(?:\*\*)?([A-E])[).](?:\*\*)?\s*(.*)$")
CEV = re.compile(r"^-\s+\*\*(?:Doğru [Şş]ık|Cevap|Doğru Cevap|Doğru)\s*:?\s*\*\*\s*(.*)$")
for bi, blok in enumerate(bloklar):
    for m in re.finditer(r"^(\d+)\.\s+(.*?)(?=^\d+\.\s|^---|\Z)", blok, re.S | re.M):
        n, govde = int(m.group(1)), m.group(2)
        satirlar = [l.rstrip() for l in govde.split("\n")]
        kok, sik, cev, notlar, tablo = [], [], None, [], []
        etiket = ""
        for l in satirlar:
            s = l.strip()
            if not s or s == "---": continue
            if s.startswith("|"):
                if not re.match(r"^\|\s*:?-", s): tablo.append([c.strip().replace("**", "") for c in s.strip("|").split("|")])
                continue
            mc = CEV.match(s)
            if mc:
                c = mc.group(1).strip()
                nm = re.search(r"\*\((.*?)\)\*", c)
                if nm: notlar.append(nm.group(1)); c = (c[:nm.start()] + c[nm.end():]).strip()
                cev = c.strip("* ").strip(); continue
            ms = SIK.match(s)
            if ms and cev is None:
                sik.append((ms.group(1), tex(ms.group(2)))); continue
            if re.match(r"^-\s+\*\(.*\)\*$", s): notlar.append(s[2:].strip("*() ")); continue
            if cev is not None: notlar.append(s); continue
            s = re.sub(r"\s*\*\(([^)]*)\)\*", lambda mm: (notlar.append(mm.group(1)), "")[1], s)
            me = re.match(r"^\(([^)]{3,40})\)\s*(.*)$", s)
            if not kok and me and not re.search(r"\d", me.group(1)):
                etiket = me.group(1); s = me.group(2)
            if s: kok.append(tex(s))
        harf = ""
        if cev:
            mh = re.match(r"^([A-E])(?:\s|$|\)|\.|,)", cev)
            if mh and (len(cev) <= 3 or sik): harf = mh.group(1)
            elif sik:
                es = [h for h, x in sik if x.lower().strip(" .") == tex(cev).lower().strip(" .")]
                if len(es) == 1: harf = es[0]
        cm = tex(cev) if cev else ""
        if harf and not sik and re.match(r"^[A-E]\)\s*", cm): cm = re.sub(r"^[A-E]\)\s*", "", cm); harf = ""   # sikki olmayan, "B) metin" bicimli cevap
        bos = (not kok or any("okunmuyordu" in x for x in kok)) and not sik
        out.append(dict(sinav=bi + 1, yil=YIL[bi], no=n, etiket=etiket, kok=kok, sik=sik, cevap=harf,
                        cevap_metin=cm, notlar=notlar, tablo=tablo, bos=bos, ham=govde.strip()[:3000]))
json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out), [(y, sum(1 for o in out if o["yil"] == y)) for y in YIL])
print("bos:", [(o["yil"], o["no"]) for o in out if o["bos"]])
print("siksiz (cevap metni var):", collections.Counter(o["yil"] for o in out if not o["sik"] and o["cevap_metin"]))
print("cevapsiz:", [(o["yil"], o["no"]) for o in out if not o["cevap"] and not o["cevap_metin"] and not o["bos"]])
print("sik sayisi 5 degil:", [(o["yil"], o["no"], len(o["sik"])) for o in out if o["sik"] and len(o["sik"]) != 5])
print("harf yok ama sik var:", [(o["yil"], o["no"], o["cevap_metin"][:40]) for o in out if o["sik"] and not o["cevap"]])
print("etiketli:", [(o["yil"], o["no"], o["etiket"]) for o in out if o["etiket"]])
print("notlu:", [(o["yil"], o["no"], o["notlar"]) for o in out if o["notlar"]])
print("tablolu:", [(o["yil"], o["no"]) for o in out if o["tablo"]])
for y in YIL:
    ns = [o["no"] for o in out if o["yil"] == y]
    print(y, "max", max(ns), "eksik", sorted(set(range(1, max(ns) + 1)) - set(ns)))
