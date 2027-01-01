# -*- coding: utf-8 -*-
# Veri katmani: sorular, kumeler, kart aciklamalari, konu haritasi ve "sinavda bu konu" hesaplari.
import json, os, re, collections
HERE = os.path.dirname(os.path.abspath(__file__))
YENI = os.path.join(HERE, "..", "yeni")
from yazi import YILS, _yl   # kronolojik sinav anahtarlari

SORULAR = json.load(open(os.path.join(YENI, "sorular.json"), encoding="utf-8"))
D = {f"{q['yil']}-{q['no']}": q for q in SORULAR}
AT = json.load(open(os.path.join(YENI, "atama.json"), encoding="utf-8"))
KUME = {a["sorular"][0]: a["sorular"] for a in AT}          # kume anahtari -> kumedeki tum soru anahtarlari
def yil(k): return k.rsplit("-", 1)[0]
def no(k): return k.rsplit("-", 1)[1]
def kisa(k):
    y = yil(k)
    return f"{y.replace('2019-', '2019/')} S{no(k)}"     # 2019/1 S12, 2021-22 S5, 2026 S3
_SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
_SUP = str.maketrans("0123456789+-", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻")
def temiz(t):
    t = t.replace("^\\circ", "°").replace("^circ", "°").replace("$", "")
    t = re.sub(r"_\{?(\d+)\}?", lambda m: m.group(1).translate(_SUB), t)
    t = re.sub(r"\^\{?([0-9+\-]+)\}?", lambda m: m.group(1).translate(_SUP), t)
    return re.sub(r"\s+", " ", t).strip()
def norm(t): return re.sub(r"[^a-zçğıöşü0-9]", "", t.lower())
def dogru_metin(q, c=None):
    c = c or q["cevap"]
    t = next((t for h, t in q["sik"] if h == c), q["cevap_metin"])
    return "" if re.fullmatch(r"[A-E]", t.strip()) else t     # sikki okunamayan soru (2025 S34, S39): metin bilinmiyor

# ---- kart aciklamalari: kart/a*.txt   "=== anahtar", "C:", "N:", "E:", paragraflar
A = {}
_kart = os.path.join(HERE, "kart")
for fn in sorted(os.listdir(_kart)):
    if not (fn.startswith("a") and fn.endswith(".txt")): continue
    for blok in open(os.path.join(_kart, fn), encoding="utf-8").read().split("=== ")[1:]:
        sat = blok.strip().split("\n"); k = sat[0].strip()
        d = dict(c="", n="", e="", l="", par=[])
        for l in sat[1:]:
            if l.startswith("C: "): d["c"] = l[3:].strip()
            elif l.startswith("N: "): d["n"] = l[3:].strip()
            elif l.startswith("E: "): d["e"] = l[3:].strip()
            elif l.startswith("L: "): d["l"] = l[3:].strip()      # bolum grafigindeki "en sik tekrar edenler" etiketi
            elif l.strip(): d["par"].append(l.strip())
        A[k] = d

# ---- konu haritasi: harita.txt   "1.4: anahtar anahtar ..."
HARITA = {}
_hp = os.path.join(HERE, "harita.txt")
if os.path.exists(_hp):
    for l in open(_hp, encoding="utf-8"):
        l = l.split("#")[0].strip()
        if not l: continue
        sid, ks = l.split(":", 1)
        HARITA[sid.strip()] = ks.split()
BOLUM_OF = {k: sid for sid, ks in HARITA.items() for k in ks}

# ---- sunum kapsami: sunum_harita.txt   "sid | durum | etiket"  (durum: var / kismen / yok / okunamadi)
SUNUM = {}
_sp = os.path.join(HERE, "sunum_harita.txt")
if os.path.exists(_sp):
    for l in open(_sp, encoding="utf-8"):
        l = l.strip()
        if not l or l.startswith("#"): continue
        _sid, _d, _et = [x.strip() for x in l.split("|", 2)]
        SUNUM[_sid] = (_d, _et)
def sunum(sid): return SUNUM.get(sid)

def sid_key(sid): return tuple(int(x) for x in sid.split("."))
def dogrula():
    sorun = []
    gor = collections.Counter(k for ks in HARITA.values() for k in ks)
    for k in KUME:
        if gor[k] == 0: sorun.append(f"haritada yok: {k}")
    for k, c in gor.items():
        if k not in KUME: sorun.append(f"bilinmeyen kume: {k}")
        elif c > 1: sorun.append(f"birden fazla bolumde: {k}")
    for k in KUME:
        if k not in A: sorun.append(f"aciklama yok: {k}")
    return sorun

def _hesap(keys):
    cnt = collections.Counter(); n = 0; en = 0
    for k in keys:
        ks = KUME[k]; n += len(ks); en = max(en, len(ks))
        for x in ks: cnt[D[x]["yil"]] += 1
    return dict(cnt), n, len(keys), en
def ayak(sid): return _hesap(HARITA.get(sid, []))
def ayak_bolum(n): return _hesap([k for sid, ks in HARITA.items() if sid.split(".")[0] == str(n) for k in ks])
def ayak_hepsi(): return _hesap([k for ks in HARITA.values() for k in ks])
def kumeler_bolum(n):
    """bolumdeki kumeler: [(sid, [kume anahtarlari])] sid sirasinda, her grup icinde tekrar sayisina gore."""
    out = []
    for sid in sorted((s for s in HARITA if s.split(".")[0] == str(n)), key=sid_key):
        ks = sorted(HARITA[sid], key=lambda k: (-len(KUME[k]), k))
        out.append((sid, ks))
    return out
def baslik(k, n=64):
    if A.get(k, {}).get("l"): return A[k]["l"]
    q = D[k]; t = temiz(" ".join(q["kok"])).replace("*", "")
    t = re.sub(r"^(Klinik Bulgular:\s*|Aşağıdakilerden hangisi\s*|Aşağıdaki)\s*", "", t)
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"
