# -*- coding: utf-8 -*-
# MSD-8 ders kitabi -- 200 sayfalik surum.  Ana hattin (uret.parse, yazi.py, veri.py, son.py) uzerine yalniz yerlesim ayarlari ve
# kompakt kartlar koyar; ilac kitabi ve 440 sayfalik uzun yerlesim bu dosyadan etkilenmez (ayri surec).
#   python3 -I uret_kisa.py                  -> tum kitap (cikti: ciktilar/.../MSD8_Ders_Kitabi_2026-27.pdf)
#   python3 -I uret_kisa.py --bolum 4 5      -> yalniz secili bolumler (deneme; icindekiler yok)
#   MSD8_DENEME=/yol/x.pdf python3 -I uret_kisa.py --bolum 4   -> deneme ciktisinin yolu
#   MSD8_CIKTI=/yol/x.pdf  python3 -I uret_kisa.py             -> tam derlemenin ciktisini baska yere yaz (gelistirme)
# Vurgular: ==sari== = cikmis sorularda sorulan bilgi;  ~~turuncu~~ = henuz cikmamis ama cikma ihtimali yuksek bilgi.
import sys, os, re, time, html
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import uret, veri, son, yazi
from yazi import ST, Paragraph, PageBreak, P, mk, box, TocPara, TocPara2, SAND, GREY, S, fb, HEX, ACC, ACC_L, INK, INK2, LAV, RULE, TEAL, TEAL_L, GOLD, colors, cm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus import NextPageTemplate, Table, TableStyle, CondPageBreak, Spacer, KeepTogether
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics

SAYFA_SINIRI = 200
ICERIK = os.path.join(HERE, "icerik")
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "ciktilar", "blok2", "MSD8_Ders_Kitabi_2026-27.pdf"))
PT = 28.35      # 1 cm

# ====================================================================== geometri ve stiller
def geometri():
    for m in (yazi, uret):
        m.LM = m.RM = 1.45 * cm
        m.TM, m.BM = 1.95 * cm, 1.7 * cm
        m.CW = m.PW - m.LM - m.RM
    uret.UZUN_TABLO = 5.0 * PT          # bundan yuksek tablolar sayfalar arasinda bolunebilir (ust satir tekrarlanir)
    uret.UZUN_SATIR = 4                 # 5 ve daha cok satirli tablolar da bolunebilir (sayfa sonu bosluklarini azaltir)
    uret.BOLUM_ARA = lambda: [CondPageBreak(7 * PT), Spacer(1, 10)]    # bolumler yeni sayfadan baslamaz; sayfanin son 7 cm'sinde basliyorsa alta gecer
    uret.OZET_KUTUSU = False            # bolum ozetleri kitabin sonundaki ezber ozetinde
    uret.SIFIR_SORU_NOTU = True
    uret.BOLUM_AYAK_H = 50
    uret.GORSEL_OLCEK = 0.86
    _bar0 = uret.bolum_bar_grafigi
    uret.bolum_bar_grafigi = lambda adlar: _bar0(adlar, sol=204, kes=True)    # genis etiket sutunu; sigmayan ad kisaltilir
    uret.hedefler = lambda items: Spacer(1, 0.01)      # "Bu bolumun sonunda" kutulari bu surumde yok
    uret.DATE = "Aralık 2026"
    uret.RUNNING = "MSD-8 · Ders kitabı"

