# -*- coding: utf-8 -*-
# MSD-7 · 2025-26 çıkmış soruları: çözümlü, özet konu anlatımlı, her sorunun altında geçmiş yıllardaki benzerleriyle.
# Ders kitabı hattını kullanır (yazi.py, uret.parse, veri.py); şerit, bölüm grafiği, sarı vurgu ve SUNUM satırı aynıdır.
#   icerik/coz_giris.txt        giriş (nasıl okunur; @OZETTABLO ve @DIZIN program tarafından doldurulur)
#   icerik/coz_b01..b11.txt     bölümler: "## sid başlık" + özet anlatım + "@SORU 2025-26-N | konu etiketi"
#                               (@SORU satırının hemen altındaki "> " satırları çözüme eklenen paragraflardır)
#   icerik/coz_notlar.txt       Notlar (@SUNUMTABLO: sunumların kapsamadığı sorular)
#   cozum_benzer.txt            her soru için geçmiş yıllardaki benzer sorular (tür + ilişki notu)
# Kullanım:
#   python3 -I uret_cozum.py           -> ciktilar/blok2/MSD7_Cikmis_Sorular_2025-26_Cozumlu.pdf
#   python3 -I uret_cozum.py kontrol   -> eşleme denetimi (kümede cevabı farklı olanlar, eksik/çift sorular)
import sys, os, re, time, difflib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import veri

YIL = "2025-26"
ICERIK = os.path.join(HERE, "icerik")
BOLUMLER = [f"coz_b{n:02d}.txt" for n in range(1, 12)]
OUT = os.path.join(HERE, "..", "..", "..", "..", "ciktilar", "blok2", "MSD7_Cikmis_Sorular_2025-26_Cozumlu.pdf")
SORULAR = sorted([k for k in veri.D if veri.yil(k) == YIL], key=lambda k: int(veri.no(k)))


def oku(ad):
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().split("\n")


# ====================================================================== benzer soru eşlemesi
BAG = {}
for _l in open(os.path.join(HERE, "cozum_benzer.txt"), encoding="utf-8"):
    _l = _l.strip()
    if not _l or _l.startswith("#"):
        continue
    _sol, _tur, _not = [x.strip() for x in _l.split("|", 2)]
    _a, _b = [x.strip() for x in _sol.split(">")]
    BAG.setdefault(f"{YIL}-{_a[1:]}", []).append((_b, _tur, _not))

TUR_SIRA = {"ayni": 0, "kok": 1, "kavram": 2, "sik": 3}
TUR_AD = {"ayni": "AYNI SORU", "kok": "AYNI KÖK · FARKLI CEVAP", "kavram": "AYNI BİLGİ · BAŞKA SORU", "sik": "ORTAK ŞIKLAR"}


def iliskiler(k):
    """[(geçmiş anahtar, tür, not)]: kümedeki geçmiş sorular (yeniden eskiye) + cozum_benzer.txt'deki ekler (dosya sırasıyla)."""
    ek = BAG.get(k, [])
    tanim = {b: (t, n) for b, t, n in ek}
    kume = sorted((x for x in veri.KUME.get(k, []) if x != k), key=lambda x: (-veri.YILS.index(veri.yil(x)), int(veri.no(x))))
    out, gor = [], set()
    for x in kume:
        t, n = tanim.get(x, ("ayni", ""))
        gor.add(x)
        if t != "cikar":
            out.append((x, t, n))
    for b, t, n in ek:
        if b not in gor and t != "cikar":
            out.append((b, t, n)); gor.add(b)
    return sorted(out, key=lambda r: TUR_SIRA[r[1]])


def kok(q):
    return veri.temiz(" ".join(q["kok"]))


def kok_ayni(q, p):
    return difflib.SequenceMatcher(None, veri.norm(kok(q)), veri.norm(kok(p))).ratio() >= 0.75


def cevap_harfi(x):
    a = veri.A.get(x)
    return (a["c"] if a and a["c"] else "") or veri.D[x]["cevap"]


def cevap_metni(x):
    q = veri.D[x]; c = cevap_harfi(x)
    if c.startswith("@"):
        return c[1:].strip()
    if q["sik"] and c:
        return f"{c}) " + veri.temiz(veri.dogru_metin(q, c))
    return veri.temiz(q["cevap_metin"]) if q["cevap_metin"] else "kayıtta cevap yok"


