# -*- coding: utf-8 -*-
# Kitabin kapanis bolumleri: kendini test et, dogrulama notlari, kaynakca, ezber ozeti; atif dogrulamasi.
import os, re
from yazi import *
import veri
from reportlab.platypus import Spacer, PageBreak, Paragraph, KeepTogether

HERE = os.path.dirname(os.path.abspath(__file__))
ICERIK = os.path.join(HERE, "icerik")
NBOLUM = 12
S("ezb", parent=ST["bullet"], fontSize=10.3, leading=13.2, spaceAfter=2.6)
S("qs", parent=ST["q"], fontSize=10.8, leading=13.6, spaceAfter=2.4)

def oku(ad):
    return open(os.path.join(ICERIK, ad), encoding="utf-8").read().split("\n")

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

# ------------------------------------------------------------------ ezber ozeti
def ezber_ozeti(ctx):
    out = [PageBreak(), Paragraph("SON TEKRAR", ST["h1num"]), TocPara("Ezber özeti", "ezber"),
           P("Bu bölüm, kitabın tamamını sınavdan önce tek oturumda tekrar etmeniz için hazırlandı. Her bölümün özetinin ardından o bölümde çıkmış soruların **tek satırlık doğru kalıpları** konu başlıklarına göre verilir; satır başındaki sayı, sorunun yedi sınavda kaç kez çıktığını gösterir. Bir satır yabancı geliyorsa ilgili başlığı kitapta açıp okuyun; ezber, anlamadan önce değil sonra yapılır.")]
    for n in range(1, NBOLUM + 1):
        out.append(TocPara2(f"Bölüm {n} · {ctx.bolum_adlari.get(n, '')}", f"ezber{n}"))
        items = ctx.ozet.get(n)
        if items: out += [ozet_kutusu(items), Spacer(1, 4)]
        for sid, ks in veri.kumeler_bolum(n):
            if not ks: continue
            out.append(Paragraph(mk(f"{sid} · {ctx.baslik.get(sid, '')}", "sans"), ST["h3"]))
            for k in ks:
                a = veri.A[k]; q = veri.D[k]
                e = a["e"] or ("Cevap: " + veri.temiz(veri.dogru_metin(q)))
                out.append(Paragraph(mk(f"**{len(veri.KUME[k])}×** {e}"), ST["ezb"], bulletText="•"))
    return out

def parcalar(ctx, parse):
    out = []
    out += test_bolumu(ctx)
    out += parse(oku("dogrulama.txt"), ctx)
    out += ezber_ozeti(ctx)
    return out