def stil_kisa():
    """ParagraphStyle ust stili olusturma aninda kopyalar; bu yuzden alt stiller tek tek ayarlanir."""
    for ad, sa in (("body", 4.0), ("bodyL", 4.0), ("bullet", 1.8), ("num", 1.8)):
        st = ST[ad]; st.fontSize, st.leading, st.spaceAfter = 10.3, 13.0, sa
    ST["bullet"].leftIndent = 13; ST["num"].leftIndent = 15
    for ad in ("box", "boxB"):
        ST[ad].fontSize, ST[ad].leading = 9.8, 12.4
    ST["boxT"].fontSize, ST["boxT"].leading = 9.2, 11.6
    for ad in ("cell", "cellB"):
        ST[ad].fontSize, ST[ad].leading = 7.8, 9.5
    ST["cellH"].fontSize, ST["cellH"].leading = 8.1, 10
    ST["cellS"].fontSize, ST["cellS"].leading = 9.5, 11.7
    ST["cap"].fontSize, ST["cap"].leading, ST["cap"].spaceBefore, ST["cap"].spaceAfter = 7.8, 9.6, 2, 6
    h1 = ST["h1"]; h1.fontSize, h1.leading, h1.spaceBefore, h1.spaceAfter = 17.5, 21, 2, 6
    ST["h1num"].fontSize, ST["h1num"].leading = 10, 12
    h2 = ST["h2"]; h2.fontSize, h2.leading, h2.spaceBefore, h2.spaceAfter = 12.2, 15, 8, 3
    h3 = ST["h3"]; h3.fontSize, h3.leading, h3.spaceBefore, h3.spaceAfter = 10.3, 12.6, 5, 2.2
    q = ST["quote"]; q.fontSize, q.leading = 11, 14.4
    ST["quoteSrc"].fontSize, ST["quoteSrc"].leading = 8, 10
    t1 = ST["toc1"]; t1.fontSize, t1.leading, t1.spaceBefore = 8.8, 10.2, 1.2
    t2 = ST["toc2"]; t2.fontSize, t2.leading = 7.3, 8.0
    # kartlar
    S("kStem", fontName="Serif-Bd", fontSize=9.4, leading=11.5, textColor=colors.HexColor("#1B1B1B"), spaceAfter=1.2)
    S("kOpt", fontName="Serif", fontSize=9.0, leading=11.0, spaceAfter=1.3)
    S("kAns", fontName="Serif", fontSize=9.0, leading=11.1, alignment=TA_JUSTIFY, spaceAfter=0.8, allowWidows=0, allowOrphans=0)
    S("kVar", fontName="Serif-It", fontSize=8.6, leading=10.4, textColor=INK2, spaceAfter=0.8)
    S("kGiris", fontName="Serif", fontSize=9.6, leading=12, spaceAfter=2)
    # kapanis bolumleri
    S("qs", parent=ST["q"], fontSize=9.9, leading=12.1, spaceAfter=1.3)
    S("ans", parent=ST["box"], fontSize=9.5, leading=11.7)
    S("ezb", parent=ST["bullet"], fontSize=8.8, leading=10.6, spaceAfter=1.1, leftIndent=21, bulletIndent=0,
      bulletFontName="Sans", bulletFontSize=6.8, bulletColor=GREY)

# ====================================================================== kompakt kutular, tablolar, alinti
def _box_table_kisa(rows_flow, bg, edge, pad=6, widths=None):
    n = len(rows_flow)
    t = Table([[r] for r in rows_flow], colWidths=[yazi.CW])
    sty = [("BACKGROUND", (0, 0), (-1, -1), bg), ("LEFTPADDING", (0, 0), (-1, -1), pad + 3),
           ("RIGHTPADDING", (0, 0), (-1, -1), pad), ("TOPPADDING", (0, 0), (-1, -1), 1),
           ("BOTTOMPADDING", (0, 0), (-1, -1), 1), ("TOPPADDING", (0, 0), (-1, 0), pad),
           ("BOTTOMPADDING", (0, n - 1), (-1, n - 1), pad)]
    if edge is not None:
        sty.append(("LINEBEFORE", (0, 0), (0, -1), 3, edge))
    if n >= 2:
        sty.append(("NOSPLIT", (0, 0), (-1, 1)))
    t.setStyle(TableStyle(sty))
    t.spaceBefore = 3; t.spaceAfter = 6
    return t

