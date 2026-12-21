# -*- coding: utf-8 -*-
# Sinavda sorulan bilgiyi metinde ==vurgu== ile isaretler.
#   python3 -I isaretle.py oner [bolum...]   -> eslesme raporu (dosya degismez)
#   python3 -I isaretle.py uygula            -> icerik/bNN.txt dosyalarina == isaretlerini yazar
# Her soru kumesi (veri.KUME) icin, kumenin bulundugu bolumdeki en iyi eslesen cumle/satir secilir.
# Elle duzeltme: isaret_duzelt.txt  ("kume_anahtari | metin parcasi"  ya da  "kume_anahtari | -")
import os, re, sys, math, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import veri
from yazi import tr_lower

HERE = os.path.dirname(os.path.abspath(__file__))
ICERIK = os.path.join(HERE, "icerik")
DUZELT = os.path.join(HERE, "isaret_duzelt.txt")
BLOKLAR = {"KAVRAMLAR", "MIT", "OZET"}
ATLA_DIREKTIF = {"KANCA", "HEDEF", "SEKIL", "SORULAR", "BOLUMGRAFIK", "SAYFA", "BOSLUK"}
STOP = set("""için olan gibi daha çok kadar sonra önce olarak ancak fakat ise bile diye yani bunu buna bunun bunlar olur olup değil yoktur vardır
hangi nasıl neden çünkü veya ayrıca bazı göre kendi bütün tüm böylece gerek gerekir yapar yapan eden edilir olması olmaz çıkar gelir verilir
kullanılır bulunur görülür denir sayılır aşağıdaki aşağıdakilerden hangisi hangisidir doğru yanlış ifade ifadeler olabilir olabilen vermez
olmayan etmez etmek ettiği olduğu olduğunu olmak bunu şunu onun onlar ilgili ilişkili açıdan ilgili sırasıyla bunların""".split())
KISA_OK = {"h2s", "tsi", "cin", "ors", "aps", "tcbs", "smac", "xld", "dca", "mio", "pcr", "hüs", "eiec", "etec", "epec", "ehec", "eaec",
           "gaba", "atp", "camp", "cgmp", "arb", "stx", "lps", "dec", "t3ss", "gdh", "nhe3", "sgl", "gb3", "treg"}
ABBR = {"sp", "spp", "vs", "örn", "bkz", "dr", "yy", "no", "ml", "kg", "mg", "cm", "mm", "µm", "vb", "vd", "bk", "tl", "yk"}

