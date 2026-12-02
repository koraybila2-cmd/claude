# -*- coding: utf-8 -*-
# MSD-7 gastroenterit ders anlatım notu (sade sürüm). Ek ders notunun (uret_ek.py) sınav öğeleri çıkarılmış,
# 20-30 dakikalık bir ders anlatımına göre kısaltılmış hâlidir: soru şeridi, bölüm soru grafiği, sarı vurgu,
# üst bilgideki vurgu açıklaması, kendini test et, ezber özeti ve sınav notları yoktur.
# Ders kitabı hattını (yazi.py, uret.parse, sekil.py, sekil_ek.py) kullanır.
#   icerik/ders_giris.txt, ders_b1..4.txt, ders_son.txt
# Kullanım:
#   python3 -I uret_ders.py   -> ciktilar/blok2/MSD7_Gastroenterit_Ders_Anlatim_Notu_2026-27.pdf
import sys, os, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import veri

# Bu notta soru eşlemesi yok: şerit ve grafik verisi boş bırakılır.
veri.HARITA, veri.SUNUM, veri.BOLUM_OF = {}, {}, {}

ICERIK = os.path.join(HERE, "icerik")
DOSYALAR = ["ders_giris.txt"] + [f"ders_b{n}.txt" for n in range(1, 5)] + ["ders_son.txt"]
OUT = os.path.join(HERE, "..", "..", "..", "..", "ciktilar", "blok2", "MSD7_Gastroenterit_Ders_Anlatim_Notu_2026-27.pdf")


def oku(ad):
    # sarı vurgu bu notta kullanılmaz; olası == işaretleri temizlenir
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().replace("==", "").split("\n")


def pdf():
    t0 = time.time()
    import uret, sekil_ek  # noqa: F401  (sekil_ek: şekilleri sekil.FIG'e kaydeder)
    from yazi import ST, Paragraph, Spacer
    from reportlab.platypus import NextPageTemplate, PageBreak, KeepTogether, CondPageBreak, Table
    from reportlab.platypus.tableofcontents import TableOfContents

    uret.DOC_TITLE = "Gastroenterit"
    uret.DOC_SUB = "Etkenler, bildirim, akut ishal ve damar yolu sıvısı"
    uret.DOC_KIND = "Ders anlatım notu · Dönem 3 · Blok 2 · Modül 7 (MSD-7)"
    uret.RUNNING = "MSD-7 · Ders anlatım notu · Gastroenterit"
    uret.DATE = "Aralık 2026"

    # soru şeridi ve bölüm grafiği yerine görünmez boşluk (başlık yine sonraki öğeye bağlı kalır)
    def bos(*a, **k):
        s = Spacer(1, 0.1); s.keepWithNext = 1
        return s
    uret.ayak_kutusu = bos
    uret.bolum_ayak = lambda n: Spacer(1, 0.1)

    # üst bilgi: sarı vurgu açıklaması olmadan (Doc kurulmadan önce değiştirilmeli)
    def draw_page(c, doc):
        u = uret
        c.saveState()
        c.setStrokeColor(u.RULE); c.setLineWidth(0.5); c.line(u.LM, u.PH - 1.35 * u.cm, u.PW - u.RM, u.PH - 1.35 * u.cm)
        c.setFont("Sans", 7.8); c.setFillColor(u.GREY)
        c.drawString(u.LM, u.PH - 1.15 * u.cm, u.RUNNING); c.drawRightString(u.PW - u.RM, u.PH - 1.15 * u.cm, u.DATE)
        c.setFont("Sans-Md", 8.5); c.setFillColor(u.INK); c.drawCentredString(u.PW / 2, 1.1 * u.cm, str(doc.page))
        c.restoreState()
    uret.draw_page = draw_page

    # Uzun tablolar (7 ve daha çok satır) bütün hâlde bir sonraki sayfaya atlayıp yarım boş sayfa bırakmasın:
    # bölünebilir yapılır; sayfanın dibinde 7 cm'den az yer kaldıysa yeni sayfadan başlar (başlık satırı tekrarlanır).
    def bolunebilir(flow):
        out = []
        for f in flow:
            if isinstance(f, KeepTogether) and f._content and isinstance(f._content[0], Table):
                t = f._content[0]
                if len(t._cellvalues[0]) >= 2 and len(t._cellvalues) - 1 >= 7:
                    out += [CondPageBreak(7 * uret.cm)] + list(f._content)
                    continue
            out.append(f)
        return out

    # Ara başlık (###) + en çok iki giriş paragrafı + hemen ardından gelen şekil, tablo ya da kutu tek parça tutulur:
    # başlık sayfanın dibinde kalıp şeklini bir sonraki sayfaya kaçırmasın.
    def basligi_bagla(flow):
        out, i = [], 0
        while i < len(flow):
            f = flow[i]
            if isinstance(f, Paragraph) and f.style.name == "h3":
                j = i + 1
                while j < len(flow) and j - i <= 2 and isinstance(flow[j], Paragraph) and flow[j].style.name == "body":
                    j += 1
                if j < len(flow) and isinstance(flow[j], KeepTogether):
                    out.append(KeepTogether(flow[i:j + 1])); i = j + 1
                    continue
            out.append(f); i += 1
        return out

    ctx = uret.Ctx()
    story = [NextPageTemplate("main"), PageBreak()]
    toc = TableOfContents(); toc.levelStyles = [ST["toc1"], ST["toc2"]]
    story += [Paragraph("İçindekiler", ST["h1"]), toc]
    for ad in DOSYALAR:
        story += basligi_bagla(bolunebilir(uret.parse(oku(ad), ctx)))

    out = os.path.abspath(OUT)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = uret.Doc(out, title="Gastroenterit: ders anlatım notu", author="MSD-7 ders anlatım notu")
    doc.multiBuild(story)
    for s in ctx.sorun: print("UYARI:", s)
    print(f"tamam: {len(story)} bilesen, {time.time() - t0:.0f} sn ->", out)


if __name__ == "__main__":
    pdf()
