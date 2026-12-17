# -*- coding: utf-8 -*-
# MSD-8 Ilac Kitabi uretimi (en cok 30 sayfa; yalniz cikmis sorularda ve sunumlarda gecen ilaclar).  Ana kitabin hattini (uret.parse, yazi.py, veri.py, son.py) yeniden kullanir;
# yalniz konu haritasi, sunum haritasi ve icerik dosyalari farklidir.
#   python3 -I uret_ilac.py                 -> tum kitap
#   python3 -I uret_ilac.py --bolum 4 5     -> yalniz secili bolumler (hizli deneme; icindekiler yok)
#   python3 -I uret_ilac.py kontrol         -> harita / baslik / kume tutarlilik denetimi
# Icerik: icerik/ilac_giris.txt, ilac_b01..b06.txt, ilac_test.txt, ilac_dogrulama.txt (Notlar)
# Harita: ilac_harita.txt ("sid: kume kume ..."), ilac_sunum_harita.txt ("sid | var/kismen/yok | not")
import sys, os, re, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import uret, veri, son
import yazi
from yazi import ST, Paragraph, PageBreak, P, mk, box, TocPara, TocPara2, SAND, GREY, S, fb, HEX, ACC, ACC_L, INK, INK2, LAV, RULE, CW, colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import NextPageTemplate, Table, TableStyle
from reportlab.platypus.tableofcontents import TableOfContents

NBOLUM = 6
ICERIK = os.path.join(HERE, "icerik")
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "ciktilar", "blok2", "MSD8_Ilac_Kitabi_2026-27.pdf"))
SAYFA_SINIRI = 30

uret.DOC_TITLE = "Modül 8 İlaç Kitabı"
uret.DOC_SUB = "Antimikrobiyal ve antiparaziter ilaçlar: mekanizma, seçim ve yan etki"
uret.DOC_KIND = "İlaç kitabı · Dönem 3 · Blok 2 · Modül 8 (MSD-8)"
uret.RUNNING = "MSD-8 · İlaç kitabı"
uret.DATE = "Aralık 2026"
from reportlab.platypus import CondPageBreak, Spacer
uret.BOLUM_ARA = lambda: [CondPageBreak(6.5 * 28.35), Spacer(1, 12)]   # bolumler yeni sayfadan baslamaz (sayfa sinirini korumak icin); sayfanin son 6.5 cm'sinde basliyorsa alta gecer
uret.UZUN_TABLO = 5.5 * 28.35     # bundan yuksek tablolar sayfalar arasinda bolunebilir (ust satir tekrarlanir); bos sayfa sonlarini azaltir
uret.OZET_KUTUSU = False     # bolum ozetleri kitabin sonundaki ezber ozetinde (30 sayfa siniri)
uret.SIFIR_SORU_NOTU = True  # cikmis sorusu olmayan bolumlerde (2) bos grafik yerine kisa not
uret.BOLUM_AYAK_H = 52

def stil_sikistir():
    """Sayfa siniri icin yerel stil ayarlari. ParagraphStyle ust stili olusturma aninda kopyalar; bu yuzden alt stiller tek tek ayarlanir."""
    for ad, sa in (("body", 5.4), ("bodyL", 5.4), ("bullet", 2.5), ("num", 2.5)):
        st = ST[ad]; st.fontSize, st.leading, st.spaceAfter = 10.9, 14.3, sa
    for ad in ("box", "boxB"):
        ST[ad].fontSize, ST[ad].leading = 10.5, 13.6
    ST["cellS"].fontSize, ST["cellS"].leading = 9.8, 12.2
    h2 = ST["h2"]; h2.fontSize, h2.leading, h2.spaceBefore, h2.spaceAfter = 12.6, 15.6, 9, 3.5
    h3 = ST["h3"]; h3.fontSize, h3.leading, h3.spaceBefore, h3.spaceAfter = 10.6, 13, 6, 2.5
    t1 = ST["toc1"]; t1.fontSize, t1.leading, t1.spaceBefore = 9.8, 12.4, 3
    t2 = ST["toc2"]; t2.fontSize, t2.leading = 8.2, 10.3

