# -*- coding: utf-8 -*-
# Veri katmani: <kitap>/sorular.txt ve <kitap>/sunum_harita.txt okunur.
# Soru blogu:   === 1.3 | 2022-23 2024-25*2      (konu basligi | ciktigi sinavlar; *2 = ayni yil iki kayit)
#               S: kok  (ek kok satirlari sik gelene kadar surer)
#               A) sik ...
#               D: B            (dogru harf)      C: ... (sikki olmayan sorunun cevabi)
#               N: not          E: ezber satiri   sonraki satirlar: aciklama paragraflari
import os, re, collections
import ayar
from yazi import YILS
def norm(t): return re.sub(r"[^a-zçğıöşü0-9]", "", t.lower())
def temiz(t): return re.sub(r"\s+", " ", t).strip()
def yil(k): return k.split("#")[0]
D, KUME, A, HARITA = {}, {}, {}, collections.OrderedDict()
SIRA = {}
def _oku():
    say = collections.Counter()
    for blok in ("\n" + open(os.path.join(ayar.KDIZ, "sorular.txt"), encoding="utf-8").read()).split("\n=== ")[1:]:
        sat = blok.strip().split("\n")
        sid, ys = [x.strip() for x in sat[0].split("|")]
        n = sid.split(".")[0]; say[n] += 1
        yl = []
        for y in ys.split():
            m = re.match(r"(.+?)\*(\d+)$", y)
            yl += [m.group(1)] * int(m.group(2)) if m else [y]
        for y in yl:
            assert y in YILS, f"bilinmeyen yil: {y} ({sid})"
        ks = [f"{y}#{n}.{say[n]}.{i}" for i, y in enumerate(yl)]
        k = ks[0]; SIRA[k] = f"{n}/{say[n]}"
        q = dict(kok=[], sik=[], cevap="", cevap_metin="", tablo=[]); a = dict(c="", n="", e="", par=[])
        for l in sat[1:]:
            l = l.strip()
            if not l: continue
            if l.startswith("S: "): q["kok"].append(l[3:])
            elif re.match(r"^[A-F]\) ", l): q["sik"].append((l[0], l[3:].strip()))
            elif re.match(r"^D: [A-F]$", l): q["cevap"] = l[3:].strip()
            elif l.startswith("C: "): q["cevap_metin"] = l[3:].strip()
            elif l.startswith("N: "): a["n"] = l[3:].strip()
            elif l.startswith("E: "): a["e"] = l[3:].strip()
            elif not q["cevap"] and not q["cevap_metin"] and not q["sik"]: q["kok"].append(l)
            else: a["par"].append(l)
        for x in ks: D[x] = dict(q, yil=yil(x))
        KUME[k] = ks; A[k] = a; HARITA.setdefault(sid, []).append(k)
_oku()
def dogru_metin(q, c=None):
    c = c or q["cevap"]
    return next((t for h, t in q["sik"] if h == c), q["cevap_metin"])
SUNUM = {}
for l in open(os.path.join(ayar.KDIZ, "sunum_harita.txt"), encoding="utf-8"):
    l = l.strip()
    if l and not l.startswith("#"):
        _s, _d, _e = [x.strip() for x in l.split("|", 2)]; SUNUM[_s] = (_d, _e)
def sunum(sid): return SUNUM.get(sid)
def sid_key(sid): return tuple(int(x) for x in sid.split("."))
def dogrula():
    s = []
    for k, q in ((k, D[k]) for k in KUME):
        if q["sik"] and q["cevap"] not in [h for h, _ in q["sik"]]: s.append(f"cevap harfi yok: {SIRA[k]}")
        if not q["sik"] and not q["cevap_metin"]: s.append(f"cevap yok: {SIRA[k]}")
        if not A[k]["par"]: s.append(f"aciklama yok: {SIRA[k]}")
        if not A[k]["e"]: s.append(f"ezber satiri yok: {SIRA[k]}")
    return s
def _hesap(keys):
    cnt = collections.Counter(); n = 0; en = 0
    for k in keys:
        ks = KUME[k]; n += len(ks); en = max(en, len(ks))
        for x in ks: cnt[yil(x)] += 1
    return dict(cnt), n, len(keys), en
def ayak(sid): return _hesap(HARITA.get(sid, []))
def ayak_bolum(n): return _hesap([k for sid, ks in HARITA.items() if sid.split(".")[0] == str(n) for k in ks])
def ayak_hepsi(): return _hesap([k for ks in HARITA.values() for k in ks])
def kumeler_bolum(n):
    return [(sid, sorted(HARITA[sid], key=lambda k: -len(KUME[k])))
            for sid in sorted((s for s in HARITA if s.split(".")[0] == str(n)), key=sid_key)]
def baslik(k, n=64):
    t = temiz(" ".join(D[k]["kok"])).replace("*", "")
    t = re.sub(r"^(Aşağıdakilerden hangisi\s*|Aşağıdaki)\s*", "", t)
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"
