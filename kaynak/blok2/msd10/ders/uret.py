# -*- coding: utf-8 -*-
# MSD-10 ders kitabi uretimi (MSD-9 hattinin uyarlamasi).  Kullanim:
#   python3 -I uret.py                 -> tum kitap
#   python3 -I uret.py --bolum 1 2     -> yalniz secili bolumler (hizli deneme; icindekiler yok)
#   python3 -I uret.py --ara N         -> ara surum: 1..N. bolumler + icindekiler + ezber ozeti (test ve Notlar yok)
import sys, os, re, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from yazi import *
from yazi import _yl
import veri
from reportlab.platypus import BaseDocTemplate, PageTemplate, Frame, NextPageTemplate, Image
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.graphics.shapes import Drawing, Rect, String, Line
from reportlab.lib.utils import ImageReader

DOC_TITLE = "Deri, CYBE ve HIV"
DOC_SUB = "Elementer lezyonlar, cinsel yolla bulaşan enfeksiyonlar, sifiliz, HIV/AIDS, Candida, antifungaller, tetrasiklinler, makrolidler ve etik"
DOC_KIND = "Ders kitabı · Dönem 3 · Blok 2 · Modül 10 (MSD-10)"
RUNNING = "MSD-10 · Ders kitabı"
DATE = "Ocak 2027"
BOLUM_ARA = lambda: [PageBreak()]   # bolum basinda ne konur (ilac kitabi bunu CondPageBreak ile degistirir)
BOLUM_AYAK_H = 92                # bolum basi yil grafiginin yuksekligi (ilac kitabi kucultur)
OZET_KUTUSU = True               # bolum sonundaki @OZET kutusu gosterilsin mi (ezber ozetine her durumda girer)
SIFIR_SORU_NOTU = True           # cikmis sorusu olmayan bolumde (2 ve 15) bos grafik yerine kisa not
GORSEL_OLCEK = 1.0               # @GORSEL genislik carpani (200 sayfalik surum kucultur; varsayilan davranis degismez)
YENI_GIRIS = ("Çıkmış sorular konunun yalnızca bir kısmını yoklamış olabilir; bir sonraki sınavda aynı konunun henüz sorulmamış bir noktası gelebilir. "
              "Aşağıdaki sorular, bu bölümde anlatılan ama çıkmış sorularda **hiç sorulmamış** noktalardan yazıldı. "
              "Önce şıklara bakmadan cevabı düşünün; altta her şıkkın neden doğru ya da yanlış olduğu açıklanır.")
OUT = os.environ.get("MSD10_CIKTI") or os.path.join(HERE, "..", "..", "..", "..", "ciktilar", "blok2", "MSD10_Ders_Kitabi_2026-27.pdf")
ICERIK = os.path.join(HERE, "icerik")
GORSEL = os.path.join(HERE, "gorsel")
NBOLUM = 15

# ====================================================================== baglam
class Ctx:
    def __init__(self):
        self.ozet = {}          # bolum -> madde listesi
        self.baslik = {}        # sid -> baslik
        self.cites = set()      # metindeki {atif}'lar
        self.bolum_adlari = {}  # n -> baslik
        self.yeni_no = {}       # bolum -> yeni soru sayaci
        self.sorun = []

# ====================================================================== sekiller
def sekil_getir(ad):
    import glob, importlib
    import sekil
    if not getattr(sekil, "_yuklendi", False):
        for f in sorted(glob.glob(os.path.join(HERE, "sekil_b*.py"))):
            importlib.import_module(os.path.basename(f)[:-3])
        sekil._yuklendi = True
    return sekil.FIG[ad]()

# ====================================================================== bolum ayak izi (cubuk grafik)
def yil_grafigi(counts, w, h):
    d = Drawing(w, h)
    ny = len(veri.YILS)
    mx = max(list(counts.values()) + [1]); bw = w / ny
    taban = 15
    d.add(Line(0, taban, w, taban, strokeColor=RULE, strokeWidth=0.6))
    for i, y in enumerate(veri.YILS):
        c = counts.get(y, 0); bh = (h - taban - 14) * c / mx
        if c:
            d.add(Rect(i * bw + bw * 0.2, taban, bw * 0.6, bh, fillColor=TEAL, strokeColor=None))
        d.add(String(i * bw + bw / 2, taban + bh + 3, str(c) if c else "·", fontName="Sans-Sb", fontSize=8.2, fillColor=INK if c else GREY, textAnchor="middle"))
        d.add(String(i * bw + bw / 2, 4, _yl(y), fontName="Sans", fontSize=6.4, fillColor=GREY, textAnchor="middle"))
    return d

