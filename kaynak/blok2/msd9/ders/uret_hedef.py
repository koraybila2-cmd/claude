# -*- coding: utf-8 -*-
# Öğrenme hedefleri kitabı (Aralık 2026): hocanın “öğrenin ve anlatın” dediği dört konu tek kitapta.
#   1 İlk trimester kanamasının nedenleri · 2 İntrauterin enfeksiyonlar · 3 HSG · 4 Hegar bujisi
# Çıkmış soru yoktur: soru şeridi, bölüm soru grafiği, sarı vurgu, SUNUM satırı, soru kartı ve test bulunmaz.
# MSD-9 ders kitabı hattını (yazi.py, uret.parse, sekil.py) kullanır; ayarlar çalışma anında yamanır, ana kitap etkilenmez.
# İki sürüm vardır; şekiller ortaktır (sekil_hedef.py):
#   güncel sürüm (varsayılan): 2026-27 sunumlarına göre, TORCH ayrıntılı: icerik/hedefg_giris.txt, hedefg_b1..b4.txt, hedefg_son.txt
#   ayrıntılı eski sürüm (36 sayfa; geçen yılki sunumlara göre):          icerik/hedef_giris.txt, hedef_b1..b4.txt, hedef_son.txt
#   (kullanıcının ilk istediği 20 sayfalık sürüm git 5e4eb08’dedir: icerik/hedef20_*.txt)
# Kullanım:
#   python3 -I uret_hedef.py               -> ciktilar/blok2/MSD9_Ogrenme_Hedefleri_2026-27.pdf ; sonda SAYFA n / SAYFA_SINIRI
#   python3 -I uret_hedef.py --ayrintili   -> ciktilar/blok2/MSD9_Ogrenme_Hedefleri_2026-27_Ayrintili_36s.pdf
#   HEDEF_CIKTI=<yol>                      -> çıktı yolunu değiştirir (geliştirirken scratchpad yolu ver)
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import veri

veri.HARITA, veri.SUNUM, veri.BOLUM_OF = {}, {}, {}     # bu kitapta soru eşlemesi yok

ICERIK = os.path.join(HERE, "icerik")
KISA = "--ayrintili" not in sys.argv
SAYFA_SINIRI = 32
ON = "hedefg" if KISA else "hedef"
DOSYALAR = [f"{ON}_giris.txt"] + [f"{ON}_b{n}.txt" for n in range(1, 5)] + [f"{ON}_son.txt"]
OUT = os.environ.get("HEDEF_CIKTI") or os.path.join(HERE, "..", "..", "..", "..", "ciktilar", "blok2",
                                                    "MSD9_Ogrenme_Hedefleri_2026-27" + ("" if KISA else "_Ayrintili_36s") + ".pdf")
SEKIL_OLCEK = {"kanama_akis": 0.86, "bulas_yollari": 0.78, "neden_haritasi": 0.72, "dusuk_turleri": 0.86, "hsg_duzenek": 0.84,
               "hsg_goruntuler": 0.90, "hsg_zaman": 0.95, "hegar_set": 0.80, "hegar_teknik": 0.84,
               "riskli_haftalar": 0.98, "gecis_hasar2": 0.86, "tokso_akis": 0.86, "beyin_kalsifikasyon": 0.78}     # yalnız güncel (sıkı) sürüm


def sikistir():
    """Güncel sürümün yerleşimi: dar kenar boşluğu, küçük punto, sayfa açmayan bölümler, küçültülmüş şekiller."""
    import yazi, uret
    from yazi import ST, cm
    for m in (yazi, uret):
        m.LM = m.RM = 1.6 * cm
        m.TM, m.BM = 1.9 * cm, 1.6 * cm
        m.CW = m.PW - m.LM - m.RM
    for ad, sa in (("body", 4.2), ("bodyL", 4.2), ("bullet", 1.9), ("num", 1.9)):
        st = ST[ad]; st.fontSize, st.leading, st.spaceAfter = 10.6, 13.2, sa
    for ad in ("box", "boxB"): ST[ad].fontSize, ST[ad].leading = 10.2, 12.8
    ST["boxB"].spaceAfter = 0.6
    ST["boxT"].fontSize, ST["boxT"].leading, ST["boxT"].spaceAfter = 9.4, 11.8, 1.5
    for ad in ("cell", "cellB", "cellH"): ST[ad].fontSize, ST[ad].leading = 8.1, 9.9
    ST["cellS"].fontSize, ST["cellS"].leading = 9.9, 12
    c = ST["cap"]; c.fontSize, c.leading, c.spaceBefore, c.spaceAfter = 7.9, 9.7, 2, 5
    ST["h1num"].fontSize, ST["h1num"].leading = 10, 12
    for ad, d in (("h1", (18, 21.5, 2, 6)), ("h2", (12.6, 15.4, 8, 3)), ("h3", (10.6, 13, 5, 2))):
        h = ST[ad]; h.fontSize, h.leading, h.spaceBefore, h.spaceAfter = d
    ST["quote"].fontSize, ST["quote"].leading = 11.2, 14.4

    def daralt(f, ust, alt):        # tablo dolgularını ve dış boşlukları küçült
        def g(*a, **k):
            t = f(*a, **k); n = len(t._cellvalues)
            for satir in t._cellStyles:
                for h in satir:
                    h.topPadding = min(h.topPadding, ust) if h.topPadding < 8 else 5.5
                    h.bottomPadding = min(h.bottomPadding, alt) if h.bottomPadding < 8 else 6
            t.spaceBefore = 3; t.spaceAfter = 5
            return t
        return g
    for ad in ("table", "kavram_tablosu", "mit_gercek"):
        setattr(uret, ad, daralt(getattr(yazi, ad), 2.6, 3.4))
    uret.quote = daralt(yazi.quote, 2, 2)
    yazi._box_table = daralt(yazi._box_table, 1, 1)
    uret.UZUN_TABLO, uret.UZUN_SATIR = 9 * cm, 9        # bölümler yeni sayfadan başlar; tablolar bölünmez
    sg = uret.sekil_getir

    def kucuk(ad):
        d = sg(ad); k = SEKIL_OLCEK.get(ad, 0.88)
        d.scale(k, k); d.width *= k; d.height *= k
        return d
    uret.sekil_getir = kucuk


