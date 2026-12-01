# -*- coding: utf-8 -*-
# Bolum 1 sekilleri
import math
from sekil import *

@fig
def bagirsak_duvari():
    s = Sekil(236)
    s.title("İnce bağırsak duvarının kesiti (şematik)")
    s.rect(0, 22, 318, 34, SOFT["sand"], None, r=0)
    s.text(8, 36, "LÜMEN", 7.6, "Sans-Sb", "start", GREY); s.text(8, 47, "yediklerinizin akıp geçtiği tünel", 7, "Sans-It", "start", GREY)
    for (px, py) in [(150, 33), (176, 44), (222, 31), (252, 46), (286, 35), (118, 47)]:
        s.circle(px, py, 2.2, colors.HexColor("#C9B79C"), None)
    for x in (42, 124, 206):
        s.rect(x, 58, 52, 92, SOFT["teal"], C_TEAL, 1.2, r=24)
        s.line(x + 14, 78, x + 14, 146, C_ACC, 1.8)
        s.text(x + 37, 104, "villus", 7.6, "Sans-It", "middle", C_TEAL)
    s.text(66, 124, "kılcal", 6.4, "Sans-It", "middle", C_ACC); s.text(66, 132, "damar", 6.4, "Sans-It", "middle", C_ACC)
    s.rect(14, 150, 290, 10, colors.HexColor("#CFE3E2"), C_TEAL, 0.8, r=0)
    for cx in (28, 110, 192, 274):
        s.rect(cx - 9, 160, 18, 30, SOFT["acc"], C_ACC, 1.1, r=8)
    s.text(110, 178, "kript", 7.4, "Sans-It", "middle", C_ACC)
    s.rect(14, 198, 290, 28, SOFT["ink"], None, r=0)
    s.text(22, 210, "MUKOZA ALTI", 7.4, "Sans-Sb", "start", C_INK); s.text(22, 220, "kan ve lenf damarları", 6.8, "Sans-It", "start", C_INK)
    s.line(262, 100, 332, 100, GREY, 0.6, (2, 2)); s.line(300, 175, 332, 175, GREY, 0.6, (2, 2))
    s.text(336, 78, "VİLLUS UCU = EMİLİM", 8.3, "Sans-Sb", "start", C_TEAL)
    s.para(336, 89, "Olgun emici hücreler (enterosit). Besin, sodyum ve su buradan kana geçer.", 140, 7.6, "Sans", "start", INK2)
    s.text(336, 156, "KRİPT = SALGI + YENİLENME", 8.3, "Sans-Sb", "start", C_ACC)
    s.para(336, 167, "Salgı yapan hücreler (klor ve su lümene verilir) ve yeni hücre üreten kök hücreler.", 140, 7.6, "Sans", "start", INK2)
    s.para(336, 204, "Hücreler kriptte doğar, villus ucuna doğru yürür ve 3-5 günde ölüp dökülür.", 140, 7.2, "Sans-It", "start", GREY)
    return s.done()

