# -*- coding: utf-8 -*-
# MSD-8 Ilac Kitabi uretimi (en cok 50 sayfa).  Ana kitabin hattini (uret.parse, yazi.py, veri.py, son.py) yeniden kullanir;
# yalniz konu haritasi, sunum haritasi ve icerik dosyalari farklidir.
#   python3 -I uret_ilac.py                 -> tum kitap
#   python3 -I uret_ilac.py --bolum 4 5     -> yalniz secili bolumler (hizli deneme; icindekiler yok)
#   python3 -I uret_ilac.py kontrol         -> harita / baslik / kume tutarlilik denetimi
# Icerik: icerik/ilac_giris.txt, ilac_b01..b09.txt, ilac_test.txt, ilac_dogrulama.txt (Notlar)
# Harita: ilac_harita.txt ("sid: kume kume ..."), ilac_sunum_harita.txt ("sid | var/kismen/yok | not")
import sys, os, re, time, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import uret, veri, son
from yazi import ST, Paragraph, PageBreak, P, mk, box, TocPara, TocPara2, SAND, GREY
from reportlab.platypus import NextPageTemplate
from reportlab.platypus.tableofcontents import TableOfContents

NBOLUM = 9
ICERIK = os.path.join(HERE, "icerik")
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", "ciktilar", "blok2", "MSD8_Ilac_Kitabi_2026-27.pdf"))
SAYFA_SINIRI = 50

uret.DOC_TITLE = "Modül 8 İlaç Kitabı"
uret.DOC_SUB = "Antimikrobiyal ve antiparaziter ilaçlar: mekanizma, seçim ve yan etki"
uret.DOC_KIND = "İlaç kitabı · Dönem 3 · Blok 2 · Modül 8 (MSD-8)"
uret.RUNNING = "MSD-8 · İlaç kitabı"
uret.DATE = "Aralık 2026"
from reportlab.platypus import CondPageBreak, Spacer
uret.BOLUM_ARA = lambda: [CondPageBreak(9 * 28.35 * 1.0), Spacer(1, 14)]   # bolumler yeni sayfadan baslamaz (sayfa sinirini korumak icin); sayfanin son 9 cm'sinde basliyorsa alta gecer
uret.OZET_KUTUSU = False     # bolum ozetleri kitabin sonundaki ezber ozetinde (50 sayfa siniri)
uret.SIFIR_SORU_NOTU = True  # cikmis sorusu olmayan bolumlerde (2, 3, 7, 9) bos grafik yerine kisa not
uret.BOLUM_AYAK_H = 52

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
    """son.test_bolumu'nun sikistirilmis hali (50 sayfa siniri): sorular tek sayfaya sigar; cevap anahtari
    yeni sayfadan baslar ama kutular bolunebilir ve KeepTogether bos yer birakmaz."""
    q = ST["qs"]; q.fontSize, q.leading, q.spaceAfter = 10.2, 12.6, 1.6
    from yazi import S
    S("ans", parent=ST["box"], fontSize=10.2, leading=12.8)
    e = ST["ezb"]; e.fontSize, e.leading, e.spaceAfter = 9.9, 12.5, 2.2
    out = [PageBreak(), Paragraph("SINAV ÖNCESİ", ST["h1num"]), TocPara("Kendini test et", "test"),
           P("Her bölümden **mekanizmayı ve nedeni** soran sorular var. Cevaplamadan önce kitabın ilgili yerini kapatın; cevap anahtarı sonraki sayfadadır (parantez içindeki numara, konunun anlatıldığı başlıktır).")]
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
    out += [PageBreak(), TocPara2("Cevap anahtarı", "testcevap")]
    for n, ans in anahtar:
        out += [CondPageBreak(3.2 * 28.35), Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", "sans"), ST["h3"]),
                box("", [Paragraph(mk(a, "serif"), ST["ans"]) for a in ans], bg=SAND, edge=GREY)]
    return out

def ezber_ilac(ctx):
    """Ezber ozeti Notlar'in bos kalan yerinden baslar; bolum alt basliklari icindekilere girmez."""
    e = son.ezber_ozeti(ctx)
    e[0] = CondPageBreak(10 * 28.35)
    out = []
    for f in e:
        if isinstance(f, TocPara2) and f.toc_key.startswith("ezber"):
            f = Paragraph(mk(f.toc_text, "sans"), ST["h2"])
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
        if g and isinstance(g[0], PageBreak): g[0] = Spacer(1, 16)      # giris, icindekilerin taşan satırlarının altından başlar (50 sayfa siniri)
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
        story += uret.parse(oku("ilac_dogrulama.txt"), ctx)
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