def fark_notu(q, p):
    if not p["sik"]:
        return "Kayıtta şıklar yok, yalnız cevap var."
    a = [veri.norm(t) for _, t in q["sik"]]; b = [veri.norm(t) for _, t in p["sik"]]
    if a == b:
        return "Birebir aynı."
    if sorted(a) == sorted(b):
        return "Aynı soru; şıkların sırası farklı."
    yeni = [veri.temiz(t) for _, t in p["sik"] if veri.norm(t) not in a]
    return "Aynı kök; o yıl farklı şık: " + "; ".join(yeni[:3]) + "."


def kez(k):
    """(aynı sorunun 7 yıldaki sayısı, aynı kökle farklı cevaplı soru sayısı)"""
    r = iliskiler(k)
    return 1 + sum(1 for x in r if x[1] == "ayni"), sum(1 for x in r if x[1] == "kok")


# ====================================================================== içerik ön taraması: etiketler ve yerleşim
ETIKET, YERLESIM = {}, {}
for _n, _ad in enumerate(BOLUMLER, 1):
    if not os.path.exists(os.path.join(ICERIK, _ad)):
        continue
    for _l in oku(_ad):
        _m = re.match(r"@SORU\s+(\S+)\s*\|\s*(.+)", _l.strip())
        if _m:
            ETIKET[_m.group(1)] = _m.group(2).strip()
            YERLESIM.setdefault(_n, []).append(_m.group(1))


def kontrol():
    sorun = 0
    for k in SORULAR:
        q = veri.D[k]; ref = veri.norm(cevap_metni(k).split(") ", 1)[-1])
        for x, t, n in iliskiler(k):
            if x not in veri.D:
                print("BİLİNMEYEN:", k, x); sorun += 1; continue
            if t == "ayni" and not n:
                dm = veri.norm(cevap_metni(x).split(") ", 1)[-1])
                if dm and dm != ref:
                    print(f"CEVAP FARKLI ({veri.kisa(k)} ~ {veri.kisa(x)}): {cevap_metni(k)}  <>  {cevap_metni(x)}"); sorun += 1
    say = {}
    for ks in YERLESIM.values():
        for k in ks: say[k] = say.get(k, 0) + 1
    for k in SORULAR:
        if say.get(k, 0) != 1:
            print("YERLEŞİM:", k, say.get(k, 0), "kez"); sorun += 1
    for k in say:
        if k not in veri.D:
            print("BİLİNMEYEN SORU:", k); sorun += 1
    print("sorun:", sorun)