def ayak_kutusu_ilac(counts, nsoru, nfark, enfazla=0, sunum=None):
    """yazi.ayak_kutusu'nun sol hucresi genis (7.8 cm) ve daha az dolgulu hali: serit daha az yer kaplar."""
    if not nsoru:
        return yazi.ayak_kutusu(counts, nsoru, nfark, enfazla, sunum)
    wl = 7.8 * 28.35; wy = (CW - wl) / yazi.NY
    etk = yazi.sunum_etiketi(sunum)
    ana = (f'<font name="Sans-Sb" size="6.8" color="{HEX(ACC)}">SINAVDA BU KONU</font><br/>'
           f'<font name="Sans" size="9.2" color="{HEX(INK)}">8 sınavda <b>{nsoru} soru</b>'
           f'<font size="7.8" color="{HEX(yazi.GREY)}"> · {nfark} farklı soru' + (f' · en sık {enfazla} kez' if enfazla > 1 else "") + "</font></font>"
           + (f"<br/>{etk}" if etk else ""))
    left = Paragraph(fb(ana, "sans"), ParagraphStyle("ayakL", fontName="Sans", fontSize=9, leading=11.6))
    top = [left] + [Paragraph(fb(f'<font name="Sans" size="6.4" color="{HEX(GREY)}">{yazi._yl(y)}</font>', "sans"), ParagraphStyle("ayakY", alignment=TA_CENTER, leading=7.6)) for y in yazi.YILS]
    bot = [""]
    for y in yazi.YILS:
        c = counts.get(y, 0)
        col = HEX(ACC) if c else "#B9B5AD"
        bot.append(Paragraph(f'<font name="Sans-Sb" size="10" color="{col}">{c if c else "·"}</font>', ParagraphStyle("ayakN", alignment=TA_CENTER, leading=11.4)))
    t = Table([top, bot], colWidths=[wl] + [wy] * yazi.NY)
    sty = [("SPAN", (0, 0), (0, 1)), ("VALIGN", (0, 0), (0, 1), "MIDDLE"), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAF8F4")),
           ("BOX", (0, 0), (-1, -1), 0.5, RULE), ("LEFTPADDING", (0, 0), (0, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 2),
           ("BOTTOMPADDING", (0, 0), (-1, -1), 2), ("LINEBEFORE", (1, 0), (1, -1), 0.4, RULE)]
    for j, y in enumerate(yazi.YILS, 1):
        if counts.get(y, 0): sty.append(("BACKGROUND", (j, 0), (j, 1), ACC_L))
    t.setStyle(TableStyle(sty))
    t.keepWithNext = 1; t.spaceBefore = 0; t.spaceAfter = 5
    return t

def ozet_kutusu_kompakt(items):
    """Ezber ozetindeki bolum ozeti: kucuk punto, dar dolgu."""
    S("boxBk", parent=ST["box"], fontSize=9.5, leading=11.7, leftIndent=11, bulletIndent=1)
    rows = [Paragraph(mk("Bölüm özeti", "sans"), ST["boxT"])] + [Paragraph(mk(c, "serif"), ST["boxBk"], bulletText="•") for c in items]
    t = yazi._box_table(rows, LAV, INK2, pad=6)
    t.spaceBefore = 1; t.spaceAfter = 2
    return t

def oku(ad):
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().split("\n")

def harita_yukle():
    """Ana kitabin konu ve sunum haritalarinin yerine ilac kitabinin haritalarini koyar."""
    veri.HARITA.clear(); veri.SUNUM.clear(); veri.BOLUM_OF.clear()
    for l in open(os.path.join(HERE, "ilac_harita.txt"), encoding="utf-8"):
        l = l.split("#")[0].strip()
        if not l: continue
        sid, ks = l.split(":", 1)
        veri.HARITA[sid.strip()] = ks.split()
    veri.BOLUM_OF.update({k: sid for sid, ks in veri.HARITA.items() for k in ks})
    for l in open(os.path.join(HERE, "ilac_sunum_harita.txt"), encoding="utf-8"):
        l = l.strip()
        if not l or l.startswith("#"): continue
        sid, d, et = [x.strip() for x in l.split("|", 2)]
        veri.SUNUM[sid] = (d, et)

def test_bolumu_ilac(ctx):
    """son.test_bolumu'nun sikistirilmis hali (30 sayfa siniri): cevap anahtari sorularin ardindan gelir (bos yer birakmaz)."""
    q = ST["qs"]; q.fontSize, q.leading, q.spaceAfter = 9.9, 12.1, 1.3
    S("ans", parent=ST["box"], fontSize=9.6, leading=11.8)
    out = [CondPageBreak(8 * 28.35), Spacer(1, 8), Paragraph("SINAV ÖNCESİ", ST["h1num"]), TocPara("Kendini test et", "test"),
           P("Her bölümden **mekanizmayı ve nedeni** soran sorular var. Cevaplamadan önce kitabın ilgili yerini kapatın; cevap anahtarı soruların hemen ardındadır (parantez içindeki numara, konunun anlatıldığı başlıktır).")]
    sec = {}; cur = None
    for l in oku("ilac_test.txt"):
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
    out += [CondPageBreak(6 * 28.35), TocPara2("Cevap anahtarı", "testcevap")]
    h3k = ParagraphStyle("h3k", parent=ST["h3"], keepWithNext=0)     # baslik + kutu birlikte tasinmasin; kutu satirlardan bolunur (bos yer birakmaz)
    for n, ans in anahtar:
        out += [CondPageBreak(3.2 * 28.35), Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", "sans"), h3k),
                box("", [Paragraph(mk(a, "serif"), ST["ans"]) for a in ans], bg=SAND, edge=GREY)]
    return out

def notlar_ilac(ctx):
    """Notlar, cevap anahtarinin biraktigi yerden baslar (zorunlu sayfa sonu yok)."""
    f = uret.parse(oku("ilac_dogrulama.txt"), ctx)
    if f and isinstance(f[0], PageBreak): f[0] = CondPageBreak(9 * 28.35)
    return f

def ezber_ilac(ctx):
    """Ezber ozeti Notlar'in bos kalan yerinden baslar; kucuk punto; bolum alt basliklari icindekilere girmez."""
    e = ST["ezb"]; e.fontSize, e.leading, e.spaceAfter = 9.4, 11.5, 1.5
    h3e = ParagraphStyle("h3e", parent=ST["h3"], fontSize=9.8, leading=12, spaceBefore=4, spaceAfter=1, keepWithNext=1)
    son.ozet_kutusu = ozet_kutusu_kompakt
    ST_h3 = ST["h3"]
    ST["h3"] = h3e                      # son.ezber_ozeti alt basliklari ST["h3"] ile yazar
    try:
        e0 = son.ezber_ozeti(ctx)
    finally:
        ST["h3"] = ST_h3
    e0[0] = CondPageBreak(10 * 28.35)
    out = []
    for f in e0:
        if isinstance(f, TocPara2) and f.toc_key.startswith("ezber"):
            out.append(CondPageBreak(4.2 * 28.35))
            f = Paragraph(mk(f.toc_text, "sans"), ParagraphStyle("h2e", parent=ST["h2"], spaceBefore=7, spaceAfter=3, keepWithNext=0))
        out.append(f)
    while out and isinstance(out[-1], Spacer): out.pop()      # sondaki bosluk son sayfada bos sayfa actirmasin
    return out

def bolum_adlarini_oku(ctx):
    for n in range(1, NBOLUM + 1):
        yol = os.path.join(ICERIK, f"ilac_b{n:02d}.txt")
        if os.path.exists(yol):
            ilk = open(yol, encoding="utf-8").readline().strip()
            m = re.match(r"#\s+(\d+)\s*\|\s*(.+?)\s*\|\s*\S+$", ilk)
            if m: ctx.bolum_adlari[int(m.group(1))] = m.group(2)

def kontrol(ctx):
    """Harita, baslik ve kume tutarliligi."""
    sorun = []
    gor = collections.Counter(k for ks in veri.HARITA.values() for k in ks)
    for k, c in gor.items():
        if k not in veri.KUME: sorun.append(f"bilinmeyen kume: {k}")
        elif c > 1: sorun.append(f"birden fazla konuda: {k}")
        if k not in veri.A: sorun.append(f"aciklama yok: {k}")
    sidler = []
    for n in range(1, NBOLUM + 1):
        yol = os.path.join(ICERIK, f"ilac_b{n:02d}.txt")
        if not os.path.exists(yol):
            sorun.append(f"bolum dosyasi yok: ilac_b{n:02d}.txt"); continue
        for l in open(yol, encoding="utf-8"):
            m = re.match(r"##\s+(\d+\.\d+)\s+(.*)", l)
            if m: sidler.append(m.group(1))
    for sid in veri.HARITA:
        if sid not in sidler: sorun.append(f"haritada olup icerikte baslik yok: {sid}")
    for sid in veri.SUNUM:
        if sid not in sidler: sorun.append(f"sunum haritasinda olup icerikte baslik yok: {sid}")
    for sid in sidler:
        if sid not in veri.SUNUM: sorun.append(f"sunum haritasinda yok: {sid}")
    toplam = len(gor)
    print(f"konu sayisi {len(sidler)}, soru kumesi {toplam}, soru {sum(len(veri.KUME[k]) for k in gor if k in veri.KUME)}")
    for s in sorun: print("SORUN:", s)
    print("SORUN YOK" if not sorun else f"SORUN SAYISI {len(sorun)}")

def main():
    t0 = time.time()
    args = sys.argv[1:]
    harita_yukle()
    stil_sikistir()
    uret.ayak_kutusu = ayak_kutusu_ilac
    ctx = uret.Ctx()
    bolum_adlarini_oku(ctx)
    if args[:1] == ["kontrol"]:
        return kontrol(ctx)
    secili = None
    if "--bolum" in args:
        secili = [int(x) for x in args[args.index("--bolum") + 1:] if x.isdigit()]
    tam = secili is None
    story = [NextPageTemplate("main"), PageBreak()]
    if tam:
        toc = TableOfContents(); toc.levelStyles = [ST["toc1"], ST["toc2"]]
        story += [Paragraph("İçindekiler", ST["h1"]), toc]
        g = uret.parse(oku("ilac_giris.txt"), ctx)
        if g and isinstance(g[0], PageBreak): g[0] = Spacer(1, 16)      # giris, icindekilerin taşan satırlarının altından başlar (30 sayfa siniri)
        story += g
    for n in (range(1, NBOLUM + 1) if tam else secili):
        ad = f"ilac_b{n:02d}.txt"
        if os.path.exists(os.path.join(ICERIK, ad)):
            story += uret.parse(oku(ad), ctx)
        else:
            ctx.sorun.append(f"bolum dosyasi yok: {ad}")
    if tam:
        son.NBOLUM = NBOLUM
        son.oku = lambda ad: oku("ilac_" + ad)      # test.txt -> ilac_test.txt, dogrulama.txt -> ilac_dogrulama.txt
        story += test_bolumu_ilac(ctx)
        story += notlar_ilac(ctx)
        story += ezber_ilac(ctx)
    cikti = OUT if tam else os.environ.get("MSD8_DENEME", os.path.join(os.path.dirname(OUT), "deneme_ilac.pdf"))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    doc = uret.Doc(cikti, title=uret.DOC_TITLE, author="MSD-8 ilaç kitabı")
    doc.multiBuild(story) if tam else doc.build(story)
    for s in ctx.sorun: print("UYARI:", s)
    print(f"tamam: {len(story)} bilesen, {time.time() - t0:.0f} sn ->", cikti if tam else "deneme")
    if tam:
        import subprocess
        try:
            sf = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", cikti], capture_output=True, text=True).stdout).group(1))
            print(f"SAYFA {sf} / {SAYFA_SINIRI}" + ("" if sf <= SAYFA_SINIRI else "  << SINIR ASILDI"))
        except Exception as e:
            print("sayfa sayisi okunamadi:", e)

if __name__ == "__main__":
    main()