def bolum_ayak(n):
    counts, nsoru, nfark, en = veri.ayak_bolum(n)
    if not nsoru and SIFIR_SORU_NOTU:     # bolumde hic cikmis soru yok (ilac kitabinin bazi bolumleri): bos grafik yerine kisa not
        t0 = Table([[Paragraph(fb(f'<font name="Sans-Sb" size="6.8" color="{HEX(GREY)}">BU BÖLÜMDEN ÇIKAN SORULAR · {NY} SINAV</font>  '
                                  f'<font name="Sans" size="8.4" color="{HEX(GREY)}">Bu bölümden doğrudan soru çıkmadı; yeni sorulara hazırlık ve konuyu bütün olarak öğrenmek için yazıldı.</font>', "sans"),
                              ParagraphStyle("a0", fontName="Sans", fontSize=8.4, leading=11))]], colWidths=[CW])
        t0.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAF8F4")), ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                                ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
        t0.spaceBefore = 2; t0.spaceAfter = 9
        return t0
    sik = []
    for sid, ks in veri.kumeler_bolum(n):
        for k in ks:
            if len(veri.KUME[k]) >= 3: sik.append(k)
    sik = sorted(set(sik), key=lambda k: (-len(veri.KUME[k]), k))[:4]
    sol = [Paragraph(fb(f'<font name="Sans-Sb" size="6.8" color="{HEX(ACC)}">BU BÖLÜMDEN ÇIKAN SORULAR · {NY} SINAV</font>', "sans"), ParagraphStyle("a1", leading=9)),
           Paragraph(fb(f'<font name="Sans-Sb" size="27" color="{HEX(INK)}">{nsoru}</font> <font name="Sans" size="9.4" color="{HEX(INK2)}">soru · {nfark} farklı soru</font>', "sans"), ParagraphStyle("a2", leading=31))]
    if sik:
        sol.append(Paragraph(fb(f'<font name="Sans-Sb" size="6.6" color="{HEX(GREY)}">EN SIK TEKRAR EDENLER</font>', "sans"), ParagraphStyle("a3", leading=10, spaceBefore=3)))
        for k in sik:
            sol.append(Paragraph(fb(f'<font name="Sans-Sb" size="7.8" color="{HEX(ACC)}">{len(veri.KUME[k])}×</font> <font name="Sans" size="7.8" color="{HEX(INK2)}">{html.escape(veri.baslik(k, 52), quote=False)}</font>', "sans"), ParagraphStyle("a4", leading=9.8)))
    t = Table([[sol, yil_grafigi(counts, CW * 0.52 - 10, BOLUM_AYAK_H)]], colWidths=[CW * 0.48, CW * 0.52])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAF8F4")), ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                           ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    t.spaceBefore = 2; t.spaceAfter = 9
    return t

def bolum_bar_grafigi(adlar, sol=168, kes=False):
    """Tum bolumlerin soru sayisi: yatay cubuklar. kes=True: sol kenardan tasan uzun bolum adlari "…" ile kisaltilir (200 sayfalik surum)."""
    satir = 14.5; w = CW; h = satir * len(adlar) + 4
    d = Drawing(w, h)
    sayilar = [veri.ayak_bolum(n)[1] for n in range(1, len(adlar) + 1)]
    mx = max(sayilar + [1])
    for i, n in enumerate(range(1, len(adlar) + 1)):
        y = h - (i + 1) * satir + 2
        c = sayilar[i]
        kisa = adlar[n].split(":")[0].split("?")[0].strip()
        etiket = f"{n}  {kisa}"
        while kes and pdfmetrics.stringWidth(etiket, "Sans", 8.2) > sol - 10 and " " in kisa:   # uzun bolum adi sol kenardan tasmasin
            kisa = kisa.rsplit(" ", 1)[0].rstrip(",;"); etiket = f"{n}  {kisa}…"
        d.add(String(sol - 8, y + 3.4, etiket, fontName="Sans", fontSize=8.2, fillColor=INK, textAnchor="end"))
        bw = (w - sol - 36) * c / mx
        d.add(Rect(sol, y, bw, 10, fillColor=TEAL, strokeColor=None, rx=2, ry=2))
        d.add(String(sol + bw + 5, y + 2.2, str(c), fontName="Sans-Sb", fontSize=8.4, fillColor=INK))
    return d