# ====================================================================== PDF
def pdf():
    t0 = time.time()
    import uret
    from yazi import (ST, S, P, mk, fb, box, table, ozet_kutusu, TocPara, TocPara2, sunum_etiketi,
                      INK, INK2, ACC, ACC_L, TEAL, TEAL_L, SAND, RULE, GREY, LAV, GOLD, CW, HEX)
    from reportlab.platypus import (Paragraph, Spacer, PageBreak, Table, TableStyle, KeepTogether, CondPageBreak,
                                    NextPageTemplate, Flowable)
    from reportlab.platypus.tableofcontents import TableOfContents
    from reportlab.lib import colors
    from reportlab.lib.units import cm
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY

    uret.DOC_TITLE = "2025-26 Çıkmış Sorular"
    uret.DOC_SUB = "Çözümler, özet konu anlatımı ve geçmiş yıllardaki benzerleri"
    uret.DOC_KIND = "Soru çözümü · Dönem 3 · Blok 2 · Modül 7 (MSD-7)"
    uret.RUNNING = "MSD-7 · 2025-26 çıkmış sorular · Çözümlü"
    uret.DATE = "Aralık 2026"

    S("bStem", fontName="Serif", fontSize=9.9, leading=12.6, textColor=colors.HexColor("#1B1B1B"))
    S("bOpt", fontName="Serif", fontSize=9.3, leading=11.7, leftIndent=13, firstLineIndent=-13)
    S("bOptIn", fontName="Serif", fontSize=9.3, leading=12.2)
    S("bNot", fontName="Serif-It", fontSize=9.6, leading=12.3, textColor=INK2, alignment=TA_LEFT)
    S("bHead", fontName="Sans", fontSize=7.8, leading=10.5, textColor=INK)
    S("bOzet", fontName="Sans", fontSize=8.2, leading=10.8, textColor=INK2)
    S("cozT", fontName="Sans-Sb", fontSize=7.4, leading=9.6, textColor=TEAL)
    S("cozB", fontName="Serif", fontSize=10.4, leading=13.6, alignment=TA_JUSTIFY, allowWidows=0, allowOrphans=0)
    S("ezb", parent=ST["bullet"], fontSize=10.3, leading=13.2, spaceAfter=2.6)

    BADGE_RENK = {"ayni": HEX(ACC), "kok": HEX(GOLD), "kavram": HEX(TEAL), "sik": HEX(INK2)}

    def rozet(metin, renk, boy=6.4):
        return f'<font name="Sans-Sb" size="{boy}" color="white" backColor="{renk}"> {metin} </font>'

    # ------------------------------------------------------------ sayfa numarası (dizin için)
    SAYFA = {}

    class SayfaNo(Flowable):
        def __init__(self, k):
            Flowable.__init__(self); self.k = k
        def wrap(self, aW, aH):
            self.width, self.height = aW, 10.6
            return aW, 10.6
        def draw(self):
            c = self.canv; s = str(SAYFA.get(self.k, ""))
            c.setFont("Sans-Md", 8.3); c.setFillColor(INK)
            c.drawRightString(self.width, 2.6, s)
            if s:
                c.linkRect("", "q" + veri.no(self.k), (0, 0, self.width, self.height), relative=1, thickness=0)

    class Doc(uret.Doc):
        def afterFlowable(self, f):
            uret.Doc.afterFlowable(self, f)
            k = getattr(f, "soru_key", None)
            if k:
                SAYFA[k] = self.page
                self.canv.bookmarkPage("q" + veri.no(k))

    # ------------------------------------------------------------ soru kartı + çözüm + benzerler
    def secenekler(q, c, stil_ok, stil):
        out = []
        for h, t in q["sik"]:
            ok = (h == c)
            out.append(Paragraph(mk(f"**{h})** " + veri.temiz(t) + (" ✓" if ok else ""), "serif"), stil_ok if ok else stil))
        return out

    def soru_karti(k):
        q = veri.D[k]; c = cevap_harfi(k)
        n_ayni, n_kok = kez(k)
        roz = []
        if n_ayni >= 2:
            roz.append(rozet(f"7 YILDA {n_ayni} KEZ", HEX(ACC) if n_ayni >= 3 else HEX(GOLD)))
        else:
            roz.append(rozet("YENİ SORU", "#8A8F98"))
        if n_kok:
            roz.append(rozet(f"+{n_kok} AYNI KÖK", HEX(GOLD)))
        bas = fb(f'<font name="Sans-Sb" size="10.5" color="{HEX(INK)}">SORU {veri.no(k)}</font>'
                 f'<font name="Sans" size="8" color="{HEX(GREY)}">   {YIL} sınavı   </font>' + " ".join(roz), "sans")
        rows = [Paragraph(bas, ParagraphStyle("kh", leading=13))]
        rows.append([Paragraph(mk(veri.temiz(x), "serif"), ST["cStem"]) for x in q["kok"]])
        if q["sik"]:
            rows.append(secenekler(q, c, ST["cOptOk"], ST["cOpt"]))
        t = Table([[r] for r in rows], colWidths=[CW])
        m = len(rows); n_tum = n_ayni
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FBF9F5")), ("BOX", (0, 0), (-1, -1), 0.4, RULE),
                               ("LINEBEFORE", (0, 0), (0, -1), 3, ACC if n_tum >= 3 else TEAL),
                               ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                               ("TOPPADDING", (0, 0), (-1, -1), 2.4), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
                               ("TOPPADDING", (0, 0), (-1, 0), 7), ("BOTTOMPADDING", (0, m - 1), (-1, m - 1), 7),
                               ("NOSPLIT", (0, 0), (-1, -1))]))
        t.soru_key = k; t.spaceBefore = 4; t.spaceAfter = 3
        return t

    def cozum(k, ekler):
        a = veri.A.get(k, {"c": "", "n": "", "e": "", "par": []})
        rows = [Paragraph("ÇÖZÜM", ST["cozT"])]
        for j, p in enumerate(a["par"]):
            if j == 0 and not p.startswith("**"):
                p = re.sub(r"^(.+?\.)( |$)", r"**\1** ", p, count=1)
            rows.append(Paragraph(mk(p, "serif"), ST["cozB"]))
        for p in ekler:
            rows.append(Paragraph(mk(p, "serif"), ST["cozB"]))
        if a["n"]:
            rows.append(Paragraph(mk(a["n"], "serif"), ST["bNot"]))
        t = Table([[r] for r in rows], colWidths=[CW])
        t.setStyle(TableStyle([("LINEBEFORE", (0, 0), (0, -1), 1.6, TEAL), ("LEFTPADDING", (0, 0), (-1, -1), 11),
                               ("RIGHTPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 1.6),
                               ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2)]))
        t.spaceAfter = 5
        return t

    def tam_kayit(q, x, tur, nt):
        c = cevap_harfi(x)
        bas = fb(rozet(TUR_AD[tur], BADGE_RENK[tur]) + f'  <font name="Sans-Sb" size="8.4" color="{HEX(INK)}">{veri.kisa(x)}</font>', "sans")
        hucre = [Paragraph(bas, ST["bHead"])]
        if nt:
            hucre.append(Paragraph(mk(nt, "serif"), ST["bNot"]))
        p = veri.D[x]
        for satir in p["kok"]:
            hucre.append(Paragraph(mk(veri.temiz(satir), "serif"), ST["bStem"]))
        if p["sik"]:
            uzun = max(len(veri.temiz(t)) for _, t in p["sik"]) > 44
            if uzun:
                hucre += secenekler(p, c, ParagraphStyle("bo1", parent=ST["bOpt"], fontName="Serif-Bd", textColor=TEAL), ST["bOpt"])
            else:
                parca = []
                for h, t in p["sik"]:
                    s = f"**{h})** " + veri.temiz(t)
                    parca.append(f'<font color="{HEX(TEAL)}">**{h})** **{veri.temiz(t)}** ✓</font>' if h == c else s)
                hucre.append(Paragraph(mk("    ".join(parca), "serif"), ST["bOptIn"]))
        else:
            hucre.append(Paragraph(mk(f"**Cevap:** {cevap_metni(x)}", "serif"), ParagraphStyle("bo2", parent=ST["bOptIn"], textColor=TEAL)))
        return hucre

    def benzerler(k):
        q = veri.D[k]; rel = iliskiler(k)
        rows = []
        say = {}
        for _, t, _n in rel: say[t] = say.get(t, 0) + 1
        if not rel:
            ozet = f"Önceki altı sınavda (2019-20 → 2024-25) bu soruya benzeyen soru yok; bilgi {YIL}'da ilk kez soruldu."
        else:
            ad = {"ayni": "aynı soru", "kok": "aynı kök, farklı cevap", "kavram": "aynı bilgi, başka soru", "sik": "ortak şıklar"}
            ozet = f"{len(rel)} geçmiş soru: " + ", ".join(f"{say[t]} {ad[t]}" for t in ("ayni", "kok", "kavram", "sik") if t in say) + "."
        rows.append([Paragraph(fb(f'<font name="Sans-Sb" size="7.6" color="{HEX(ACC)}">GEÇMİŞTE BENZER SORULAR</font>'
                                  f'<font name="Sans" size="7.8" color="{HEX(INK2)}">   {ozet}</font>', "sans"), ParagraphStyle("bt", leading=11))])
        tablo, tam = [], []
        for x, t, nt in rel:
            p = veri.D[x]
            if t in ("ayni", "kok") and p["kok"] and kok_ayni(q, p):
                tablo.append((x, t, nt))
            else:
                tam.append((x, t, nt))
        if tablo:
            veri_satir = []
            for x, t, nt in tablo:
                p = veri.D[x]
                notu = nt or fark_notu(q, p)
                if t == "kok" and not nt:
                    notu = "Aynı kök; farklı cevap."
                veri_satir.append([Paragraph(mk(f"**{veri.kisa(x)}**", "sans"), ST["cell"]),
                                   Paragraph(fb(rozet("AYNI" if t == "ayni" else "FARKLI CEVAP", BADGE_RENK[t], 5.8), "sans") + " " + mk(notu, "sans"), ST["cell"]),
                                   Paragraph(mk(f"**{cevap_metni(x)}**", "sans"), ParagraphStyle("cv", parent=ST["cell"], textColor=TEAL))])
            w = CW - 22
            tb = Table([[Paragraph(mk(h, "sans"), ST["cellH"]) for h in ("Sınav", "Ne değişti?", "Doğru cevap")]] + veri_satir,
                       colWidths=[w * 0.15, w * 0.47, w * 0.38], repeatRows=1)
            tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), INK2), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                                    ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                                    ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5),
                                    ("LINEBELOW", (0, 0), (-1, -1), 0.35, RULE), ("BACKGROUND", (0, 1), (-1, -1), colors.white)]))
            rows.append([tb])
        for x, t, nt in tam:
            rows.append([tam_kayit(q, x, t, nt)])
        t = Table(rows, colWidths=[CW])
        sty = [("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#F7F4EC")), ("LINEBEFORE", (0, 0), (0, -1), 3, GOLD),
               ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
               ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
               ("TOPPADDING", (0, 0), (-1, 0), 6), ("BOTTOMPADDING", (0, 0), (-1, 0), 3)]
        for i in range(2 if tablo else 1, len(rows)):
            sty.append(("LINEABOVE", (0, i), (-1, i), 0.35, RULE))
        t.setStyle(TableStyle(sty))
        t.spaceAfter = 14
        return t

    def soru_blogu(k, ekler):
        if k not in veri.D:
            return [P(f"**{k}**: soru kayıtta yok.")]
        return [CondPageBreak(5.5 * cm), soru_karti(k), cozum(k, ekler), benzerler(k)]

    # ------------------------------------------------------------ giriş tabloları
    def ozet_tablo(ctx):
        rows = []
        top = [0, 0, 0, 0]
        for n in range(1, 12):
            ks = YERLESIM.get(n, [])
            if not ks: continue
            once = sum(1 for k in ks if kez(k)[0] >= 2)
            kok_ = sum(1 for k in ks if kez(k)[0] == 1 and kez(k)[1])
            yeni = len(ks) - once - kok_
            top = [top[0] + len(ks), top[1] + once, top[2] + kok_, top[3] + yeni]
            rows.append([f"{n}. {ctx.bolum_adlari.get(n, '').split(':')[0].split('?')[0]}", str(len(ks)), str(once), str(kok_), str(yeni),
                         ", ".join("S" + veri.no(k) for k in sorted(ks, key=lambda k: int(veri.no(k))))])
        rows.append(["**Toplam**", f"**{top[0]}**", f"**{top[1]}**", f"**{top[2]}**", f"**{top[3]}**", ""])
        tb = table(["Bölüm", "Soru", "Aynısı daha önce soruldu", "Kökü soruldu, cevap farklı", "Yeni", "Sorular"], rows,
                   widths=[CW * 0.30, CW * 0.07, CW * 0.13, CW * 0.13, CW * 0.07, CW * 0.30])
        return [tb, Spacer(1, 6)], top

    def dizin():
        rows = []
        for k in SORULAR:
            n_ayni, n_kok = kez(k)
            sayi = f"{n_ayni}×" + (f" (+{n_kok})" if n_kok else "")
            rows.append([f"**S{veri.no(k)}**", ETIKET.get(k, veri.baslik(k, 50)), cevap_harfi(k), sayi, SayfaNo(k)])
            if veri.no(k) == "7":
                rows.append(["**S8**", "Kayıtta yok: soru metni kaynak dosyaya aktarılmamış", "–", "–", ""])
        tb = table(["Soru", "Konu ve doğru cevap", "Şık", "7 yılda", "Sayfa"], rows,
                   widths=[CW * 0.08, CW * 0.68, CW * 0.06, CW * 0.10, CW * 0.08])
        return [tb]

    def sunum_tablo():
        sira = {"yok": 0, "okunamadi": 1, "kismen": 2}
        rows = []
        for k in SORULAR:
            sid = veri.BOLUM_OF.get(k)
            d = veri.SUNUM.get(sid) if sid else None
            if not d or d[0] == "var": continue
            rows.append((sira.get(d[0], 3), int(veri.no(k)),
                         [f"**S{veri.no(k)}**", ETIKET.get(k, ""), sid, {"yok": "Sunumda yok", "okunamadi": "Okunamadı", "kismen": "Kısmen"}[d[0]], d[1]]))
        rows.sort()
        return [table(["Soru", "Konu", "Başlık", "Durum", "Açıklama"], [r[2] for r in rows],
                      widths=[CW * 0.07, CW * 0.38, CW * 0.08, CW * 0.13, CW * 0.34])]

    def kitap_ozeti(n):
        yol = os.path.join(ICERIK, f"b{n:02d}.txt")
        if not os.path.exists(yol): return []
        sat = oku(f"b{n:02d}.txt"); out = []; ic = False
        for l in sat:
            s = l.strip()
            if s.startswith("@OZET"): ic = True; continue
            if s == "@/OZET": ic = False; continue
            if ic and s.startswith("- "): out.append(s[2:].replace("==", ""))
        return out

    def ezber(ctx):
        out = [PageBreak(), Paragraph("SON TEKRAR", ST["h1num"]), TocPara("Ezber özeti", "ezber"),
               P(f"Sınavdan önce tek oturumda tekrar için. Her bölümde önce ders kitabının **bölüm özeti**, ardından {YIL} sorularının "
                 "**tek satırlık doğru kalıpları** gelir. Satır başındaki sayı, sorunun 7 yılda kaç kez sorulduğunu gösterir "
                 "(parantezdeki sayı, aynı kökle farklı cevaplı sorulardır).")]
        for n in range(1, 12):
            ks = YERLESIM.get(n, [])
            if not ks: continue
            out.append(TocPara2(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", f"ezber{n}"))
            items = kitap_ozeti(n)
            if items: out += [ozet_kutusu(items), Spacer(1, 4)]
            for k in ks:
                n_ayni, n_kok = kez(k)
                e = veri.A.get(k, {}).get("e") or ("Cevap: " + cevap_metni(k))
                out.append(Paragraph(mk(f"**S{veri.no(k)} · {n_ayni}×{f' (+{n_kok})' if n_kok else ''}** {e}"), ST["ezb"], bulletText="•"))
            out.append(Spacer(1, 4))
        return out

    # ------------------------------------------------------------ içerik işleyici
    def isle(lines, ctx):
        flow, parca, i = [], [], 0
        def bosalt():
            nonlocal parca
            if parca:
                flow.extend(uret.parse(parca, ctx)); parca = []
        while i < len(lines):
            s = lines[i].strip()
            m = re.match(r"@SORU\s+(\S+)", s)
            if m:
                bosalt(); j = i + 1; ekler = []
                while j < len(lines) and lines[j].strip().startswith("> "):
                    ekler.append(lines[j].strip()[2:]); j += 1
                flow += soru_blogu(m.group(1), ekler); i = j; continue
            if s == "@DIZIN":
                bosalt(); flow += dizin(); i += 1; continue
            if s == "@OZETTABLO":
                bosalt(); flow += ozet_tablo(ctx)[0]; i += 1; continue
            if s == "@SUNUMTABLO":
                bosalt(); flow += sunum_tablo(); i += 1; continue
            parca.append(lines[i]); i += 1
        bosalt()
        return flow

    ctx = uret.Ctx()
    uret.bolum_adlarini_oku(ctx)
    story = [NextPageTemplate("main"), PageBreak()]
    toc = TableOfContents(); toc.levelStyles = [ST["toc1"], ST["toc2"]]
    story += [Paragraph("İçindekiler", ST["h1"]), toc]
    story += isle(oku("coz_giris.txt"), ctx)
    for ad in BOLUMLER:
        if os.path.exists(os.path.join(ICERIK, ad)):
            story += isle(oku(ad), ctx)
    story += ezber(ctx)
    if os.path.exists(os.path.join(ICERIK, "coz_notlar.txt")):
        story += isle(oku("coz_notlar.txt"), ctx)

    out = os.path.abspath(OUT)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = Doc(out, title="MSD-7 2025-26 çıkmış sorular: çözümlü", author="MSD-7 soru çözümü")
    doc.multiBuild(story)
    for s in ctx.sorun: print("UYARI:", s)
    eksik = [k for k in SORULAR if k not in SAYFA]
    if eksik: print("UYARI: kitapta olmayan sorular:", ", ".join(veri.kisa(k) for k in eksik))
    print(f"tamam: {len(story)} bilesen, {time.time() - t0:.0f} sn ->", out)


if __name__ == "__main__":
    if sys.argv[1:] == ["kontrol"]:
        kontrol()
    else:
        pdf()
