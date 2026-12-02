# -*- coding: utf-8 -*-
# Ek ders notu: gastroenterit etkenleri, bulaş ve tedavi, bildirim, akut ishale yaklaşım, damar yolu sıvısı.
# Ders kitabıyla aynı hattı (yazi.py, uret.parse, sekil.py, isaretle.py) kullanır; yalnız veri kaynakları farklıdır:
#   ek_harita.txt          -> başlık başına çıkmış soru kümeleri (yalnız bulaş/klinik/tedavi/bildirim/sıvı soruları)
#   ek_sunum_harita.txt    -> başlık başına sunum kapsamı (var / kismen / yok / okunamadi)
#   ek_isaret_duzelt.txt   -> sarı vurgunun elle düzeltmeleri ("kume | metin parçası" ya da "kume | -")
#   icerik/ek_giris.txt, ek_b1..4.txt, ek_test.txt, ek_notlar.txt
# Kullanım:
#   python3 -I uret_ek.py            -> PDF (ciktilar/blok2/MSD7_Gastroenterit_Etkenleri_ve_Tedavi_Notu_2026-27.pdf)
#   python3 -I uret_ek.py oner       -> sarı vurgu eşleşme raporu (dosya değişmez)
#   python3 -I uret_ek.py uygula     -> icerik/ek_b1..4.txt dosyalarına == işaretlerini yazar
#   python3 -I uret_ek.py durum      -> başlık başına soru sayısı ve sunum durumu
import sys, os, re, time, math, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import veri

ICERIK = os.path.join(HERE, "icerik")
NBOLUM = 4
OUT = os.path.join(HERE, "..", "..", "..", "..", "ciktilar", "blok2", "MSD7_Gastroenterit_Etkenleri_ve_Tedavi_Notu_2026-27.pdf")


# ---------------------------------------------------------------- veri: notun kendi haritaları
def harita_oku(yol):
    h = {}
    for l in open(yol, encoding="utf-8"):
        l = l.split("#")[0].strip()
        if not l: continue
        sid, ks = l.split(":", 1)
        h[sid.strip()] = ks.split()
    return h

def sunum_oku(yol):
    s = {}
    for l in open(yol, encoding="utf-8"):
        l = l.strip()
        if not l or l.startswith("#"): continue
        sid, d, et = [x.strip() for x in l.split("|", 2)]
        s[sid] = (d, et)
    return s

veri.HARITA = harita_oku(os.path.join(HERE, "ek_harita.txt"))
veri.SUNUM = sunum_oku(os.path.join(HERE, "ek_sunum_harita.txt"))
veri.BOLUM_OF = {k: sid for sid, ks in veri.HARITA.items() for k in ks}

def denetle():
    sorun = []
    gor = collections.Counter(k for ks in veri.HARITA.values() for k in ks)
    for k, c in gor.items():
        if k not in veri.KUME: sorun.append(f"bilinmeyen kume: {k}")
        elif c > 1: sorun.append(f"birden fazla baslikta: {k}")
        if k not in veri.A: sorun.append(f"kart aciklamasi yok: {k}")
    return sorun

def oku(ad):
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().split("\n")


# ---------------------------------------------------------------- sarı vurgu (isaretle.py mantığı, not dosyaları için)
DUZELT = os.path.join(HERE, "ek_isaret_duzelt.txt")

def araliklar(satirlar):
    """{sid: (b0, b1)}: '## n.m' başlığından sonraki içerik; sonraki '## ' ya da '# ' satırında biter."""
    bas = [(i, m.group(1)) for i, l in enumerate(satirlar) for m in [re.match(r"##\s+(\d+\.\d+)\s", l)] if m]
    out = {}
    for j, (i, sid) in enumerate(bas):
        e = bas[j + 1][0] if j + 1 < len(bas) else len(satirlar)
        for t in range(i + 1, e):
            if satirlar[t].startswith("# "): e = t; break
        out[sid] = (i + 1, e)
    return out