# ====================================================================== soru kartlari
def kart(k):
    a = veri.A[k]; ks = veri.KUME[k]; q = veri.D[k]
    c = a["c"] or q["cevap"]; acik = c.startswith("@"); n = len(ks)
    ks_k = sorted(ks, key=lambda x: veri.YILS.index(veri.yil(x)))
    col = HEX(ACC) if n >= 3 else (HEX(GOLD) if n == 2 else "#8A8F98")
    bas = fb(f'<font name="Sans-Sb" size="8.6" color="{HEX(INK)}">{veri.kisa(k)}</font>  '
             f'<font name="Sans-Sb" size="6.6" color="white" backColor="{col}"> {n} KEZ </font>', "sans")
    meta = "Çıktığı sınavlar: " + " · ".join(veri.kisa(x) for x in ks_k)
    rows = [Paragraph(bas, ParagraphStyle("kh", leading=11)), Paragraph(mk(meta, "sans"), ST["cMeta"])]
    rows.append([Paragraph(mk(veri.temiz(x), "serif"), ST["cStem"]) for x in q["kok"]])
    if q.get("tablo"):           # soru kokundeki tablo (previa-ablasyo bosluk doldurma)
        tq = table(q["tablo"][0], q["tablo"][1:], total=CW - 24)
        rows.append(tq)
    ref = ""
    if q["sik"] and not acik:
        op = []
        for h, t in q["sik"]:
            ok = (h == c)
            op.append(Paragraph(mk(f"**{h})** " + veri.temiz(t) + (" ✓" if ok else ""), "serif"), ST["cOptOk" if ok else "cOpt"]))
        rows.append(op)
        ref = veri.norm(veri.dogru_metin(q, c))
    else:
        cevap = c[1:].strip() if acik else veri.temiz(q["cevap_metin"] or c)
        rows.append([Paragraph(mk("**Cevap:** " + cevap, "serif"), ST["cOptOk"])])
        ref = veri.norm(cevap)
    var = []
    for x in ks[1:]:
        dm = veri.dogru_metin(veri.D[x])
        if dm and veri.norm(dm) != ref:
            var.append(f"{veri.kisa(x)}: **{veri.temiz(dm)}**")
    o = []
    if var: o.append("Diğer yıllarda doğru cevap: " + "; ".join(var) + ".")
    if a["n"]: o.append(a["n"])
    if o: rows.append(Paragraph(mk(" ".join(o), "serif"), ST["cVar"]))
    par = a["par"]
    for j, p in enumerate(par):
        if j == 0 and not p.startswith("**"):
            p = re.sub(r"^(.+?\.)( |$)", r"**\1** ", p, count=1)
        rows.append(Paragraph(mk(p, "serif"), ST["cBody"]))
    t = Table([[r] for r in rows], colWidths=[CW])
    m = len(rows)
    sty = [("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FBF9F5")), ("BOX", (0, 0), (-1, -1), 0.4, RULE),
           ("LINEBEFORE", (0, 0), (0, -1), 3, ACC if n >= 3 else TEAL), ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
           ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
           ("TOPPADDING", (0, 0), (-1, 0), 7), ("BOTTOMPADDING", (0, m - 1), (-1, m - 1), 7),
           ("NOSPLIT", (0, 0), (-1, -1))]
    t.setStyle(TableStyle(sty))
    t.spaceAfter = 7
    return t

