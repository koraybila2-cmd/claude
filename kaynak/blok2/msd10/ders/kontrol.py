# -*- coding: utf-8 -*-
"""MSD-10 kitabı kalite kontrolleri (tek ev yeniden yapılandırması).

  python3 -I kontrol.py tutarlilik   # harita ↔ başlıklar ↔ sunum_harita tutarlılığı, kümelerin tekilliği
  python3 -I kontrol.py dagilim      # hastalık × bölüm dağınıklık matrisi (tek ev denetimi)
  python3 -I kontrol.py kapsam [N]   # çıkmış soruların doğru cevabındaki terimler evinde (başlığında) geçiyor mu?
  python3 -I kontrol.py bos          # alt başlığı olup kartı/vurgusu/metni çok kısa olanlar
"""
import os, re, sys, collections, glob

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import veri

ICERIK = os.path.join(HERE, "icerik")


def sid_key(sid):
    return tuple(int(x) for x in sid.split("."))


def temizle(t):
    t = re.sub(r"==|\*\*|\*", "", t)
    t = re.sub(r"^@\w+\s*", "", t)
    t = t.replace("|", " ")
    return t


def bolumleri_oku():
    """-> (baslik: {sid: başlık}, metin: {sid: metin}, bolum_metin: {n: metin}, dosya_no: {dosya: n})"""
    baslik, metin, bolum = {}, collections.defaultdict(list), collections.defaultdict(list)
    for yol in sorted(glob.glob(os.path.join(ICERIK, "b[0-9][0-9].txt"))):
        n = int(os.path.basename(yol)[1:3])
        cur = None
        for l in open(yol, encoding="utf-8"):
            s = l.rstrip("\n")
            m = re.match(r"##\s+(\d+\.\d+)\s+(.*)", s)
            if m:
                cur = m.group(1); baslik[cur] = m.group(2)
                metin[cur].append(m.group(2))
                bolum[n].append(m.group(2))
                continue
            if s.startswith("# "):
                cur = None
                continue
            if cur is not None:
                metin[cur].append(temizle(s))
            bolum[n].append(temizle(s))
    return baslik, {k: "\n".join(v) for k, v in metin.items()}, {k: "\n".join(v) for k, v in bolum.items()}


def tutarlilik():
    baslik, metin, _ = bolumleri_oku()
    sorun = 0
    for p in veri.dogrula():
        print("VERİ:", p); sorun += 1
    for sid in sorted(veri.HARITA, key=sid_key):
        if veri.HARITA[sid] and sid not in baslik:
            print(f"HARİTA: {sid} haritada ({len(veri.HARITA[sid])} küme) ama içerikte başlığı yok"); sorun += 1
    for sid in sorted(baslik, key=sid_key):
        if sid not in veri.SUNUM:
            print(f"SUNUM: {sid} başlığı sunum_harita.txt'de yok"); sorun += 1
    for sid in sorted(veri.SUNUM, key=sid_key):
        if sid not in baslik:
            print(f"SUNUM: {sid} sunum_harita.txt'de var ama içerikte başlığı yok"); sorun += 1
    # başlık numaraları sırayla mı
    for yol in sorted(glob.glob(os.path.join(ICERIK, "b[0-9][0-9].txt"))):
        n = int(os.path.basename(yol)[1:3])
        ilk = open(yol, encoding="utf-8").readline()
        m = re.match(r"#\s+(\d+)\s*\|", ilk)
        if not m or int(m.group(1)) != n:
            print(f"DOSYA: {os.path.basename(yol)} ilk satırı bölüm {n} değil: {ilk.strip()}"); sorun += 1
    # alt başlık numaraları: bölümde 1..k kesintisiz mi
    by = collections.defaultdict(list)
    for sid in baslik:
        a, b = sid.split("."); by[int(a)].append(int(b))
    for n, l in sorted(by.items()):
        l.sort()
        if l != list(range(1, len(l) + 1)):
            print(f"NUMARA: bölüm {n} alt başlıkları kesintisiz değil: {l}"); sorun += 1
    print("tutarlılık:", "SORUN YOK" if not sorun else f"{sorun} sorun")