def oku(ad):
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().split("\n")


def pdf():
    t0 = time.time()
    import uret, sekil_hedef  # noqa: F401  (sekil_hedef: şekilleri sekil.FIG'e kaydeder)
    sekil_hedef.ESKI = not KISA
    if KISA: sikistir()
    from yazi import ST, Paragraph, Spacer, box, mk, TocPara2, TEAL, TEAL_L, ACC, ACC_L, LAV, INK2, ozet_kutusu, ParagraphStyle
    from reportlab.platypus import NextPageTemplate, PageBreak, KeepTogether, CondPageBreak, Table, TableStyle, Flowable
    from reportlab.platypus.tableofcontents import TableOfContents

    uret.DOC_TITLE = "Dört Öğrenme Hedefi"
    uret.DOC_SUB = "İlk trimester kanaması, intrauterin enfeksiyonlar, HSG ve Hegar bujisi"
    uret.DOC_KIND = "Konu anlatımı · Dönem 3 · Blok 2 · Modül 9 (MSD-9)"
    uret.RUNNING = "MSD-9 · Öğrenme hedefleri"
    uret.DATE = "Aralık 2026"
    uret.OZET_KUTUSU = False          # bölüm özetleri yalnız sondaki son tekrar bölümünde
    uret.dikkat = lambda t, items: box("Karıştırmayın · " + t, items, bg=ACC_L, edge=ACC, bullets=True)
    uret.hedefler = lambda items: box("Bu kitabın sonunda", items, bg=LAV, edge=INK2, bullets=True)
    uret.akilda = lambda t, text: box(t, [text], bg=TEAL_L, edge=TEAL)

    def bos(*a, **k):
        s = Spacer(1, 0.1); s.keepWithNext = 1
        return s
    uret.ayak_kutusu = bos
    uret.bolum_ayak = lambda n: Spacer(1, 0.1)

    def draw_page(c, doc):          # üst bilgi: sarı vurgu açıklaması olmadan
        u = uret
        c.saveState()
        c.setStrokeColor(u.RULE); c.setLineWidth(0.5); c.line(u.LM, u.PH - 1.35 * u.cm, u.PW - u.RM, u.PH - 1.35 * u.cm)
        c.setFont("Sans", 7.8); c.setFillColor(u.GREY)
        c.drawString(u.LM, u.PH - 1.15 * u.cm, u.RUNNING); c.drawRightString(u.PW - u.RM, u.PH - 1.15 * u.cm, u.DATE)
        c.setFont("Sans-Md", 8.5); c.setFillColor(u.INK); c.drawCentredString(u.PW / 2, 1.1 * u.cm, str(doc.page))
        c.restoreState()
    uret.draw_page = draw_page

    # Bölünebilir tablo + altyazı: altyazı tablonun son parçasıyla aynı sayfada kalır.
    class TabloKap(Flowable):
        def __init__(self, tb, kap):
            Flowable.__init__(self); self.tb, self.kap = tb, kap
        def wrap(self, aW, aH):
            _, self._th = self.tb.wrap(aW, aH)
            _, self._kh = self.kap.wrap(aW, aH)
            self._ara = max(self.tb.getSpaceAfter(), self.kap.getSpaceBefore())
            self.width, self.height = aW, self._th + self._ara + self._kh
            return self.width, self.height
        def split(self, aW, aH):
            self.wrap(aW, aH)
            p = self.tb.split(aW, aH - self._ara - self._kh)
            return [] if len(p) < 2 else [p[0], TabloKap(p[1], self.kap)]
        def getSpaceBefore(self): return self.tb.getSpaceBefore()
        def getSpaceAfter(self): return self.kap.getSpaceAfter()
        def draw(self):
            self.tb.drawOn(self.canv, 0, self._kh + self._ara)
            self.kap.drawOn(self.canv, 0, 0)

    def bolunebilir(flow):          # 7 ve daha çok satırlı tablolar bölünebilir; dipte 5 cm'den az yer varsa yeni sayfa
        out = []
        for f in flow:
            if isinstance(f, KeepTogether) and f._content and isinstance(f._content[0], Table):
                t = f._content[0]
                if len(t._cellvalues[0]) >= 2 and len(t._cellvalues) - 1 >= 7:
                    _, h = t.wrap(uret.CW, 10000)
                    out.append(CondPageBreak(min(5 * uret.cm, h + 0.8 * uret.cm)))
                    out.append(TabloKap(t, f._content[1]) if len(f._content) == 2 else t)
                    continue
            out.append(f)
        return out

    def basligi_bagla(flow):        # ### + en çok iki paragraf + ardından gelen şekil/tablo aynı sayfada
        out, i = [], 0
        while i < len(flow):
            f = flow[i]
            if isinstance(f, Paragraph) and f.style.name == "h3":
                j = i + 1
                while j < len(flow) and j - i <= 2 and isinstance(flow[j], Paragraph) and flow[j].style.name == "body":
                    j += 1
                if j < len(flow) and isinstance(flow[j], KeepTogether):
                    out.append(KeepTogether(flow[i:j] + list(flow[j]._content))); i = j + 1
                    continue
            out.append(f); i += 1
        return out

    ctx = uret.Ctx()
    story = [NextPageTemplate("main"), PageBreak()]
    toc = TableOfContents()          # içindekiler tek sayfaya sığsın diye satır aralığı daraltılır
    toc.levelStyles = [ParagraphStyle("ht1", parent=ST["toc1"], leading=14.5, spaceBefore=3), ParagraphStyle("ht2", parent=ST["toc2"], leading=13.2, spaceBefore=0, spaceAfter=0)]
    toc.tableStyle = TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                 ("TOPPADDING", (0, 0), (-1, -1), 0.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.6)])
    if KISA:                         # içindekiler: yalnız ana başlıklar, giriş sayfasının başında
        toc.levelStyles = [ParagraphStyle("ht1", parent=ST["toc1"], fontSize=9.4, leading=11.6, spaceBefore=0)]
        class YalnizAna(TableOfContents):      # alt başlıklar yalnız PDF yer imlerinde
            def notify(self, kind, stuff):
                if kind == "TOCEntry" and stuff[0] > 0: return
                TableOfContents.notify(self, kind, stuff)
        ls, ts = toc.levelStyles, toc.tableStyle
        toc = YalnizAna(); toc.levelStyles, toc.tableStyle = ls, ts
    story += [Paragraph("İçindekiler", ST["h1"]), toc]
    for k, ad in enumerate(DOSYALAR):
        fl = uret.parse(oku(ad), ctx)
        if KISA:                     # giriş, kapanış ve Notlar yeni sayfa açmaz
            ara = [Spacer(1, 10)] if k == 0 else [CondPageBreak(6 * uret.cm), Spacer(1, 10)]
            if 0 < k < 5: ara = [PageBreak()]
            fl = [y for f in fl for y in (ara if isinstance(f, PageBreak) else [f])]
            story += fl
        else:
            story += basligi_bagla(bolunebilir(fl))
    # en son: ezber özeti (yalnız bölüm özetleri; soru kalıbı yok)
    story += uret.parse(["# * | Ezber özeti | ezber",
                         "Dört konunun tek oturumda tekrarı. Bir satır yabancı geliyorsa parantezdeki başlığı açıp okuyun."], ctx)
    if KISA:                         # başlık yeni sayfa açmaz; özetler kutu yerine madde listesi
        i = max(j for j, f in enumerate(story) if isinstance(f, PageBreak))
        story[i:i + 1] = [CondPageBreak(6 * uret.cm), Spacer(1, 10)]
        for n in sorted(ctx.ozet):
            story += [CondPageBreak(2.5 * uret.cm), Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari[n]}", "sans"), ST["h3"])] + uret.B(ctx.ozet[n])
    for n in ([] if KISA else sorted(ctx.ozet)):
        story += [KeepTogether([TocPara2(f"Bölüm {n} · {ctx.bolum_adlari[n]}", f"ezber{n}"), ozet_kutusu(ctx.ozet[n])]), Spacer(1, 6)]

    # sayfa sonundan hemen önceki boşluk, dolu sayfada tek başına yeni (boş) sayfa açmasın
    temiz = []
    for f in story:
        if isinstance(f, PageBreak):
            while temiz and type(temiz[-1]) is Spacer: temiz.pop()
        temiz.append(f)
    story = temiz

    out = os.path.abspath(OUT)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = uret.Doc(out, title="Dört öğrenme hedefi: ilk trimester kanaması, intrauterin enfeksiyonlar, HSG, Hegar bujisi", author="MSD-9 öğrenme hedefleri")
    doc.multiBuild(story)
    for s in ctx.sorun: print("UYARI:", s)
    if KISA: print(f"SAYFA {doc.page} / {SAYFA_SINIRI}" + ("" if doc.page <= SAYFA_SINIRI else "  SINIR AŞILDI"))
    print(f"tamam: {len(story)} bilesen, {doc.page} sayfa, {time.time() - t0:.0f} sn ->", out)


if __name__ == "__main__":
    pdf()