def yeni_soru_karti(d, no, etiket=""):
    """Çıkmış sorularda olmayan bir noktadan yazılmış yeni soru: kök, şıklar, doğru şık, her şıkkın açıklaması."""
    bas = fb(f'<font name="Sans-Sb" size="8.6" color="{HEX(INK)}">Yeni soru {no}</font>  '
             f'<font name="Sans-Sb" size="6.6" color="white" backColor="{HEX(TEAL)}"> ÇIKMAMIŞ NOKTA </font>'
             + (f'  <font name="Sans" size="7.4" color="{HEX(GREY)}">{html.escape(etiket, quote=False)}</font>' if etiket else ""), "sans")
    rows = [Paragraph(bas, ParagraphStyle("yh", leading=11))]
    rows.append([Paragraph(mk(x, "serif"), ST["cStem"]) for x in d["kok"]])
    op = []
    for h, t in d["sik"]:
        ok = (h == d["dogru"])
        op.append(Paragraph(mk(f"**{h})** " + t + (" ✓" if ok else ""), "serif"), ST["cOptOk" if ok else "cOpt"]))
    if op: rows.append(op)
    for j, p in enumerate(d["acik"]):
        if j == 0 and not p.startswith("**"):
            p = re.sub(r"^(.+?\.)( |$)", r"**\1** ", p, count=1)
        rows.append(Paragraph(mk(p, "serif"), ST["cBody"]))
    t = Table([[r] for r in rows], colWidths=[CW])
    m = len(rows)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F3F8F8")), ("BOX", (0, 0), (-1, -1), 0.4, RULE),
                           ("LINEBEFORE", (0, 0), (0, -1), 3, TEAL), ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                           ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
                           ("TOPPADDING", (0, 0), (-1, 0), 7), ("BOTTOMPADDING", (0, m - 1), (-1, m - 1), 7),
                           ("NOSPLIT", (0, 0), (-1, -1))]))
    t.spaceAfter = 7
    return t

def yeni_sorulari_ayikla(sat):
    """@YENISORU bloğu: S: kök / A) .. E) şıklar / D: doğru harf / X: açıklama paragrafları (birden çok soru art arda gelebilir)."""
    out = []; cur = None; etk = ""
    for l in sat:
        l = l.strip()
        if l.startswith("T: "):
            etk = l[3:].strip()
        elif l.startswith("S: "):
            cur = dict(kok=[l[3:].strip()], sik=[], dogru="", acik=[], etiket=etk); out.append(cur); etk = ""
        elif cur is None:
            continue
        elif re.match(r"^[A-E]\) ", l): cur["sik"].append((l[0], l[3:].strip()))
        elif l.startswith("D: "): cur["dogru"] = l[3:].strip()
        elif l.startswith("X: "): cur["acik"].append(l[3:].strip())
        elif not cur["sik"] and not cur["acik"]: cur["kok"].append(l)
        elif cur["acik"]: cur["acik"].append(l)
    return out

def sorular_bolumu(n, ctx):
    gruplar = veri.kumeler_bolum(n)
    counts, nsoru, nfark, en = veri.ayak_bolum(n)
    if not nsoru: return []      # 2. ve 15. bolumlerden cikmis soru yok
    out = [TocPara2(f"Çıkmış sorular ve çözümleri · Bölüm {n}", f"sorular{n}"),
           P(f"Bu bölümden {NSINAV}da **{nsoru} soru** çıktı; bunlar **{nfark} farklı soruya** karşılık geliyor. Kartlar konu başlıklarına göre gruplanmıştır. "
             f"Kartın sağ üstündeki rozet sorunun kaç kez sorulduğunu gösterir (**turuncu = 3 ve üzeri**); altında çıktığı bütün sınavlar yazılıdır. "
             f"Her kartta doğru şıkkın ardından çeldiricilerin neden yanlış olduğu açıklanır."), Spacer(1, 4)]
    for sid, ks in gruplar:
        if not ks: continue          # cikmis sorusu olmayan baslik burada gosterilmez
        out.append(Paragraph(mk(f"{sid} · {ctx.baslik.get(sid, '')}", "sans"), ST["h3"]))
        for k in ks:
            out.append(kart(k))
    return out

# ====================================================================== isaretleme cozumleyici
UZUN_TABLO = 0.5 * (PH - TM - BM)   # bundan yuksek tablolar tek parca tutulmaz
UZUN_SATIR = 9                        # bundan cok satirli tablolar da bolunebilir (200 sayfalik surum daha kucuk esik kullanir)