def table_kisa(header, rows, widths=None, bold_first=True, total=None):
    total = total or yazi.CW
    n = len(header)
    rows = [list(r) + [""] * (n - len(r)) for r in rows]
    if widths is None:
        widths = yazi._auto_widths(header, rows, total)
    bf = bold_first and max(len(r[0]) for r in rows) < 46
    data = [[Paragraph(mk(h, "sans"), ST["cellH"]) for h in header]]
    for r in rows:
        data.append([Paragraph(mk(c, "sans"), ST["cellB" if (bf and j == 0) else "cell"]) if isinstance(c, str) else c for j, c in enumerate(r)])
    t = Table(data, colWidths=widths, repeatRows=1)
    sty = [("BACKGROUND", (0, 0), (-1, 0), INK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("LEFTPADDING", (0, 0), (-1, -1), 4.5), ("RIGHTPADDING", (0, 0), (-1, -1), 4.5),
           ("TOPPADDING", (0, 0), (-1, -1), 2.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2),
           ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE)]
    sty += [("BACKGROUND", (0, i), (-1, i), SAND) for i in range(2, len(data), 2)]
    t.setStyle(TableStyle(sty))
    t.spaceBefore = 2; t.spaceAfter = 2
    return t

def kavram_tablosu_kisa(rows, baslik="Başlamadan önce: bu bölümün kavramları"):
    w0 = 3.2 * cm
    data = [[Paragraph(mk(baslik, "sans"), ST["cellH"]), ""]]
    for term, d in rows:
        data.append([Paragraph(mk(term, "sans"), ST["cellB"]), Paragraph(mk(d, "serif"), ST["cellS"])])
    t = Table(data, colWidths=[w0, yazi.CW - w0], repeatRows=1)
    sty = [("BACKGROUND", (0, 0), (-1, 0), TEAL), ("SPAN", (0, 0), (1, 0)), ("VALIGN", (0, 0), (-1, -1), "TOP"),
           ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
           ("TOPPADDING", (0, 0), (-1, -1), 2.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.4),
           ("LINEBELOW", (0, 1), (-1, -1), 0.4, RULE), ("BACKGROUND", (0, 1), (0, -1), TEAL_L)]
    t.setStyle(TableStyle(sty))
    t.spaceBefore = 3; t.spaceAfter = 6
    return t

def quote_kisa(text, src=""):
    rows = [Paragraph(mk(text, "serif"), ST["quote"])]
    if src:
        rows.append(Paragraph(mk(src, "sans"), ST["quoteSrc"]))
    t = Table([[r] for r in rows], colWidths=[yazi.CW])
    t.setStyle(TableStyle([("LINEBEFORE", (0, 0), (0, -1), 2.5, ACC), ("BACKGROUND", (0, 0), (-1, -1), ACC_L),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                           ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 1.5),
                           ("TOPPADDING", (0, 0), (-1, 0), 6), ("BOTTOMPADDING", (0, -1), (-1, -1), 6)]))
    t.spaceBefore = 1; t.spaceAfter = 6
    return t