HASTALIKLAR = [
    ("sıtma", r"sıtma|malarya|malaria|plasmodium|anofel|anopheles|artesunat|primakin|klorokin|kinin\b"),
    ("layşmanya", r"layşmanya|leishmania|şark çıbanı|kala-?azar|tatarcık|phlebotom|miltefosin|antimon"),
    ("tripanozoma", r"tripanozom|trypanosom|chagas|uyku hastalığı|tsetse|glossina|triatom|nifurtimoks|benznidazol|suramin|melarsoprol"),
    ("toksoplazma", r"toksoplazma|toxoplasma|spiramisin|pirimetamin|primetamin"),
    ("babesia", r"babesia|babesiyoz"),
    ("amebiyaz/giardia", r"amebiyaz|amip|entamoeba|giardia|trichomonas|trikomonas|metronidazol|tinidazol"),
    ("KKKA", r"kırım|kkka|hyalomma"),
    ("dang/chik/zika", r"dang\b|dengue|chikungunya|zika|sarı humma|aedes"),
    ("hantavirüs", r"hanta"),
    ("riketsiyoz", r"rickettsia|riketsi|tifüs|weil-?felix|orientia|coxiella|q ateşi"),
    ("veba", r"veba|yersinia pestis"),
    ("şarbon", r"şarbon|anthrax|antraks|bacillus anthracis"),
    ("bruselloz", r"bruselloz|brucella|bruselloz"),
    ("tularemi", r"tularemi|francisella"),
    ("Borrelia/Lyme", r"borrelia|lyme|dönek ateş"),
    ("leptospiroz", r"leptospir"),
    ("filarya", r"filarya|filaryaz|wuchereria|brugia|onchocerca|loa loa|dietilkarbamazin"),
    ("şistozomiyaz", r"şistozom|schistosom|bilharz|prazikuantel|praziquantel"),
    ("ekinokokkoz", r"ekinokok|echinococ|kist hidatik|albendazol"),
]


def dagilim():
    _, _, bolum = bolumleri_oku()
    print("hastalık × bölüm (kelime eşleşmesi sayısı; >=4 olanlar)\n")
    for ad, rx in HASTALIKLAR:
        r = re.compile(rx, re.I)
        sayi = {n: len(r.findall(t)) for n, t in bolum.items()}
        yogun = {n: c for n, c in sayi.items() if c >= 4}
        top = sum(sayi.values())
        ev = max(sayi, key=sayi.get) if top else None
        dis = {n: c for n, c in yogun.items() if n != ev}
        satir = "  ".join(f"B{n}:{c}" for n, c in sorted(yogun.items()))
        print(f"{ad:18s} toplam {top:4d}  ev=B{ev}  dağınıklık={len(dis)}  | {satir}")


def kapsam(esik=0.5):
    baslik, metin, _ = bolumleri_oku()
    def kok(w):
        return w[:5]
    def tokenlar(t):
        t = veri.norm  # yalnız norm işlevini kullanmak için
    zayif = []
    for sid in sorted(veri.HARITA, key=sid_key):
        ev = metin.get(sid, "")
        evk = {kok(w) for w in re.findall(r"[a-zçğıöşü0-9]+", ev.lower()) if len(w) >= 4}
        for k in veri.HARITA[sid]:
            q = veri.D[k]; a = veri.A.get(k, {})
            dm = veri.dogru_metin(q, a.get("c") or None) or ""
            ezb = a.get("e", "")
            kaynak = (dm + " " + ezb)
            ws = [w for w in re.findall(r"[a-zçğıöşü0-9]+", kaynak.lower()) if len(w) >= 5]
            if not ws:
                continue
            bulunan = sum(1 for w in ws if kok(w) in evk)
            oran = bulunan / len(ws)
            if oran < esik:
                zayif.append((oran, sid, k, ezb or dm))
    zayif.sort()
    print(f"kapsam eşiği {esik}: {len(zayif)} küme evinde zayıf temsil ediliyor\n")
    for oran, sid, k, e in zayif:
        print(f"{oran:.2f}  {sid:5s} {veri.kisa(k):14s} {e[:110]}")


def bos():
    baslik, metin, _ = bolumleri_oku()
    for sid in sorted(baslik, key=sid_key):
        kelime = len(re.findall(r"\w+", metin.get(sid, "")))
        nk = len(veri.HARITA.get(sid, []))
        print(f"{sid:6s} {baslik[sid][:48]:48s} kelime={kelime:5d}  küme={nk:3d}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "tutarlilik":
        tutarlilik()
    elif a[0] == "dagilim":
        dagilim()
    elif a[0] == "kapsam":
        kapsam(float(a[1]) if len(a) > 1 else 0.5)
    elif a[0] == "bos":
        bos()
    else:
        print(__doc__)