def bagla_basliklar(flow):
    """Basliklari (keepWithNext) hemen ardindan gelen KeepTogether kutusu/tablosuyla birlestirir.
    reportlab keepWithNext'i bir KeepTogether'a baglamaz (_ktAllow), baslik sayfa sonunda yetim kalir;
    bu yuzden baslik zincirini KeepTogether'in icerigine katiyoruz."""
    out = []; i = 0; n = len(flow)
    while i < n:
        j = i; zincir = []
        while j < n and not isinstance(flow[j], KeepTogether) and flow[j].getKeepWithNext():
            zincir.append(flow[j]); j += 1
        if zincir and j < n and isinstance(flow[j], KeepTogether):
            out.append(KeepTogether(zincir + list(flow[j]._content)))
            i = j + 1
        elif zincir and j < n and getattr(flow[j], "_uzun", False):
            # bolunebilir uzun tablo: baslik zinciri + ust satir + ilk satir icin yer yoksa sayfa atla
            tb = flow[j]; gerek = 14
            for f in zincir:
                gerek += f.wrap(CW, 10 ** 6)[1]; f.keepWithNext = 0
            gerek += sum(tb._rowHeights[:2])
            out.append(CondPageBreak(gerek))
            out.extend(zincir)
            i = j     # tablonun kendisi sonraki turda eklenir
        else:
            out.append(flow[i]); i += 1
    return out

def parcala(s, ayr=";;"):
    return [x.strip() for x in s.split(ayr) if x.strip()]

def cites_bul(ctx, s):
    for m in re.finditer(r"\{([^{}]+)\}", s):
        ctx.cites.add(m.group(1).strip())