def temizle(t):
    t = re.sub(r"<sub>(.*?)</sub>", r"\1", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("**", "").replace("*", "").replace("==", "")
    return t

def govde(t):
    t = tr_lower(temizle(t))
    t = t.translate(str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹", "01234567890123456789"))
    out = set()
    for w in re.findall(r"[a-zçğıöşü0-9]+", t):
        if w in KISA_OK: out.add(w); continue
        if len(w) < 4 or w in STOP: continue
        out.add(w[:5])
    return out

def cumleler(t):
    """t icindeki cumle araliklari [(bas, son)]; 'S.' gibi kisaltmalarda bolmez."""
    adaylar = [m for m in re.finditer(r"[.!?]+[”\")\]*]*\s+", t)]
    kes = [0]
    for m in adaylar:
        onceki = re.sub(r"[*]+", "", t[kes[-1]:m.start() + 1])
        tok = re.findall(r"[A-Za-zÇĞİÖŞÜçğıöşü0-9µ]+\.$", onceki)
        if tok:
            w = tok[0][:-1]
            if len(w) == 1 or w.lower() in ABBR: continue
        sonra = re.sub(r"^[*“\"(\[]+", "", t[m.end():m.end() + 6])
        if not sonra or not (sonra[0].isupper() or sonra[0].isdigit()): continue
        kes.append(m.end())
    kes.append(len(t))
    out = []
    for a, b in zip(kes[:-1], kes[1:]):
        s = t[a:b].rstrip()
        if s: out.append((a, a + len(s)))
    return out

def birimler(satirlar, b0, b1):
    """satirlar[b0:b1] icindeki vurgulanabilir birimler: dict(satir, parcalar=[(bas,son)], metin)."""
    B = []; blok = None; tablo_ilk = True; onceki_tablo = False
    for i in range(b0, b1):
        l = satirlar[i]; s = l.strip()
        m = re.match(r"@(\w+)", s)
        if blok:
            if s == f"@/{blok}": blok = None; continue
            if blok == "MIT" and "|" in l:
                k = l.index("|") + 1
                B.append(dict(satir=i, parcalar=[(k, len(l.rstrip()))], metin=l[k:], mit=True))
            continue
        if m and s.startswith("@") and m.group(1) in BLOKLAR and not s.startswith("@/"):
            blok = m.group(1); continue
        if s.startswith("|"):
            if not onceki_tablo: tablo_ilk = True
            onceki_tablo = True
            if s.startswith("|=") or s.startswith("|%"): continue
            if tablo_ilk: tablo_ilk = False; continue            # baslik satiri
            cells = []; pos = 0
            for hc in re.finditer(r"\|", l): pass
            parts = l.split("|")
            off = 0; metin = []
            for j, part in enumerate(parts):
                st = off; off += len(part) + 1
                if j == 0 or not part.strip(): continue
                a = st + (len(part) - len(part.lstrip())); b = st + len(part.rstrip())
                cells.append((a, b)); metin.append(l[a:b])
            if cells: B.append(dict(satir=i, parcalar=cells, metin=" ".join(metin)))
            continue
        onceki_tablo = False
        if not s or s.startswith("#") or s.startswith("%%"): continue
        if m and m.group(1) in ATLA_DIREKTIF: continue
        if m and m.group(1) in {"KLINIK", "DIKKAT", "AKILDA", "BIL"}:
            if "|" not in l: continue
            k = l.index("|") + 1
            govde_t = l[k:]
            if m.group(1) in {"KLINIK", "DIKKAT"}:
                pos = k
                for it in govde_t.split(";;"):
                    a = pos + (len(it) - len(it.lstrip())); b = pos + len(it.rstrip())
                    if b > a:
                        mt = l[a:b]; cs = cumleler(mt)
                        if len(cs) > 1 and len(mt) > 170:      # uzun, cok cumleli madde: cumle cumle birim
                            for ca, cb in cs: B.append(dict(satir=i, parcalar=[(a + ca, a + cb)], metin=mt[ca:cb]))
                        else:
                            B.append(dict(satir=i, parcalar=[(a, b)], metin=mt))
                    pos += len(it) + 2
            else:
                for a, b in cumleler(govde_t):
                    B.append(dict(satir=i, parcalar=[(k + a, k + b)], metin=govde_t[a:b]))
            continue
        if s.startswith("@"): continue
        # duz satir: paragraf, madde, numarali madde, ?? ezber
        bas = 0
        mm = re.match(r"(\s*(?:- |\d+\. |\?\? ))", l)
        if mm: bas = mm.end()
        govde_t = l[bas:]
        for a, b in cumleler(govde_t):
            B.append(dict(satir=i, parcalar=[(bas + a, bas + b)], metin=govde_t[a:b]))
    return B

def bolum_araliklari(satirlar):
    """{sid: (b0, b1)} -- '## n.m' basliklarindan sonraki icerik."""
    bas = [(i, re.match(r"##\s+(\d+\.\d+)\s", l).group(1)) for i, l in enumerate(satirlar) if re.match(r"##\s+\d+\.\d+\s", l)]
    son_bolum = next((i for i, l in enumerate(satirlar) if l.strip() == "@SORULAR"), len(satirlar))
    out = {}
    for j, (i, sid) in enumerate(bas):
        e = bas[j + 1][0] if j + 1 < len(bas) else son_bolum
        out[sid] = (i + 1, e)
    return out

def duzeltmeler():
    d = {}
    if os.path.exists(DUZELT):
        for l in open(DUZELT, encoding="utf-8"):
            l = l.rstrip("\n")
            if not l.strip() or l.startswith("#"): continue
            k, v = [x.strip() for x in l.split("|", 1)]
            d.setdefault(k, []).append(v)
    return d

def hedef_metin(k):
    a = veri.A[k]; q = veri.D[k]
    ilk = (a["par"][0] if a["par"] else "")[:320]
    return " ".join([a["e"], veri.temiz(veri.dogru_metin(q)), ilk])

def eslestir(bolumler=None):
    plan = {}   # dosya -> list((satir, parcalar))
    rapor = []
    dz = duzeltmeler()
    for n in range(1, 12):
        if bolumler and n not in bolumler: continue
        yol = os.path.join(ICERIK, f"b{n:02d}.txt")
        satirlar = open(yol, encoding="utf-8").read().split("\n")
        # onceki vurgulari temizle
        satirlar = [l.replace("==", "") for l in satirlar]
        araliklar = bolum_araliklari(satirlar)
        tum = []
        for sid, (b0, b1) in araliklar.items(): tum += [(sid, u) for u in birimler(satirlar, b0, b1)]
        df = collections.Counter()
        for sid, u in tum:
            u["govde"] = govde(u["metin"]); df.update(u["govde"])
        N = max(len(tum), 1)
        w = lambda s: math.log(1 + N / (1 + df.get(s, 0)))
        secilen = []
        for sid, ks in [(s, k) for s, k in veri.HARITA.items() if s.split(".")[0] == str(n)]:
            if sid not in araliklar: continue
            adaylar = [u for s2, u in tum if s2 == sid or u.get("mit")]
            for k in ks:
                if k in dz:
                    for v in dz[k]:
                        if v == "-": rapor.append((k, 0, "(vurgu yok)", veri.A[k]["e"])); continue
                        bul = [u for u in adaylar if v in u["metin"]] or [u for s2, u in tum if v in u["metin"]]
                        if bul:
                            secilen.append((k, bul[0], 9.9)); rapor.append((k, 9.9, bul[0]["metin"], veri.A[k]["e"]))
                        else:
                            rapor.append((k, -1, "!! duzeltme bulunamadi: " + v, veri.A[k]["e"]))
                    continue
                K = govde(hedef_metin(k))
                if not K: continue
                tw = sum(w(s) for s in K)
                puan = []
                for u in adaylar:
                    ortak = K & u["govde"]
                    if not ortak: continue
                    kapsam = sum(w(s) for s in ortak) / tw
                    kesinlik = sum(w(s) for s in ortak) / max(sum(w(s) for s in u["govde"]), 1e-9)
                    f = kapsam * (0.55 + 0.45 * min(1.0, kesinlik * 2.2))
                    puan.append((f, u, len(ortak)))
                puan.sort(key=lambda x: -x[0])
                if puan and puan[0][0] >= 0.20 and puan[0][2] >= 2:
                    secilen.append((k, puan[0][1], puan[0][0]))
                    rapor.append((k, puan[0][0], puan[0][1]["metin"], veri.A[k]["e"]))
                    if len(puan) > 1 and puan[1][0] >= 0.30 and puan[1][0] >= 0.85 * puan[0][0] and puan[1][1]["satir"] != puan[0][1]["satir"]:
                        secilen.append((k, puan[1][1], puan[1][0]))
                        rapor.append((k, puan[1][0], "(+) " + puan[1][1]["metin"], ""))
                else:
                    rapor.append((k, puan[0][0] if puan else 0, "(eslesme zayif) " + (puan[0][1]["metin"][:80] if puan else ""), veri.A[k]["e"]))
        # satir bazli plan
        satir_plan = collections.defaultdict(set)
        for k, u, f in secilen:
            for p in u["parcalar"]: satir_plan[u["satir"]].add(p)
        plan[n] = (satirlar, satir_plan)
    return plan, rapor

def uygula_satirlar(satirlar, satir_plan):
    for i, parcalar in satir_plan.items():
        l = satirlar[i]
        for a, b in sorted(parcalar, reverse=True):
            l = l[:a] + "==" + l[a:b] + "==" + l[b:]
        satirlar[i] = l
    return satirlar

if __name__ == "__main__":
    kip = sys.argv[1] if len(sys.argv) > 1 else "oner"
    bol = [int(x) for x in sys.argv[2:] if x.isdigit()] or None
    plan, rapor = eslestir(bol)
    if kip == "oner":
        for k, f, m, e in rapor:
            print(f"{k:>11} {f:4.2f} | {e[:62]:<62} || {re.sub(chr(10), ' ', m)[:118]}")
        print(len(rapor), "kume")
    elif kip == "uygula":
        for n, (satirlar, sp) in plan.items():
            yol = os.path.join(ICERIK, f"b{n:02d}.txt")
            yeni = uygula_satirlar(list(satirlar), sp)
            open(yol, "w", encoding="utf-8").write("\n".join(yeni))
        print("uygulandi:", sum(len(sp) for _, sp in plan.values()), "satir")