# ====================================================================== serit (konu basina "Sinavda bu konu")
def ayak_kutusu_kisa(counts, nsoru, nfark, enfazla=0, sunum=None):
    CW = yazi.CW
    etk = yazi.sunum_etiketi(sunum)
    if not nsoru:
        ana = (f'<font name="Sans-Sb" size="6.6" color="{HEX(GREY)}">SINAVDA BU KONU</font>  '
               f'<font name="Sans" size="8" color="{HEX(GREY)}">8 sınavda bu başlıktan soru çıkmadı.</font>' + (f"   {etk}" if etk else ""))
        t0 = Table([[Paragraph(fb(ana, "sans"), ParagraphStyle("ayak0", fontName="Sans", fontSize=8, leading=10))]], colWidths=[CW])
        t0.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAF8F4")), ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                                ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 2.4), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
        t0.keepWithNext = 1; t0.spaceBefore = 0; t0.spaceAfter = 4
        return t0
    wl = 7.6 * PT; wy = (CW - wl) / yazi.NY
    ana = (f'<font name="Sans-Sb" size="6.6" color="{HEX(ACC)}">SINAVDA BU KONU</font>  '
           f'<font name="Sans" size="8.8" color="{HEX(INK)}">8 sınavda <b>{nsoru} soru</b>'
           f'<font size="7.6" color="{HEX(GREY)}"> · {nfark} farklı' + (f' · en sık {enfazla}×' if enfazla > 1 else "") + "</font></font>"
           + (f"<br/>{etk}" if etk else ""))
    left = Paragraph(fb(ana, "sans"), ParagraphStyle("ayakL", fontName="Sans", fontSize=8.8, leading=11))
    top = [left] + [Paragraph(fb(f'<font name="Sans" size="6.2" color="{HEX(GREY)}">{yazi._yl(y)}</font>', "sans"), ParagraphStyle("ayakY", alignment=TA_CENTER, leading=7.4)) for y in yazi.YILS]
    bot = [""]
    for y in yazi.YILS:
        c = counts.get(y, 0)
        col = HEX(ACC) if c else "#B9B5AD"
        bot.append(Paragraph(f'<font name="Sans-Sb" size="9.4" color="{col}">{c if c else "·"}</font>', ParagraphStyle("ayakN", alignment=TA_CENTER, leading=10.6)))
    t = Table([top, bot], colWidths=[wl] + [wy] * yazi.NY)
    sty = [("SPAN", (0, 0), (0, 1)), ("VALIGN", (0, 0), (0, 1), "MIDDLE"), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAF8F4")),
           ("BOX", (0, 0), (-1, -1), 0.5, RULE), ("LEFTPADDING", (0, 0), (0, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 1.6),
           ("BOTTOMPADDING", (0, 0), (-1, -1), 1.6), ("LINEBEFORE", (1, 0), (1, -1), 0.4, RULE)]
    for j, y in enumerate(yazi.YILS, 1):
        if counts.get(y, 0): sty.append(("BACKGROUND", (j, 0), (j, 1), ACC_L))
    t.setStyle(TableStyle(sty))
    t.keepWithNext = 1; t.spaceBefore = 0; t.spaceAfter = 4
    return t

# ====================================================================== kompakt soru kartlari
def _sik_satiri(sik, dogru, esle=None):
    """Siklar tek paragrafta yan yana; dogru sik kalin ve turkuaz."""
    parca = []
    for h, t in sik:
        t = veri.temiz(t) if esle is None else t
        if h == dogru:
            parca.append(f'<font color="{HEX(TEAL)}">' + mk(f"**{h}) {t} ✓**", "serif") + "</font>")
        else:
            parca.append(mk(f"**{h})** {t}", "serif"))
    return "&nbsp;&nbsp; ".join(parca)

def _kart_tablosu(rows, zemin, serit):
    t = Table([[r] for r in rows], colWidths=[yazi.CW])
    m = len(rows)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), zemin), ("BOX", (0, 0), (-1, -1), 0.4, RULE),
                           ("LINEBEFORE", (0, 0), (0, -1), 2.6, serit), ("LEFTPADDING", (0, 0), (-1, -1), 9), ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                           ("TOPPADDING", (0, 0), (-1, -1), 0.8), ("BOTTOMPADDING", (0, 0), (-1, -1), 0.8),
                           ("TOPPADDING", (0, 0), (-1, 0), 4), ("BOTTOMPADDING", (0, m - 1), (-1, m - 1), 4.2),
                           ("NOSPLIT", (0, 0), (-1, -1))]))
    t.spaceAfter = 3.6
    return t