def parse(lines, ctx, hedef_bolum=None):
    flow = []; i = 0; liste = None
    chap = None
    def flush():
        nonlocal liste
        if liste:
            tur, items = liste
            flow.extend(B(items) if tur == "b" else N(items)); flow.append(Spacer(1, 3))
            liste = None
    def blok(ad):
        nonlocal i
        sat = []
        while i < len(lines) and lines[i].strip() != f"@/{ad}":
            if lines[i].strip(): sat.append(lines[i].rstrip("\n"))
            i += 1
        i += 1
        return sat
    while i < len(lines):
        raw = lines[i].rstrip("\n"); i += 1
        s = raw.strip()
        if not s or s.startswith("%%"):
            flush(); continue
        cites_bul(ctx, s)
        if s.startswith("### "):
            flush(); flow.append(Paragraph(mk(s[4:], "sans"), ST["h3"])); continue
        if s.startswith("## "):
            flush()
            m = re.match(r"##\s+(\d+\.\d+)\s+(.*)", s)
            if not m:
                ctx.sorun.append(f"H2 numarasi yok: {s}"); continue
            sid, title = m.groups(); ctx.baslik[sid] = title
            flow.append(TocPara2(f"{sid} {title}", "s" + sid.replace(".", "_")))
            counts, nsoru, nfark, en = veri.ayak(sid)
            fk = ayak_kutusu(counts, nsoru, nfark, en, veri.sunum(sid)); fk.keepWithNext = 1
            flow.append(fk); continue
        if s.startswith("# "):
            flush()
            num, title, key = [x.strip() for x in s[2:].split("|")]
            chap = num
            if num != "*":
                ctx.bolum_adlari[int(num)] = title
                flow += BOLUM_ARA() + [Paragraph(f"BÖLÜM {num}", ST["h1num"]), TocPara(title, key)]
            else:
                flow += [PageBreak(), TocPara(title, key)]
            continue
        if s.startswith("?? "):
            flush(); flow.append(KeepTogether([ezber(s[3:])])); continue
        if s.startswith("@"):
            flush()
            m = re.match(r"@(\w+)\s*(.*)", s); ad, rest = m.group(1), m.group(2)
            if ad == "KANCA":
                if "||" in rest: txt, src = [x.strip() for x in rest.split("||", 1)]
                else: txt, src = rest, ""
                flow.append(quote(txt, src))
                if chap and chap != "*": flow.append(bolum_ayak(int(chap)))
            elif ad == "HEDEF": flow.append(hedefler(parcala(rest)))
            elif ad == "KAVRAMLAR":
                sat = blok("KAVRAMLAR"); satirlar = []
                for l in sat:
                    cites_bul(ctx, l)
                    t, d = [x.strip() for x in l.split("|", 1)]
                    satirlar.append((t, d))
                flow.append(kavram_tablosu(satirlar, rest or "Başlamadan önce: bu bölümün kavramları"))
            elif ad == "BIL":
                t, d = [x.strip() for x in rest.split("|", 1)]; flow.append(KeepTogether([ilginc(t, d)])); flow.append(Spacer(1, 4))
            elif ad == "KLINIK":
                t, d = [x.strip() for x in rest.split("|", 1)]; flow.append(KeepTogether([klinik(t, parcala(d))])); flow.append(Spacer(1, 4))
            elif ad == "DIKKAT":
                t, d = [x.strip() for x in rest.split("|", 1)]; flow.append(KeepTogether([dikkat(t, parcala(d))])); flow.append(Spacer(1, 4))
            elif ad == "AKILDA":
                t, d = [x.strip() for x in rest.split("|", 1)]; flow.append(KeepTogether([akilda(t, d)])); flow.append(Spacer(1, 4))
            elif ad == "MIT":
                sat = blok("MIT"); flow.append(KeepTogether([mit_gercek([[x.strip() for x in l.split("|", 1)] for l in sat])])); flow.append(Spacer(1, 4))
            elif ad == "OZET":
                sat = blok("OZET"); items = [l.strip()[2:] for l in sat if l.strip().startswith("- ")]
                if chap and chap != "*": ctx.ozet[int(chap)] = items
                if OZET_KUTUSU: flow.append(ozet_kutusu(items))
            elif ad == "SEKIL":
                p = [x.strip() for x in rest.split("|")]
                dr = sekil_getir(p[0]); dr.hAlign = "CENTER"
                parts = [dr] + ([caption(p[1])] if len(p) > 1 and p[1] else [])
                flow.append(KeepTogether(parts)); flow.append(Spacer(1, 4))
            elif ad == "GORSEL":
                # @GORSEL dosya | genislik orani (0-1) | altyazi   -> sunumdan kirpilmis gorsel
                p = [x.strip() for x in rest.split("|")]
                yol = os.path.join(GORSEL, p[0])
                oran = (float(p[1]) if len(p) > 1 and p[1] else 0.62) * GORSEL_OLCEK
                if os.path.exists(yol):
                    iw, ih = ImageReader(yol).getSize()
                    w = CW * oran; h = w * ih / iw
                    mh = (PH - TM - BM) * 0.78
                    if h > mh: h = mh; w = h * iw / ih
                    im = Image(yol, width=w, height=h); im.hAlign = "CENTER"
                    parts = [im] + ([caption(p[2])] if len(p) > 2 and p[2] else [])
                    flow.append(KeepTogether(parts)); flow.append(Spacer(1, 4))
                else:
                    ctx.sorun.append(f"gorsel yok: {p[0]}")
            elif ad == "YENISORULAR":
                # @YENISORULAR  -> bölüm sonu: çıkmış sorularda olmayan noktalardan yeni sorular (başlık + giriş)
                flow.append(TocPara2(f"Yeni sorulara hazırlık · Bölüm {chap}", f"yeni{chap}"))
                flow.append(P(YENI_GIRIS))
                flow.append(Spacer(1, 3))
            elif ad == "YENISORU":
                # @YENISORU etiket / S: kök / A)..E) / D: harf / X: açıklama ... @/YENISORU
                sat = blok("YENISORU")
                for d in yeni_sorulari_ayikla(sat):
                    for x in d["kok"] + [t for _, t in d["sik"]] + d["acik"]: cites_bul(ctx, x)
                    ctx.yeni_no[chap] = ctx.yeni_no.get(chap, 0) + 1
                    flow.append(yeni_soru_karti(d, ctx.yeni_no[chap], d.get("etiket") or rest))
            elif ad == "SORULAR":
                flow += sorular_bolumu(int(chap), ctx)
            elif ad == "BOLUMGRAFIK":
                flow.append(bolum_bar_grafigi(ctx.bolum_adlari or BOLUM_ADLARI))
            elif ad == "SAYFA": flow.append(PageBreak())
            elif ad == "BOSLUK": flow.append(Spacer(1, float(rest or 6)))
            else:
                ctx.sorun.append(f"bilinmeyen yonerge: @{ad}")
            continue
        if s.startswith("|"):
            flush(); rows = []; kap = ""; widths = None
            i -= 1
            while i < len(lines) and lines[i].strip().startswith("|"):
                l = lines[i].strip(); i += 1; cites_bul(ctx, l)
                if l.startswith("|="): kap = l[2:].strip(); continue
                if l.startswith("|%"):
                    pr = [float(x) for x in l[2:].split()]; widths = [CW * x / sum(pr) for x in pr]; continue
                rows.append([c.strip() for c in l.strip("|").split("|")])
            hdr, body = rows[0], rows[1:]
            tb = table(hdr, body, widths=widths)
            yuk = tb.wrap(CW, 10 ** 6)[1]
            if len(body) <= UZUN_SATIR and yuk <= UZUN_TABLO:
                flow.append(KeepTogether([tb] + ([caption(kap)] if kap else []))); flow.append(Spacer(1, 4))
            else:
                tb._uzun = True   # satir sinirlarindan bolunebilir; ust satir her sayfada tekrarlanir
                flow.append(tb)
                if kap: flow.append(caption(kap))
                else: flow.append(Spacer(1, 4))
            continue
        if s.startswith("- "):
            if liste and liste[0] != "b": flush()
            liste = ("b", (liste[1] if liste else []) + [s[2:]]); continue
        m = re.match(r"(\d+)\. (.*)", s)
        if m:
            if liste and liste[0] != "n": flush()
            liste = ("n", (liste[1] if liste else []) + [m.group(2)]); continue
        flush(); par = P(s)
        if s.rstrip().endswith(":") or re.fullmatch(r"\*\*[^*]{3,80}\*\*", s): par.keepWithNext = 1   # giris cumlesi / kalin etiket kendi listesinden ayrilmasin
        flow.append(par)
    flush()
    return bagla_basliklar(flow)

