# -*- coding: utf-8 -*-
# Kitabin kapanis bolumleri: kendini test et, dogrulama notlari, kaynakca, ezber ozeti; atif dogrulamasi.
import os, re
from yazi import *
import veri
from reportlab.platypus import Spacer, PageBreak, Paragraph, KeepTogether

HERE = os.path.dirname(os.path.abspath(__file__))
ICERIK = os.path.join(HERE, "icerik")
NBOLUM = 11
S("ezb", parent=ST["bullet"], fontSize=10.3, leading=13.2, spaceAfter=2.6)
S("qs", parent=ST["q"], fontSize=10.8, leading=13.6, spaceAfter=2.4)

def oku(ad):
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().split("\n")

def _alan(satir):
    return [x.strip() for x in satir.split("|")]

def kaynakca_A_oku():
    out = []
    for l in oku("kaynakca_A.txt"):
        if not l.strip() or l.startswith("#"): continue
        f = (_alan(l) + [""] * 9)[:9]
        out.append(dict(kisa=f[0], yaz=f[1], yil=f[2], baslik=f[3], dergi=f[4], cilt=f[5], doi=f[6], pmid=f[7], rozet=f[8]))
    return out

def kaynakca_B_oku():
    out = []
    for l in oku("kaynakca_B.txt"):
        if not l.strip() or l.startswith("#"): continue
        f = (_alan(l) + [""] * 3)[:3]
        out.append(dict(kisa=f[0], kunye=f[1], not_=f[2]))
    return out

def _esc(t): return t.replace("&", "&amp;")

def ref_satir(e):
    """Kaynakca satiri: dogrudan nihai isaretleme (mk cikti + ham link etiketi)."""
    bas = f'{e["yaz"]}. ({e["yil"]}). {e["baslik"]}. *{e["dergi"]}*'
    if e["cilt"]: bas += f'. {e["cilt"]}'
    s = mk(bas + ".")
    if e["doi"]: s += f' <link href="https://doi.org/{e["doi"]}" color="{HEX(TEAL)}">doi:{e["doi"]}</link>.'
    kuyruk = ""
    if e["pmid"].isdigit(): kuyruk += f' PMID {e["pmid"]}.'
    if e["rozet"]: kuyruk += f' [[{e["rozet"]}]]'
    return s + mk(kuyruk)

