# -*- coding: utf-8 -*-
# Eski kaynak dosyalarindaki (!Q bloklari) sorulari ders kitabi bicimine cevirir.
# Kullanim: python3 araclar/donustur.py <kitap> <src_dizini>
#   <kitap>/esle.txt:  "NN.k | sid | ezber satiri"   (NN: src dosya no, k: o dosyadaki soru sirasi; YENI sorularda "NN.k | yeni | etiket")
#   Cikmis sorular -> <kitap>/sorular.txt ; yeni sorular -> icerik/bNN.txt icindeki "@YENILER" satirinin yerine
import sys, os, re, glob
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = os.path.join(KOK, sys.argv[1]); SRC = sys.argv[2]
def yil(y):
    y = y.strip(); m = re.match(r"(20\d\d)-20(\d\d)(?:\s*\((\d)\))?$", y)
    if m: return f"{m.group(1)}-{m.group(2)}"
    if y in ("Derleme", "Uygulama"): return y
    raise SystemExit(f"yil? {y}")
def duz(t):
    t = re.sub(r"<[^>]+>", "", t); t = t.replace("DEĞİLDİR", "değildir").replace("YANLIŞTIR", "yanlıştır")
    return t.strip()
def acik(t):
    t = re.sub(r"\b((?:[A-E](?:, | ve ))*[A-E]) (yanlış|doğru)(?=[:;])", r"\1 \2tır" , t)
    t = t.replace("doğrutır", "doğrudur").replace("yanlıştır", "yanlıştır")
    return t
esle = {}
for l in open(os.path.join(K, "esle.txt"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        a, b, c = [x.strip() for x in l.split("|", 2)]; esle[a] = (b, c)
cikti = []; hata = []; yeni = {}
for f in sorted(glob.glob(os.path.join(SRC, "[0-9][0-9]_*.txt"))):
    nn = int(os.path.basename(f)[:2]); t = open(f, encoding="utf-8").read()
    bl = re.split(r"\n\? ", t)[1:]
    for k, b in enumerate(bl, 1):
        sat = b.split("\n"); ys, kok = sat[0].split("|", 1); ys = ys.strip()
        an = f"{nn}.{k}"
        if an not in esle: hata.append(f"esleme yok: {an} {ys} | {kok.strip()[:90]}"); continue
        sid, ez = esle[an]
        if sid == "-": continue
        sik = []; cev = ""; par = []; oner = False
        for l in sat[1:]:
            if l.startswith("* "): sik += re.split(r" · (?=[A-F]\))", l[2:])
            elif l.startswith("+"):
                oner = l.startswith("+~"); x = l.lstrip("+~ ").strip(); m = re.match(r"([A-F])\. ?(.*)", x)
                if m: cev = m.group(1); par.append((f"{cev} " + ("önerilen cevaptır. " if oner else "doğru cevaptır. ")) + m.group(2))
                else: par.append(x)
            elif l.startswith("~ "): par.append(acik(l[2:]))
            elif l.startswith("@") or l.startswith("!") or l.startswith("#") or l.startswith("="): break
        if not cev: hata.append(f"cevap yok: {an} {kok[:60]}")
        kok = [duz(kok)]
        # onculler: "1) ... 2) ..." ayri satir
        g = []
        g += ["S: " + kok[0]] + [duz(s) if re.match(r"[A-F]\) ", s) else s for s in sik] + [f"D: {cev}"]
        if sid == "yeni":
            y = [f"T: {ez}"] + g + ["X: " + p for p in par]; yeni.setdefault(nn, []).append("\n".join(y))
        else:
            yl = []
            for y in ys.split("·"): yl.append(yil(y))
            sira = ["Derleme", "2022-23", "2023-24", "2024-25", "2025-26", "Uygulama"]
            yl = sorted(yl, key=lambda z: sira.index(z) if z in sira else 9)
            if oner: g.append("N: Kayıtta cevap yoktur ya da tartışmalıdır; verilen, önerilen cevaptır (Notlar).")
            cikti.append((sid, nn, k, f"=== {sid} | {' '.join(yl)}\n" + "\n".join(g) + f"\nE: {ez}\n" + "\n".join(par)))
ek = os.path.join(K, "soru_ek.txt")            # elle yazilmis cikmis sorular (sikki olmayan vb.), sorular.txt bicimiyle
if os.path.exists(ek):
    for i, b in enumerate(("\n" + open(ek, encoding="utf-8").read()).split("\n=== ")[1:]):
        cikti.append((b.split("|")[0].strip(), 99, i, "=== " + b.strip()))
key = lambda x: tuple(int(i) for i in x[0].split(".")) + (x[1], x[2])
open(os.path.join(K, "sorular.txt"), "w", encoding="utf-8").write("\n\n".join(x[3] for x in sorted(cikti, key=key)) + "\n")
ekb = {}
e2 = os.path.join(K, "yeni_ek.txt")            # elle yazilmis ek yeni sorular: "### NN" basliklari altinda T:/S:/... bloklari
if os.path.exists(e2):
    for b in open(e2, encoding="utf-8").read().split("### ")[1:]:
        n, g = b.split("\n", 1); ekb.setdefault(int(n), []).append(g.strip())
for p in sorted(glob.glob(os.path.join(K, "icerik", "b[0-9][0-9].txt"))):
    t = open(p, encoding="utf-8").read(); n = int(os.path.basename(p)[1:3])
    kay = [int(x) for x in re.findall(r"^%% kaynak:(.*)$", t, re.M)[0].split()] if "%% kaynak:" in t else [n]
    g = "\n".join("\n".join(yeni.get(x, [])) for x in kay).strip() + "\n" + "\n".join(ekb.get(n, []))
    g = "@YENISORULAR\n@YENISORU\n" + g.strip() + "\n@/YENISORU"
    if "@YENILER" in t: t = t.replace("@YENILER", g)
    else: t = re.sub(r"@YENISORULAR\n.*@/YENISORU", lambda m: g, t, flags=re.S)
    open(p, "w", encoding="utf-8").write(t)
print(f"{len(cikti)} cikmis, {sum(map(len, yeni.values()))} yeni soru"); print("\n".join(hata))