BOLUM_ADLARI = {}

# ====================================================================== sayfa sablonlari
def fit(text, font, size, maxw):
    while pdfmetrics.stringWidth(text, font, size) > maxw and size > 24:
        size -= 2
    return size

def draw_cover(c, doc):
    c.saveState()
    ts = fit(DOC_TITLE, "Serif-Bd", 60, CW)
    c.setFillColor(INK); c.rect(0, 0, PW, PH, stroke=0, fill=1)
    y = PH * 0.47
    for i in range(7, 0, -1):
        c.setFillColor(colors.white); c.setFillAlpha(0.035 + 0.025 * (7 - i))
        c.setFont("Serif-It", ts); c.drawString(LM + 0.15 * cm * i, y + 0.9 * cm + i * 1.5 * cm, tr_lower(DOC_TITLE))
    c.setFillAlpha(1); c.setFillColor(colors.white); c.setFont("Serif-Bd", ts); c.drawString(LM, y, DOC_TITLE)
    c.setFillColor(colors.HexColor("#E7B9A9")); c.setFont("Sans-Md", 13)
    satir, sozler = [""], DOC_SUB.split()        # alt baslik sayfaya sigmazsa iki satira bolunur
    for s in sozler:
        aday = (satir[-1] + " " + s).strip()
        if satir[-1] and pdfmetrics.stringWidth(aday, "Sans-Md", 13) > CW: satir.append(s)
        else: satir[-1] = aday
    for j, s in enumerate(satir): c.drawString(LM, y - 1.05 * cm - j * 0.55 * cm, s)
    ek = (len(satir) - 1) * 0.55 * cm
    c.setFillColor(colors.HexColor("#C9CEE0")); c.setFont("Sans-Lt", 11.5); c.drawString(LM, y - 1.8 * cm - ek, DOC_KIND)
    c.setStrokeColor(colors.HexColor("#E7B9A9")); c.setLineWidth(1.2); c.line(LM, y - 2.45 * cm - ek, LM + 3 * cm, y - 2.45 * cm - ek)
    c.setFont("Sans", 8.5); c.setFillColor(colors.HexColor("#8C93AB")); c.drawString(LM, 1.9 * cm, DATE)
    c.restoreState()