@fig
def sivi_akisi():
    s = Sekil(214)
    s.title("Sindirim kanalından bir günde geçen sıvı (erişkin, litre)")
    k = 16.0; y0 = 190          # taban cizgisi; 1 L = 16 pt
    segs = [("içilen sıvı", 2.0, "teal"), ("tükürük", 1.5, "gold"), ("mide suyu", 2.5, "gold"), ("safra", 0.5, "gold"), ("pankreas suyu", 1.5, "gold"), ("ince bağırsak salgısı", 1.0, "gold")]
    y = y0 - 9 * k
    for ad, lt, tn in segs:
        h = lt * k
        s.rect(20, y, 54, h - 1.5, SOFT[tn], STRONG[tn], 0.9, r=2)
        s.text(80, y + h / 2 + 2.2, f"{ad}  {str(lt).replace('.', ',')} L", 7.4, "Sans", "start", INK2)
        y += h
    s.text(47, y0 + 12, "GİREN: 9 L", 8.4, "Sans-Sb", "middle", INK)
    # ince bagirsak emer
    s.arrow(184, y0 - 62, 236, y0 - 62, C_TEAL, 1.6, 7)
    s.text(210, y0 - 76, "ince bağırsak", 7.4, "Sans-Sb", "middle", C_TEAL); s.text(210, y0 - 67 - 10 + 8, "", 6)
    s.text(210, y0 - 46, "emer ≈ 7,5 L", 7.6, "Sans-Sb", "middle", C_TEAL)
    # kolona gecen
    h2 = 1.5 * k
    s.rect(244, y0 - h2, 50, h2, SOFT["teal"], C_TEAL, 0.9, r=2)
    s.text(269, y0 - h2 / 2 + 3, "1,5 L", 8.2, "Sans-Sb", "middle", C_TEAL)
    s.text(269, y0 + 12, "kolona geçen", 7.4, "Sans", "middle", INK2)
    # kolon emer
    s.arrow(300, y0 - 12, 356, y0 - 12, C_TEAL, 1.6, 7)
    s.text(328, y0 - 24, "kolon emer", 7.4, "Sans-Sb", "middle", C_TEAL); s.text(328, y0 + 2, "≈ 1,4 L", 7.6, "Sans-Sb", "middle", C_TEAL)
    # disk
    s.rect(364, y0 - 3.2, 34, 3.2, SOFT["acc"], C_ACC, 0.9, r=1)
    s.text(381, y0 + 12, "dışkı 0,1-0,2 L", 7.4, "Sans-Sb", "middle", C_ACC)
    # kolon yedek gucu
    s.rect(262, 26, 214, 74, SOFT["ink"], C_INK, 0.9, r=5, dash=(3, 2))
    s.text(276, 44, "KOLONUN YEDEK KAPASİTESİ", 7.6, "Sans-Sb", "start", C_INK)
    s.text(276, 66, "≈ 4-6 L / gün", 15, "Sans-Sb", "start", C_INK)
    s.para(276, 80, "İnce bağırsaktan gelen yük bunu aşarsa kolon yetişemez ve fazlası ishal olarak çıkar.", 188, 7.4, "Sans-It", "start", C_INK, 9)
    return s.done()