def kart_kisa(k):
    a = veri.A[k]; ks = veri.KUME[k]; q = veri.D[k]
    c = a["c"] or q["cevap"]; acik = c.startswith("@"); n = len(ks)
    ks_k = sorted(ks, key=lambda x: veri.YILS.index(veri.yil(x)))
    col = HEX(ACC) if n >= 3 else HEX(GOLD)
    rozet = (fb(f'<font name="Sans-Sb" size="6.2" color="white" backColor="{col}"> {n} KEZ </font>', "sans") + " ") if n >= 2 else ""
    yil = fb(f' <font name="Sans" size="6.8" color="{HEX(GREY)}">· ' + " · ".join(veri.kisa(x) for x in ks_k) + "</font>", "sans")
    kok = q["kok"]
    rows = []
    for i, x in enumerate(kok):
        metin = mk(veri.temiz(x), "serif")
        if i == 0: metin = rozet + metin
        if i == len(kok) - 1: metin += yil
        rows.append(Paragraph(metin, ST["kStem"]))
    if q["sik"] and not acik:
        rows.append(Paragraph(_sik_satiri(q["sik"], c), ST["kOpt"]))
        ref = veri.norm(veri.dogru_metin(q, c))
    else:
        cevap = c[1:].strip() if acik else veri.temiz(q["cevap_metin"] or c)
        rows.append(Paragraph(f'<font color="{HEX(TEAL)}">' + mk("**Cevap:** " + cevap, "serif") + "</font>", ST["kOpt"]))
        ref = veri.norm(cevap)
    var = []
    for x in ks[1:]:
        dm = veri.dogru_metin(veri.D[x])
        if dm and veri.norm(dm) != ref:
            var.append(f"{veri.kisa(x)}: **{veri.temiz(dm)}**")
    o = []
    if var: o.append("Diğer yıllarda doğru cevap: " + "; ".join(var) + ".")
    if a["n"]: o.append(a["n"])
    if o: rows.append(Paragraph(mk(" ".join(o), "serif"), ST["kVar"]))
    for j, p in enumerate(a["par"]):
        if j == 0 and not p.startswith("**"):
            p = re.sub(r"^(.+?\.)( |$)", r"**\1** ", p, count=1)
        rows.append(Paragraph(mk(p, "serif"), ST["kAns"]))
    return _kart_tablosu(rows, colors.HexColor("#FBF9F5"), ACC if n >= 3 else TEAL)

def yeni_soru_kisa(d, no, etiket=""):
    bas = fb(f'<font name="Sans-Sb" size="8" color="{HEX(INK)}">Yeni soru {no}</font> '
             f'<font name="Sans-Sb" size="6.2" color="white" backColor="{HEX(TEAL)}"> ÇIKMAMIŞ NOKTA </font>'
             + (f' <font name="Sans" size="7" color="{HEX(GREY)}">{html.escape(etiket, quote=False)}</font>' if etiket else ""), "sans")
    rows = [Paragraph(bas, ParagraphStyle("yh", fontName="Sans", fontSize=8, leading=10, spaceAfter=1))]
    for x in d["kok"]:
        rows.append(Paragraph(mk(x, "serif"), ST["kStem"]))
    if d["sik"]:
        rows.append(Paragraph(_sik_satiri(d["sik"], d["dogru"], esle=False), ST["kOpt"]))
    for j, p in enumerate(d["acik"]):
        if j == 0 and not p.startswith("**"):
            p = re.sub(r"^(.+?\.)( |$)", r"**\1** ", p, count=1)
        rows.append(Paragraph(mk(p, "serif"), ST["kAns"]))
    return _kart_tablosu(rows, colors.HexColor("#F3F8F8"), TEAL)

def sorular_bolumu_kisa(n, ctx):
    gruplar = veri.kumeler_bolum(n)
    counts, nsoru, nfark, en = veri.ayak_bolum(n)
    out = [TocPara2(f"Çıkmış sorular ve çözümleri · Bölüm {n}", f"sorular{n}"),
           Paragraph(mk(f"Bu bölümden 8 sınavda **{nsoru} soru** çıktı, **{nfark} farklı soru**. Rozet sorunun kaç kez çıktığını gösterir (**turuncu = 3 ve üzeri**); "
                        f"kartın sonunda doğru şıkkın gerekçesi ve çeldiricilerin neden yanlış olduğu yazılıdır.", "serif"), ST["kGiris"])]
    for sid, ks in gruplar:
        out.append(Paragraph(mk(f"{sid} · {ctx.baslik.get(sid, '')}", "sans"), ST["h3"]))
        for k in ks:
            out.append(kart_kisa(k))
    return out