def draw_page(c, doc):
    c.saveState()
    c.setStrokeColor(RULE); c.setLineWidth(0.5); c.line(LM, PH - 1.35 * cm, PW - RM, PH - 1.35 * cm)
    c.setFont("Sans", 7.8); c.setFillColor(GREY)
    c.drawString(LM, PH - 1.15 * cm, RUNNING); c.drawRightString(PW - RM, PH - 1.15 * cm, DATE)
    # açıklama: sarı vurgu = çıkmış sorularda sorulan bilgi
    etk = "çıkmış sorularda sorulan bilgi"
    gen = pdfmetrics.stringWidth(etk, "Sans", 7.4)
    x0 = PW / 2 - (22 + gen) / 2
    c.setFillColor(colors.HexColor(HL_RENK)); c.rect(x0, PH - 1.2 * cm, 16, 8.2, stroke=0, fill=1)
    c.setFillColor(GREY); c.setFont("Sans", 7.4); c.drawString(x0 + 22, PH - 1.15 * cm, etk)
    c.setFont("Sans-Md", 8.5); c.setFillColor(INK); c.drawCentredString(PW / 2, 1.1 * cm, str(doc.page))
    c.restoreState()

class Doc(BaseDocTemplate):
    def __init__(self, fn, **kw):
        BaseDocTemplate.__init__(self, fn, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM, **kw)
        fr = Frame(LM, BM, CW, PH - TM - BM, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate("cover", [fr], onPage=draw_cover), PageTemplate("main", [fr], onPage=draw_page)])
    def afterFlowable(self, f):
        if isinstance(f, (TocPara, TocPara2)):
            self.canv.bookmarkPage(f.toc_key)
            self.canv.addOutlineEntry(re.sub(r"<[^>]+>", "", f.toc_text), f.toc_key, level=f.toc_level)
            self.notify("TOCEntry", (f.toc_level, mk(f.toc_text, "sans"), self.page, f.toc_key))

# ====================================================================== derleme
def oku(ad):
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().split("\n")

def bolum_adlarini_oku(ctx):
    for n in range(1, NBOLUM + 1):
        yol = os.path.join(ICERIK, f"b{n:02d}.txt")
        if os.path.exists(yol):
            ilk = open(yol, encoding="utf-8").readline().strip()
            m = re.match(r"#\s+(\d+)\s*\|\s*(.+?)\s*\|\s*\S+$", ilk)
            if m: ctx.bolum_adlari[int(m.group(1))] = m.group(2)

def main():
    t0 = time.time()
    args = sys.argv[1:]
    secili = None
    if "--bolum" in args:
        secili = [int(x) for x in args[args.index("--bolum") + 1:] if x.isdigit()]
    ara = int(args[args.index("--ara") + 1]) if "--ara" in args else None   # yazim surerken ara teslim
    nbolum = ara or NBOLUM
    ctx = Ctx()
    bolum_adlarini_oku(ctx)
    for p in veri.dogrula(): ctx.sorun.append("veri: " + p)
    story = [NextPageTemplate("main"), PageBreak()]
    tam = secili is None
    if tam:
        toc = TableOfContents(); toc.levelStyles = [ST["toc1"], ST["toc2"]]
        story += [Paragraph("İçindekiler", ST["h1"]), toc]
        if os.path.exists(os.path.join(ICERIK, "giris.txt")):
            story += parse(oku("giris.txt"), ctx)
    for n in (range(1, nbolum + 1) if tam else secili):
        yol = os.path.join(ICERIK, f"b{n:02d}.txt")
        if os.path.exists(yol):
            story += parse(oku(f"b{n:02d}.txt"), ctx)
        else:
            ctx.sorun.append(f"bolum dosyasi yok: b{n:02d}.txt")
    if tam:
        import son
        if ara: son.NBOLUM = ara; story += son.ezber_ozeti(ctx)
        else: story += son.parcalar(ctx, parse)
    doc = Doc(os.path.abspath(OUT) if tam else os.environ.get("MSD10_DENEME", os.path.join(os.path.dirname(os.path.abspath(OUT)), "deneme_bolum.pdf")), title=DOC_TITLE, author="MSD-10 ders kitabı")
    os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
    doc.multiBuild(story) if tam else doc.build(story)
    for s in ctx.sorun: print("UYARI:", s)
    print(f"tamam: {len(story)} bilesen, {time.time() - t0:.0f} sn ->", os.path.abspath(OUT) if tam else "deneme_bolum.pdf")

if __name__ == "__main__":
    main()