@fig
def enterosit():
    s = Sekil(306)
    s.title("İki hücre, iki iş: emilim (villus) ve salgı (kript)")
    top, bot = 74, 226
    def hucre(x, ad, tone):
        s.text(x + 100, 30, ad, 8.8, "Sans-Sb", "middle", STRONG[tone])
        s.rect(x, top, 200, bot - top, SOFT[tone], STRONG[tone], 1.4, r=10)
        s.text(x - 4, top + 10, "LÜMEN", 6.8, "Sans-Sb", "end", GREY); s.text(x - 4, bot - 4, "KAN", 6.8, "Sans-Sb", "end", GREY)
    x = 36; hucre(x, "VİLLUS UCU: emici hücre", "teal")
    s.box(x + 10, top + 6, 82, 26, "SGLT1", ["Na^{+} + glukoz içeri"], "white", 8.6, 6.8)
    s.box(x + 108, top + 6, 82, 26, "NHE3", ["Na^{+} içeri, H^{+} dışarı"], "white", 8.6, 6.8)
    s.arrow(x + 51, 48, x + 51, top + 8, C_TEAL, 1.3, 5); s.arrow(x + 149, 48, x + 149, top + 8, C_TEAL, 1.3, 5)
    s.text(x + 51, 44, "lümenden", 6.8, "Sans-It", "middle", GREY); s.text(x + 149, 44, "lümenden", 6.8, "Sans-It", "middle", GREY)
    s.text(x + 100, top + 62, "hücre içi Na^{+} DÜŞÜK tutulur", 7.6, "Sans-It", "middle", INK2)
    s.text(x + 100, top + 73, "(içeri akış kolaylaşır)", 6.8, "Sans-It", "middle", GREY)
    s.box(x + 40, top + 96, 120, 30, "Na^{+}/K^{+}-ATPaz pompası", ["3 Na^{+} dışarı, 2 K^{+} içeri"], "green", 8, 6.8)
    s.arrow(x + 100, top + 126, x + 100, bot - 2, C_GREEN, 1.4, 5)
    s.text(x + 100, bot + 14, "Na^{+} ve peşinden su KANA GEÇER", 7.8, "Sans-Sb", "middle", C_TEAL)
    x2 = 270; hucre(x2, "KRİPT: salgı yapan hücre", "acc")
    s.box(x2 + 10, top + 6, 82, 26, "CFTR", ["klor kanalı"], "white", 8.6, 6.8)
    s.arrow(x2 + 51, top + 8, x2 + 51, 50, C_ACC, 1.5, 5)
    s.text(x2 + 60, 44, "Cl^{-} lümene; peşinden Na^{+} ve su", 7.2, "Sans", "start", C_ACC)
    s.box(x2 + 100, top + 56, 90, 34, "cAMP ↑  /  cGMP ↑", ["Ca^{2+} ↑ da olur"], "gold", 8.2, 6.8)
    s.arrow(x2 + 130, top + 56, x2 + 72, top + 34, C_GOLD, 1.3, 5, (3, 2))
    s.text(x2 + 100, top + 112, "kandan klor alınır", 7.4, "Sans-It", "middle", INK2)
    s.arrow(x2 + 100, bot - 4, x2 + 100, top + 118, C_ACC, 1.2, 5, (3, 2))
    s.text(x2 + 100, bot + 14, "NET: SU LÜMENE SALGILANIR", 7.8, "Sans-Sb", "middle", C_ACC)
    s.rect(36, 252, 434, 44, SOFT["sand"], GREY, 0.8, r=5)
    s.text(48, 266, "Toksin ne yapar?", 8.2, "Sans-Sb", "start", INK)
    s.para(48, 277, "cAMP/cGMP artışı CFTR'yi AÇAR (salgı ↑) ve NHE3'ü KAPATIR (emilim ↓). SGLT1'e dokunmaz: lümende glukoz varsa sodyum yine emilir.", 414, 7.6, "Sans", "start", INK2, 9.4)
    return s.done()

@fig
def ishal_karar():
    s = Sekil(224)
    s.title("Sulu ishalde mekanizmayı ayırmak: açlık testi ve ozmotik boşluk")
    s.box(166, 22, 150, 24, "Sulu ishali olan hasta", [], "sand", 8.8)
    s.arrow(241, 46, 241, 62, INK2, 1.2, 5)
    s.box(146, 62, 190, 24, "Bir süre aç bırak (yemek yok)", [], "white", 8.4)
    s.elbow([(190, 86), (110, 100), (110, 118)], C_TEAL, 1.2, 5); s.elbow([(292, 86), (372, 100), (372, 118)], C_ACC, 1.2, 5)
    s.box(20, 118, 180, 36, "İSHAL DURUR", ["lümende emilmeyen yük vardı"], "teal", 8.8, 7.2)
    s.box(282, 118, 180, 36, "İSHAL SÜRER", ["epitel aktif olarak salgılıyor"], "acc", 8.8, 7.2)
    s.arrow(110, 154, 110, 170, C_TEAL, 1.2, 5); s.arrow(372, 154, 372, 170, C_ACC, 1.2, 5)
    s.box(20, 170, 180, 46, "OZMOTİK İSHAL", ["ozmotik boşluk > 125 mOsm/kg", "laktaz eksikliği, Mg laksatif, sorbitol"], "teal", 9, 7)
    s.box(282, 170, 180, 46, "SEKRETUVAR İSHAL", ["ozmotik boşluk < 50 mOsm/kg", "kolera, ETEC, VIP-oma, safra asidi"], "acc", 9, 7)
    return s.done()