# ====================================================================== sayfa ustu (iki renkli aciklama)
def draw_page_kisa(c, doc):
    c.saveState()
    LM, RM, PW, PH = uret.LM, uret.RM, uret.PW, uret.PH
    c.setStrokeColor(RULE); c.setLineWidth(0.5); c.line(LM, PH - 1.35 * cm, PW - RM, PH - 1.35 * cm)
    c.setFont("Sans", 7.8); c.setFillColor(GREY)
    c.drawString(LM, PH - 1.15 * cm, uret.RUNNING); c.drawRightString(PW - RM, PH - 1.15 * cm, uret.DATE)
    e1, e2 = "çıkmış sorularda sorulan bilgi", "çıkma ihtimali yüksek bilgi"
    f = lambda s: pdfmetrics.stringWidth(s, "Sans", 7.2)
    top = 22 + f(e1) + 16 + 22 + f(e2)
    x0 = PW / 2 - top / 2
    c.setFillColor(colors.HexColor(yazi.HL_RENK)); c.rect(x0, PH - 1.2 * cm, 16, 8, stroke=0, fill=1)
    c.setFillColor(GREY); c.setFont("Sans", 7.2); c.drawString(x0 + 21, PH - 1.15 * cm, e1)
    x1 = x0 + 22 + f(e1) + 16
    c.setFillColor(colors.HexColor(yazi.HL2_RENK)); c.rect(x1, PH - 1.2 * cm, 16, 8, stroke=0, fill=1)
    c.setFillColor(GREY); c.drawString(x1 + 21, PH - 1.15 * cm, e2)
    c.setFont("Sans-Md", 8.5); c.setFillColor(INK); c.drawCentredString(PW / 2, 1.05 * cm, str(doc.page))
    c.restoreState()

# ====================================================================== kapanis bolumleri
def oku(ad):
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().split("\n")