def duzeltmeler():
    d = {}
    if os.path.exists(DUZELT):
        for l in open(DUZELT, encoding="utf-8"):
            l = l.rstrip("\n")
            if not l.strip() or l.startswith("#"): continue
            k, v = [x.strip() for x in l.split("|", 1)]
            d.setdefault(k, []).append(v)
    return d

def eslestir():
    import isaretle as I
    plan = {}; rapor = []
    dz = duzeltmeler()
    for n in range(1, NBOLUM + 1):
        ad = f"ek_b{n}.txt"
        satirlar = [l.replace("==", "") for l in oku(ad)]
        ar = araliklar(satirlar)
        tum = []
        for sid, (b0, b1) in ar.items(): tum += [(sid, u) for u in I.birimler(satirlar, b0, b1)]
        df = collections.Counter()
        for sid, u in tum:
            u["govde"] = I.govde(u["metin"]); df.update(u["govde"])
        N = max(len(tum), 1)
        w = lambda s: math.log(1 + N / (1 + df.get(s, 0)))
        secilen = []
        for sid in sorted((s for s in veri.HARITA if s.split(".")[0] == str(n)), key=veri.sid_key):
            if sid not in ar:
                rapor.append((sid, "-", 0, f"!! baslik metinde yok: {sid}", "")); continue
            adaylar = [u for s2, u in tum if s2 == sid or u.get("mit")]
            for k in veri.HARITA[sid]:
                e = veri.A[k]["e"]
                if k in dz:
                    for v in dz[k]:
                        if v == "-":
                            rapor.append((sid, k, 0, "(vurgu yok)", e)); continue
                        bul = [u for u in adaylar if v in u["metin"]] or [u for s2, u in tum if v in u["metin"]]
                        if bul:
                            secilen.append((k, bul[0])); rapor.append((sid, k, 9.9, bul[0]["metin"], e))
                        else:
                            rapor.append((sid, k, -1, "!! duzeltme bulunamadi: " + v, e))
                    continue
                K = I.govde(I.hedef_metin(k))
                if not K: continue
                tw = sum(w(s) for s in K)
                puan = []
                for u in adaylar:
                    ortak = K & u["govde"]
                    if not ortak: continue
                    kapsam = sum(w(s) for s in ortak) / tw
                    kesinlik = sum(w(s) for s in ortak) / max(sum(w(s) for s in u["govde"]), 1e-9)
                    puan.append((kapsam * (0.55 + 0.45 * min(1.0, kesinlik * 2.2)), u, len(ortak)))
                puan.sort(key=lambda x: -x[0])
                if puan and puan[0][0] >= 0.20 and puan[0][2] >= 2:
                    secilen.append((k, puan[0][1])); rapor.append((sid, k, puan[0][0], puan[0][1]["metin"], e))
                    if len(puan) > 1 and puan[1][0] >= 0.30 and puan[1][0] >= 0.85 * puan[0][0] and puan[1][1]["satir"] != puan[0][1]["satir"]:
                        secilen.append((k, puan[1][1])); rapor.append((sid, k, puan[1][0], "(+) " + puan[1][1]["metin"], ""))
                else:
                    rapor.append((sid, k, puan[0][0] if puan else 0, "(eslesme zayif) " + (puan[0][1]["metin"][:90] if puan else ""), e))
        sp = collections.defaultdict(set)
        for k, u in secilen:
            for p in u["parcalar"]: sp[u["satir"]].add(p)
        plan[ad] = (satirlar, sp)
    return plan, rapor

def vurgu(kip):
    import isaretle as I
    plan, rapor = eslestir()
    if kip == "oner":
        for sid, k, f, m, e in rapor:
            fs = f"{f:4.2f}" if isinstance(f, (int, float)) else str(f)
            print(f"{sid:>4} {k:>11} {fs} | {e[:60]:<60} || {re.sub(chr(10), ' ', m)[:120]}")
        print(len(rapor), "satir rapor")
    else:
        top = 0
        for ad, (satirlar, sp) in plan.items():
            yeni = I.uygula_satirlar(list(satirlar), sp)
            open(os.path.join(ICERIK, ad), "w", encoding="utf-8").write("\n".join(yeni))
            top += len(sp)
        print("uygulandi:", top, "satir")