# ------------------------------------------------------------------ kendini test et
def test_bolumu(ctx):
    out = [PageBreak(), Paragraph("SINAV ÖNCESİ", ST["h1num"]), TocPara("Kendini test et", "test"),
           P("Her bölümden **mekanizmayı ve nedeni** soran sorular var. Cevaplamadan önce kitabın ilgili yerini kapatın; cevap anahtarı sonraki sayfadadır (parantez içindeki numara, konunun anlatıldığı başlıktır).")]
    sec = {}; cur = None
    for l in oku("test.txt"):
        if l.startswith("## "): cur = int(l[3:].strip()); sec[cur] = []
        elif l.startswith("Q: "): sec[cur].append([l[3:].strip(), ""])
        elif l.startswith("A: "): sec[cur][-1][1] = l[3:].strip()
    no = 0; anahtar = []
    for n in sorted(sec):
        out.append(Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", "sans"), ST["h3"]))
        ans = []
        for q, a in sec[n]:
            no += 1
            out.append(Paragraph(mk(f"{no}. {q}"), ST["qs"]))
            ans.append(f"**{no}.** {a}")
        out.append(Spacer(1, 3)); anahtar.append((n, ans))
    out += [PageBreak(), TocPara2("Cevap anahtarı", "testcevap")]
    for n, ans in anahtar:
        out.append(KeepTogether([Paragraph(mk(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", "sans"), ST["h3"]), box("", ans, bg=SAND, edge=GREY)]))
        out.append(Spacer(1, 3))
    return out

# ------------------------------------------------------------------ kaynakca
def kaynakca(ctx):
    out = [PageBreak(), Paragraph("KAYNAKÇA", ST["h1num"]), TocPara("Kaynakça", "kaynakca"),
           P("Metindeki her {Yazar, Yıl} atfının karşılığı aşağıdadır. Rozet kanıt düzeyini gösterir: [[Y]] sistematik derleme ya da büyük çalışma; [[K]] kılavuz ya da uzlaşı; [[O]] kohort, kontrollü çalışma ya da deney; [[D]] vaka, küçük örneklem ya da tarihsel kaynak; [[U]] doğrulanamayan ya da ikincil aktarım. Künyeler PubMed (ABD Ulusal Tıp Kütüphanesi) kayıtlarıyla doğrulanmıştır; DOI bağlantıları tıklanabilir.")]
    out.append(TocPara2("A) PubMed ile doğrulanmış makaleler ve kılavuzlar", "kaynakcaA"))
    A = sorted(kaynakca_A_oku(), key=lambda e: tr_lower(e["yaz"].replace("[", "")))
    out += [Paragraph(ref_satir(e), ST["ref"]) for e in A]
    out.append(TocPara2("B) Ders sunumları ve ikincil kaynaklar", "kaynakcaB"))
    for e in kaynakca_B_oku():
        out.append(Paragraph(mk(e["kunye"] + (" *" + e["not_"] + "*" if e["not_"] else "")), ST["ref"]))
    out.append(Spacer(1, 4))
    out.append(P("Atıfsız verilen genel bilgiler (bakteri, parazit ve ilaç özellikleri) standart mikrobiyoloji, parazitoloji ve farmakoloji ders kitabı bilgisidir; belirli bir sayfaya atıf yapılmamıştır."))
    return out

# ------------------------------------------------------------------ ezber ozeti
def ezber_ozeti(ctx):
    out = [PageBreak(), Paragraph("SON TEKRAR", ST["h1num"]), TocPara("Ezber özeti", "ezber"),
           P("Bu bölüm, kitabın tamamını sınavdan önce tek oturumda tekrar etmeniz için hazırlandı. Her bölümün özetinin ardından o bölümde çıkmış soruların **tek satırlık doğru kalıpları** konu başlıklarına göre verilir; satır başındaki sayı, sorunun 7 yılda kaç kez çıktığını gösterir. Bir satır yabancı geliyorsa ilgili başlığı kitapta açıp okuyun; ezber, anlamadan önce değil sonra yapılır.")]
    for n in range(1, NBOLUM + 1):
        out.append(TocPara2(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", f"ezber{n}"))
        items = ctx.ozet.get(n)
        if items: out += [ozet_kutusu(items), Spacer(1, 4)]
        for sid, ks in veri.kumeler_bolum(n):
            out.append(Paragraph(mk(f"{sid} · {ctx.baslik.get(sid, '')}", "sans"), ST["h3"]))
            for k in ks:
                a = veri.A[k]; q = veri.D[k]
                e = a["e"] or ("Cevap: " + veri.temiz(veri.dogru_metin(q)))
                out.append(Paragraph(mk(f"**{len(veri.KUME[k])}×** {e}"), ST["ezb"], bulletText="•"))
    return out

# ------------------------------------------------------------------ atif dogrulamasi
def atif_dogrula(ctx):
    A = {e["kisa"] for e in kaynakca_A_oku()}
    bilinen = A | {e["kisa"] for e in kaynakca_B_oku()}
    kullan = {c.strip() for c in ctx.cites}
    for c in sorted(kullan - bilinen): ctx.sorun.append(f"atif kaynakcada yok: {c}")
    for c in sorted(A - kullan): ctx.sorun.append(f"kaynakcada var ama metinde atif yok: {c}")

def parcalar(ctx, parse):
    out = []
    out += test_bolumu(ctx)
    out += parse(oku("dogrulama.txt"), ctx)
    out += kaynakca(ctx)
    out += ezber_ozeti(ctx)
    atif_dogrula(ctx)
    return out