def test_bolumu_kisa(ctx):
    out = [CondPageBreak(8 * PT), Spacer(1, 8), Paragraph("SINAV ÖNCESİ", ST["h1num"]), TocPara("Kendini test et", "test"),
           P("Her bölümden **mekanizmayı ve nedeni** soran sorular var. Cevaplamadan önce ilgili yeri kapatın; cevap anahtarı soruların hemen ardındadır (parantez içindeki numara konunun anlatıldığı başlıktır).")]
    sec = {}; cur = None
    for l in oku("test.txt"):
        if l.startswith("## "): cur = int(l[3:].strip()); sec[cur] = []
        elif l.startswith("Q: "): sec[cur].append([l[3:].strip(), ""])
        elif l.startswith("A: "): sec[cur][-1][1] = l[3:].strip()
    no = 0; anahtar = []
    for n in sorted(sec):
        out.append(Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", "sans"), ST["h3"]))
        ans = []
        for qq, a in sec[n]:
            no += 1
            out.append(Paragraph(mk(f"{no}. {qq}"), ST["qs"]))
            ans.append(f"**{no}.** {a}")
        anahtar.append((n, ans))
    out += [CondPageBreak(6 * PT), TocPara2("Cevap anahtarı", "testcevap")]
    h3k = ParagraphStyle("h3k", parent=ST["h3"], keepWithNext=0)
    for n, ans in anahtar:
        out += [CondPageBreak(3.2 * PT), Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", "sans"), h3k),
                box("", [Paragraph(mk(a, "serif"), ST["ans"]) for a in ans], bg=SAND, edge=GREY)]
    return out

def notlar_kisa(ctx):
    f = uret.parse(oku("dogrulama.txt"), ctx)
    if f and isinstance(f[0], PageBreak): f[0] = CondPageBreak(9 * PT)
    return f

def ozet_kutusu_kompakt(items):
    """Bolum ozeti: sayfalara bolunebilen madde listesi (kutu tek hucre oldugundan sayfa sonunda bosluk birakiyordu)."""
    S("boxBk", parent=ST["box"], fontSize=9.4, leading=11.5, leftIndent=11, bulletIndent=1, spaceAfter=1.4,
      backColor=LAV, borderPadding=(0, 3, 0, 3))
    S("boxBt", parent=ST["boxT"], keepWithNext=1, spaceAfter=1.5)
    out = [Paragraph(mk("Bölüm özeti", "sans"), ST["boxBt"])]
    out += [Paragraph(mk(c, "serif"), ST["boxBk"], bulletText="•") for c in items]
    return out

def ezber_kisa(ctx):
    """Ezber ozeti: bolum ozeti + kume basina tek satirlik dogru kalip; konu numarasi satirin basinda (alt baslik yok)."""
    h2e = ParagraphStyle("h2e", parent=ST["h2"], spaceBefore=6, spaceAfter=2.5, keepWithNext=1)
    out = [CondPageBreak(10 * PT), Spacer(1, 6), Paragraph("SON TEKRAR", ST["h1num"]), TocPara("Ezber özeti", "ezber"),
           P("Sınavdan önce kitabın tamamını tek oturumda tekrar etmek için: her bölümün özeti, ardından o bölümde **birden çok kez çıkmış** soruların tek satırlık doğru kalıpları (satır başındaki sayı kaç kez çıktığını, soldaki numara hangi başlıkta anlatıldığını gösterir). "
             "Yalnız bir kez çıkmış soruların doğru cevapları ve gerekçeleri bölüm sonlarındaki kartlardadır. Yabancı gelen satırın başlığını açıp okuyun; ezber, anlamadan sonra yapılır.")]
    for n in range(1, son.NBOLUM + 1):
        if n not in ctx.bolum_adlari: continue
        out.append(CondPageBreak(4.2 * PT))
        out.append(TocPara2(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", f"ezber{n}"))
        items = ctx.ozet.get(n)
        if items: out += ozet_kutusu_kompakt(items) + [Spacer(1, 3)]
        for sid, ks in veri.kumeler_bolum(n):
            ilk = True
            for k in ks:
                if len(veri.KUME[k]) < 2: continue          # 200 sayfa: yalniz tekrar eden kaliplar; 1x olanlar kartlarda
                a = veri.A[k]; q = veri.D[k]
                e = a["e"] or ("Cevap: " + veri.temiz(veri.dogru_metin(q)))
                out.append(Paragraph(mk(f"**{len(veri.KUME[k])}×** {e}"), ST["ezb"], bulletText=sid if ilk else ""))
                ilk = False
    while out and isinstance(out[-1], Spacer): out.pop()
    return out

# ====================================================================== icindekiler: soru/ezber alt girisleri sayfada gorunmez (PDF yer imlerinde kalir)
class DocKisa(uret.Doc):
    def afterFlowable(self, f):
        if isinstance(f, (TocPara, TocPara2)):
            self.canv.bookmarkPage(f.toc_key)
            self.canv.addOutlineEntry(re.sub(r"<[^>]+>", "", f.toc_text), f.toc_key, level=f.toc_level)
            gizli = re.match(r"(yeni|sorular|ezber)\d+$", f.toc_key)
            if not gizli:
                self.notify("TOCEntry", (f.toc_level, mk(f.toc_text, "sans"), self.page, f.toc_key))

# ====================================================================== yama ve derleme
def birlestir_h3(flow):
    """### alt baslik, hemen ardindan duz paragraf geliyorsa paragrafin basina kalin etiket olarak katilir (satir kazandirir)."""
    from reportlab.platypus import Paragraph as _P
    out = []; i = 0
    while i < len(flow):
        f = flow[i]
        if (isinstance(f, _P) and f.style.name == "h3" and i + 1 < len(flow)
                and isinstance(flow[i + 1], _P) and flow[i + 1].style.name in ("body", "bodyL")):
            b = flow[i + 1]; et = f.text.strip()
            if et and et[-1] not in ".?!:": et += "."
            out.append(_P(f'<font name="Sans-Md" color="{yazi.HEX(yazi.TEAL)}">{et}</font>&nbsp; {b.text}', b.style))
            i += 2; continue
        out.append(f); i += 1
    return out

def yamalar():
    _parse0 = uret.parse
    uret.parse = lambda *a, **k: birlestir_h3(_parse0(*a, **k))
    yazi._box_table = _box_table_kisa
    yazi.table = uret.table = table_kisa
    yazi.kavram_tablosu = uret.kavram_tablosu = kavram_tablosu_kisa
    yazi.quote = uret.quote = quote_kisa
    uret.ayak_kutusu = ayak_kutusu_kisa
    uret.sorular_bolumu = sorular_bolumu_kisa
    uret.yeni_soru_karti = yeni_soru_kisa
    uret.draw_page = draw_page_kisa
    uret.YENI_GIRIS = ("Çıkmış sorular konunun yalnızca bir kısmını yoklamıştır. Aşağıdaki sorular bu bölümde anlatılan ama çıkmış sorularda **hiç sorulmamış** noktalardandır; "
                       "önce şıklara bakmadan cevaplayın, altta her şıkkın gerekçesi vardır.")

def main():
    t0 = time.time()
    args = sys.argv[1:]
    geometri(); stil_kisa(); yamalar()
    ctx = uret.Ctx()
    uret.bolum_adlarini_oku(ctx)
    for p in veri.dogrula(): ctx.sorun.append("veri: " + p)
    secili = None
    if "--bolum" in args:
        secili = [int(x) for x in args[args.index("--bolum") + 1:] if x.isdigit()]
    tam = secili is None
    story = [NextPageTemplate("main"), PageBreak()]
    if tam:
        toc = TableOfContents(); toc.levelStyles = [ST["toc1"], ST["toc2"]]
        story += [Paragraph("İçindekiler", ST["h1"]), toc]
        g = uret.parse(oku("giris.txt"), ctx)
        if g and isinstance(g[0], PageBreak): g[0] = CondPageBreak(10 * PT)
        story += [Spacer(1, 16)] + g
    govde = bool(os.environ.get("MSD8_GOVDE"))       # olcum icin: yalniz anlatim (yeni soru, kart, test, Notlar, ezber yok)
    for n in (range(1, uret.NBOLUM + 1) if tam else secili):
        ad = f"b{n:02d}.txt"
        if os.path.exists(os.path.join(ICERIK, ad)):
            sat = oku(ad)
            if govde:
                for j, l in enumerate(sat):
                    if l.startswith("@YENISORULAR") or l.startswith("@SORULAR"):
                        sat = sat[:j]; break
            story += uret.parse(sat, ctx)
        else:
            ctx.sorun.append(f"bolum dosyasi yok: {ad}")
    if tam and not govde:
        story += test_bolumu_kisa(ctx)
        story += notlar_kisa(ctx)
        story += ezber_kisa(ctx)
    if tam:
        cikti = os.path.abspath(os.environ.get("MSD8_CIKTI") or OUT)
    else:
        cikti = os.path.abspath(os.environ.get("MSD8_DENEME", os.path.join(os.path.dirname(OUT), "deneme_kisa.pdf")))
    os.makedirs(os.path.dirname(cikti), exist_ok=True)
    doc = DocKisa(cikti, title=uret.DOC_TITLE, author="MSD-8 ders kitabı")
    doc.multiBuild(story) if tam else doc.build(story)
    for s in ctx.sorun: print("UYARI:", s)
    print(f"tamam: {len(story)} bilesen, {time.time() - t0:.0f} sn -> {cikti}")
    import subprocess
    try:
        sf = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", cikti], capture_output=True, text=True).stdout).group(1))
        print(f"SAYFA {sf}" + (f" / {SAYFA_SINIRI}" + ("" if sf <= SAYFA_SINIRI else "  << SINIR ASILDI") if tam else " (deneme)"))
    except Exception as e:
        print("sayfa sayisi okunamadi:", e)

if __name__ == "__main__":
    main()