# ---------------------------------------------------------------- durum raporu
def durum():
    toplam = collections.Counter()
    for sid in sorted(veri.SUNUM, key=veri.sid_key):
        c, ns, nf, en = veri.ayak(sid)
        d = veri.SUNUM[sid][0]
        toplam[(sid.split(".")[0], d)] += ns
        print(f"{sid:>4} {ns:3d} soru {nf:3d} kume  {d:<10} {veri.SUNUM[sid][1]}")
    for sid in veri.HARITA:
        if sid not in veri.SUNUM: print("!! sunum durumu yok:", sid)
    print()
    for n in range(1, NBOLUM + 1):
        print(n, {d: toplam[(str(n), d)] for d in ("var", "kismen", "yok", "okunamadi")}, "toplam", veri.ayak_bolum(n)[1])
    print("hepsi:", veri.ayak_hepsi()[1], "soru,", veri.ayak_hepsi()[2], "kume")
    for s in denetle(): print("UYARI:", s)


# ---------------------------------------------------------------- PDF
def pdf():
    t0 = time.time()
    import uret, son, sekil_ek  # noqa: F401  (sekil_ek: şekilleri sekil.FIG'e kaydeder)
    from yazi import (ST, P, Paragraph, ParagraphStyle, Table, TableStyle, Spacer, PageBreak, KeepTogether, TocPara, TocPara2,
                      box, ozet_kutusu, mk, fb, colors, HEX, GREY, RULE, SAND, CW, sunum_etiketi)
    from reportlab.platypus import NextPageTemplate
    from reportlab.platypus.tableofcontents import TableOfContents
    import yazi

    uret.DOC_TITLE = "Gastroenterit Etkenleri"
    uret.DOC_SUB = "Bulaş, tedavi, bildirim, akut ishale yaklaşım ve damar yolu sıvısı"
    uret.DOC_KIND = "Ek ders notu · Dönem 3 · Blok 2 · Modül 7 (MSD-7)"
    uret.RUNNING = "MSD-7 · Ek ders notu · Gastroenterit"
    uret.DATE = "Aralık 2026"

    def ayak_kutusu(counts, nsoru, nfark, enfazla=0, sunum=None):
        if nsoru:
            return yazi.ayak_kutusu(counts, nsoru, nfark, enfazla, sunum)
        etk = sunum_etiketi(sunum)
        ana = (f'<font name="Sans-Sb" size="6.8" color="{HEX(GREY)}">SINAVDA BU KONU</font>  '
               f'<font name="Sans" size="8.4" color="{HEX(GREY)}">7 yılda bu başlıktan soru çıkmadı; konuyu tamamlamak için anlatıldı.</font>'
               + (f"<br/>{etk}" if etk else ""))
        t0_ = Table([[Paragraph(fb(ana, "sans"), ParagraphStyle("ayakE", fontName="Sans", fontSize=8.4, leading=11))]], colWidths=[CW])
        t0_.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FAF8F4")), ("BOX", (0, 0), (-1, -1), 0.5, RULE),
                                 ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5)]))
        t0_.keepWithNext = 1; t0_.spaceBefore = 0; t0_.spaceAfter = 7
        return t0_
    uret.ayak_kutusu = ayak_kutusu

    ctx = uret.Ctx()
    for n in range(1, NBOLUM + 1):
        ilk = oku(f"ek_b{n}.txt")[0].strip()
        m = re.match(r"#\s+(\d+)\s*\|\s*(.+?)\s*\|\s*\S+$", ilk)
        if m: ctx.bolum_adlari[int(m.group(1))] = m.group(2)
    for s in denetle(): ctx.sorun.append("veri: " + s)

    story = [NextPageTemplate("main"), PageBreak()]
    toc = TableOfContents(); toc.levelStyles = [ST["toc1"], ST["toc2"]]
    story += [Paragraph("İçindekiler", ST["h1"]), toc]
    story += uret.parse(oku("ek_giris.txt"), ctx)
    for n in range(1, NBOLUM + 1):
        story += uret.parse(oku(f"ek_b{n}.txt"), ctx)

    # ---- kendini test et
    story += [PageBreak(), Paragraph("TEKRAR", ST["h1num"]), TocPara("Kendini test et", "test"),
              P("Her bölümden **karar vermeyi ve nedeni** soran sorular var. Cevaplamadan önce notun ilgili yerini kapatın; "
                "cevap anahtarı sonraki sayfadadır (parantez içindeki numara, konunun anlatıldığı başlıktır).")]
    sec = {}; cur = None
    for l in oku("ek_test.txt"):
        if l.startswith("## "): cur = int(l[3:].strip()); sec[cur] = []
        elif l.startswith("Q: "): sec[cur].append([l[3:].strip(), ""])
        elif l.startswith("A: "): sec[cur][-1][1] = l[3:].strip()
    no = 0; anahtar = []
    for n in sorted(sec):
        story.append(Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", "sans"), ST["h3"]))
        ans = []
        for q, a in sec[n]:
            no += 1
            story.append(Paragraph(mk(f"{no}. {q}"), ST["qs"]))
            ans.append(f"**{no}.** {a}")
        story.append(Spacer(1, 3)); anahtar.append((n, ans))
    story += [PageBreak(), TocPara2("Cevap anahtarı", "testcevap")]
    for n, ans in anahtar:
        story.append(KeepTogether([Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", "sans"), ST["h3"]), box("", ans, bg=SAND, edge=GREY)]))
        story.append(Spacer(1, 3))

    # ---- notlar
    story += uret.parse(oku("ek_notlar.txt"), ctx)

    # ---- ezber özeti
    story += [PageBreak(), Paragraph("SON TEKRAR", ST["h1num"]), TocPara("Ezber özeti", "ezber"),
              P("Notun tamamını sınavdan önce tek oturumda tekrar etmeniz için: her bölümün özetinin ardından, o bölüme eşlenen çıkmış soruların "
                "**tek satırlık doğru kalıpları** konu başlıklarına göre verilir; satır başındaki sayı, sorunun 7 yılda kaç kez çıktığını gösterir. "
                "Bir satır yabancı geliyorsa ilgili başlığı açıp okuyun; ezber, anlamadan önce değil sonra yapılır.")]
    for n in range(1, NBOLUM + 1):
        story.append(TocPara2(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", f"ezber{n}"))
        items = ctx.ozet.get(n)
        if items: story += [ozet_kutusu(items), Spacer(1, 4)]
        for sid, ks in veri.kumeler_bolum(n):
            story.append(Paragraph(mk(f"{sid} · {ctx.baslik.get(sid, '')}", "sans"), ST["h3"]))
            for k in ks:
                a = veri.A[k]; q = veri.D[k]
                e = a["e"] or ("Cevap: " + veri.temiz(veri.dogru_metin(q)))
                story.append(Paragraph(mk(f"**{len(veri.KUME[k])}×** {e}"), ST["ezb"], bulletText="•"))

    out = os.path.abspath(OUT)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = uret.Doc(out, title=uret.DOC_TITLE, author="MSD-7 ek ders notu")
    doc.multiBuild(story)
    for s in ctx.sorun: print("UYARI:", s)
    print(f"tamam: {len(story)} bilesen, {time.time() - t0:.0f} sn ->", out)


if __name__ == "__main__":
    kip = sys.argv[1] if len(sys.argv) > 1 else "pdf"
    if kip in ("oner", "uygula"): vurgu(kip)
    elif kip == "durum": durum()
    else: pdf()