@fig
def kulucka():
    s = Sekil(236)
    s.title("Besin kaynaklı ishalde kuluçka süresi (saat; logaritmik eksen)")
    L0, L1 = 138, 440
    def X(v): return L0 + (math.log10(v) / math.log10(240)) * (L1 - L0)
    rows = [("S. aureus", 1, 6, "teal"), ("B. cereus (kusma tipi)", 1, 6, "teal"), ("B. cereus (ishal tipi)", 8, 16, "gold"), ("C. perfringens", 8, 16, "gold"),
            ("Norovirüs", 12, 48, "ink"), ("V. parahaemolyticus", 4, 30, "gold"), ("Salmonella (tifo dışı)", 6, 72, "ink"), ("Shigella", 12, 72, "ink"),
            ("ETEC", 24, 72, "gold"), ("Campylobacter", 48, 120, "ink"), ("EHEC O157", 24, 192, "ink"), ("Y. enterocolitica", 24, 144, "ink")]
    top = 36; sh = 15
    for v, lab, an in [(1, "1 sa", "middle"), (6, "6 sa", "middle"), (16, "16 sa", "end"), (24, "1 gün", "start"), (72, "3 gün", "middle"), (168, "7 gün", "middle")]:
        s.line(X(v), top - 4, X(v), top + sh * len(rows), RULE, 0.6)
        s.text(X(v) + (2 if an == "start" else (-2 if an == "end" else 0)), top + sh * len(rows) + 10, lab, 7, "Sans", an, GREY)
    for i, (ad, a, b, tn) in enumerate(rows):
        y = top + i * sh
        s.text(L0 - 8, y + 9.5, ad, 7.6, "Sans-It", "end", INK2)
        s.rect(X(a), y + 3, max(4, X(b) - X(a)), 9, STRONG[tn], None, r=3)
    ly = 24
    for i, (tn, lab, lx) in enumerate([("teal", "hazır toksin (besinde)", 60), ("gold", "bağırsakta salınan toksin", 190), ("ink", "bağırsakta çoğalma / invazyon", 330)]):
        s.rect(lx, ly - 7, 8, 8, STRONG[tn], None, r=2); s.text(lx + 12, ly, lab, 6.9, "Sans", "start", INK2)
    return s.done()

@fig
def enfektif_doz():
    s = Sekil(206)
    s.title("Hastalık yapmak için gereken etken sayısı (logaritmik)")
    L0, L1 = 138, 456
    def X(v): return L0 + (math.log10(v) - 0.5) / (8.5 - 0.5) * (L1 - L0)
    rows = [("Shigella", 10, 100, "plum"), ("E. histolytica (kist)", 10, 100, "plum"), ("Giardia (kist)", 10, 100, "plum"), ("Cryptosporidium", 10, 100, "plum"), ("Norovirüs", 10, 100, "plum"),
            ("Campylobacter", 1e2, 1e6, "ink"), ("Salmonella", 1e5, 1e5, "ink"), ("V. cholerae", 1e8, 1e8, "acc"), ("ETEC", 1e8, 1e8, "acc")]
    top = 36; sh = 17
    for v, lab in [(10, "10"), (1e2, "10²"), (1e4, "10⁴"), (1e6, "10⁶"), (1e8, "10⁸")]:
        s.line(X(v), top - 4, X(v), top + sh * len(rows), RULE, 0.6); s.text(X(v), top + sh * len(rows) + 10, lab, 7.2, "Sans", "middle", GREY)
    for i, (ad, a, b, tn) in enumerate(rows):
        y = top + i * sh
        s.text(L0 - 8, y + 10, ad, 7.8, "Sans-It", "end", INK2)
        if a == b: s.circle(X(a), y + 7.5, 4.4, STRONG[tn], None)
        else: s.rect(X(a), y + 3, X(b) - X(a), 9, STRONG[tn], None, r=3)
    s.rect(138, 20, 8, 8, STRONG["plum"], None, r=2); s.text(150, 27, "çok düşük doz: kişiden kişiye, kreş", 6.9, "Sans", "start", INK2)
    s.rect(300, 20, 8, 8, STRONG["acc"], None, r=2); s.text(312, 27, "yüksek doz: su ve besin yükü gerekir", 6.9, "Sans", "start", INK2)
    return s.done()
