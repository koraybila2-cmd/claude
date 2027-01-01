# -*- coding: utf-8 -*-
# Bolum 12 sekilleri: morfoloji, misirunu-Tween 80 gorunumleri, kana gecis yollari, tanimlama akisi
import math
from sekil import *

MAYA = colors.HexColor("#F3E3D3")
MAYAK = colors.HexColor("#B9774F")


def _maya(s, x, y, r=7, fill=MAYA, sw=1.0):
    s.circle(x, y, r, fill, MAYAK, sw)


@fig
def candida_morfoloji():
    s = Sekil(250)
    s.text(W / 2, 13, "Candida'nın dört görünümü", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Hepsi aynı mantarın farklı biçimleridir; hangisinin görüldüğü hem türü hem hastalığı anlatır.",
           7.2, "Sans-It", fill=INK2)

    gw = (W - 3 * 10) / 4
    bas = [("1. Blastokonidyum", "(tomurcuklanan maya)"), ("2. Yalancı hif", "(pseudohif)"),
           ("3. Gerçek hif", "(bölmeli)"), ("4. Germ tüp ve klamidospor", "")]
    for i, (b, alt) in enumerate(bas):
        x = i * (gw + 10)
        s.rect(x, 34, gw, 150, colors.HexColor("#FDFCFA"), RULE, 0.8, 4)
        s.text(x + gw / 2, 48, b, 7.8, "Sans-Sb", fill=C_TEAL)
        if alt:
            s.text(x + gw / 2, 57, alt, 6.8, "Sans-It", fill=INK2)
        cx = x + gw / 2
        if i == 0:
            _maya(s, cx, 100, 17)
            _maya(s, cx + 19, 84, 8)
            s.text(cx, 132, "Ana hücre bir tomurcuk", 6.8, "Sans", fill=INK)
            s.text(cx, 141, "verir, tomurcuk kopar.", 6.8, "Sans", fill=INK)
            s.text(cx, 155, "3-6 µm, oval", 6.8, "Sans-Md", fill=INK2)
            s.text(cx, 171, "Gram pozitif boyanır", 6.8, "Sans-It", fill=INK2)
        elif i == 1:
            for k in range(4):
                _maya(s, cx - 24 + k * 16, 100, 9)
                if k < 3:
                    s.line(cx - 24 + k * 16 + 7, 100, cx - 24 + (k + 1) * 16 - 7, 100, MAYAK, 1.4)
            s.text(cx, 124, "Tomurcuklar ayrılmaz,", 6.8, "Sans", fill=INK)
            s.text(cx, 133, "uç uca dizilir; aralarında", 6.8, "Sans", fill=INK)
            s.text(cx, 142, "BOĞUM vardır.", 6.8, "Sans-Md", fill=INK)
            s.text(cx, 158, "Dokuda görülmesi", 6.8, "Sans-It", fill=C_ACC)
            s.text(cx, 167, "istilanın işaretidir.", 6.8, "Sans-It", fill=C_ACC)
        elif i == 2:
            s.rect(cx - 36, 92, 72, 16, MAYA, MAYAK, 1.0, 3)
            for k in (-12, 12):
                s.line(cx + k, 92, cx + k, 108, MAYAK, 1.0)
            s.text(cx, 124, "Kenarları düz, boğumsuz,", 6.8, "Sans", fill=INK)
            s.text(cx, 133, "bölmeli gerçek boru.", 6.8, "Sans", fill=INK)
            s.text(cx, 149, "Candida türleri içinde", 6.8, "Sans-Md", fill=C_TEAL)
            s.text(cx, 158, "gerçek hif yapan tek tür:", 6.8, "Sans-Md", fill=C_TEAL)
            s.text(cx, 167, "C. albicans", 6.8, "Sans-Sb", fill=C_TEAL)
        else:
            _maya(s, cx - 16, 96, 11)
            s.rect(cx - 8, 92, 26, 8, MAYA, MAYAK, 1.0, 2)
            s.text(cx + 30, 99, "germ tüp", 6.6, "Sans-Md", fill=INK)
            _maya(s, cx - 14, 124, 12, colors.HexColor("#EADFC9"), 1.8)
            s.text(cx + 22, 127, "klamidospor", 6.6, "Sans-Md", fill=INK)
            s.text(cx, 148, "Serumda 37 °C'de 2 saat:", 6.8, "Sans", fill=INK)
            s.text(cx, 157, "germ tüp (+) = C. albicans", 6.8, "Sans-Md", fill=C_TEAL)
            s.text(cx, 168, "ya da C. dubliniensis", 6.8, "Sans-Md", fill=C_TEAL)
    s.rect(0, 192, W, 50, SOFT["gold"], C_GOLD, 0.8, 3)
    s.text(8, 205, "Dimorfizm neden önemli?", 7.8, "Sans-Sb", anchor="start", fill=C_GOLD)
    s.text(8, 217, "Maya biçimi yayılmaya, hif biçimi dokuya girmeye ve fagositozdan kaçmaya yarar. Hif çok uzundur; "
                   "makrofaj onu yutamaz.", 7.2, "Sans", anchor="start", fill=INK)
    s.text(8, 229, "Bu yüzden saprofit Candida neredeyse hep maya biçimindedir; dokuda hif görülmesi etkin enfeksiyonu gösterir.",
           7.2, "Sans", anchor="start", fill=INK)
    return s.done()


@fig
def misirunu():
    s = Sekil(252)
    s.text(W / 2, 13, "Mısır unu-Tween 80 agarda tür görünümleri", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Besinden fakir besiyeri mantarı zorlar; her tür kendine özgü bir dizilim gösterir.",
           7.2, "Sans-It", fill=INK2)
    gw = (W - 2 * 9) / 3
    gh = 98

    def hif(cx, y, uz=68):
        s.line(cx - uz / 2, y, cx + uz / 2, y, MAYAK, 1.4)

    tur = [("C. albicans", "Yalancı + gerçek hif; boğumlarda küme küme blastokonidyum; "
                           "hif ucunda KALIN DUVARLI KLAMİDOSPOR.", "teal"),
           ("C. tropicalis", "Yalancı hif boyunca tek tek ya da küçük kümeler; uçta ince duvarlı, "
                             "armut biçimli hücreler olabilir.", "acc"),
           ("C. parapsilosis", "Tek tek dizilmiş blastokonidyumlar; aralarda İRİ HİFLER (dev hücreli maya).", "gold"),
           ("C. krusei", "Yalancı hifler ve uzun, AĞACA BENZER dizilim. İntrinsik flukonazol direnci.", "plum"),
           ("C. glabrata", "Yalnız küçük, oval, uçlarından tomurcuklanan mayalar. YALANCI HİF YAPMAZ.", "green"),
           ("C. kefyr", "Blastokonidyumlar hiften ayrılıp birbirine koşut dizilir: IRMAKTA YÜZEN KÜTÜKLER.", "ink")]
    for i, (ad, aciklama, ton) in enumerate(tur):
        x = (i % 3) * (gw + 9)
        y = 34 + (i // 3) * (gh + 12)
        s.rect(x, y, gw, gh, SOFT[ton], STRONG[ton], 0.9, 4)
        s.text(x + gw / 2, y + 13, ad, 8.0, "Sans-Sb", fill=STRONG[ton])
        cx, cy = x + gw / 2, y + 36
        if i == 0:
            hif(cx, cy)
            for k in (-20, 0, 20):
                for dx, dy in ((-4, -7), (4, -7), (0, -13)):
                    _maya(s, cx + k + dx, cy + dy, 4)
            _maya(s, cx + 40, cy, 9, colors.HexColor("#EADFC9"), 1.8)
        elif i == 1:
            hif(cx, cy)
            for k in (-22, -6, 10, 24):
                _maya(s, cx + k, cy - 9, 4.6)
            s.ellipse(cx + 38, cy, 7, 5, MAYA, MAYAK, 1.0)
        elif i == 2:
            hif(cx, cy, 56)
            for k in (-18, 0, 18):
                _maya(s, cx + k, cy - 9, 4.6)
            s.rect(cx + 26, cy - 7, 26, 14, MAYA, MAYAK, 1.4, 4)
        elif i == 3:
            hif(cx, cy, 40)
            for (dx, dy) in ((20, -10), (20, 10), (30, -18), (30, -2), (30, 18)):
                s.line(cx, cy, cx + dx, cy + dy, MAYAK, 1.0)
                _maya(s, cx + dx + 5, cy + dy, 4)
        elif i == 4:
            for (dx, dy) in ((-22, -6), (-6, 6), (10, -6), (26, 6), (0, -14)):
                _maya(s, cx + dx, cy + dy, 5.4)
                _maya(s, cx + dx + 6, cy + dy - 6, 3)
        else:
            hif(cx, cy - 10, 64)
            for k in (-24, -8, 8, 24):
                s.ellipse(cx + k, cy + 8, 8, 3.6, MAYA, MAYAK, 1.0)
        yy = y + 62
        kel, sat = aciklama.split(" "), ""
        satirlar = []
        for w in kel:
            if len(sat) + len(w) > 32:
                satirlar.append(sat); sat = w
            else:
                sat = (sat + " " + w).strip()
        satirlar.append(sat)
        for sat in satirlar[:4]:
            s.text(x + gw / 2, yy, sat, 6.6, "Sans", fill=INK); yy += 8.4
    return s.done()


@fig
def candida_kana_gecis():
    s = Sekil(200)
    s.text(W / 2, 13, "Kommensal mantar kana nasıl geçer?", 9.4, "Sans-Sb")
    s.rect(0, 24, W, 22, SOFT["teal"], C_TEAL, 0.9, 3)
    s.text(W / 2, 38, "Candida sağlıklı kişilerin %30-50'sinde ağızda ve bağırsakta zaten vardır (kommensal).",
           7.6, "Sans-Md", fill=C_TEAL)
    s.arrow(W / 2, 46, W / 2, 56, C_INK, 1.0, 5)
    yol = [("1. Santral venöz kateter", "Sağlık çalışanının eliyle kateter girişine bulaşır, hub'tan lümene, oradan kana geçer."),
           ("2. Cerrahi girişim", "Karaciğer naklinden sonra safra-duodenum ağzındaki sızıntı mantarı karın içine taşır."),
           ("3. Geniş etkili antibiyotik", "Bakteri florası silinir; yer açılan mantar aşırı çoğalır ve bağırsaktan dolaşıma geçer."),
           ("4. Yanık", "Yanık bölgesinde mantar hızla çoğalır; deri engeli yoktur."),
           ("5. Kemoterapi", "Nötropeni + ince bağırsak mukoza hasarı: mantar hasarlı mukozadan peritona ve kana geçer."),
           ("6. Üriner kolonizasyon ve üreter tıkanması", "Tıkanıklığın üstünde çoğalan mantar böbreğe, oradan kana yayılır.")]
    for i, (b, g) in enumerate(yol):
        y = 58 + i * 21
        s.rect(0, y, W, 19, SOFT["sand"] if i % 2 == 0 else colors.white, RULE, 0.7, 3)
        s.text(8, y + 8, b, 7.4, "Sans-Sb", anchor="start", fill=C_ACC)
        s.text(8, y + 16, g, 6.9, "Sans", anchor="start", fill=INK)
    s.text(0, 196, "Ortak payda: anatomik engelin delinmesi ve bağışıklığın (özellikle nötrofillerin) baskılanması.",
           7.2, "Sans-It", anchor="start", fill=INK2)
    return s.done()


@fig
def tanimlama_akisi():
    s = Sekil(250)
    s.text(W / 2, 13, "Mayadan türe: laboratuvar akışı", 9.4, "Sans-Sb")

    def kut(x, y, w, h, b, g, ton, bs=7.8):
        s.rect(x, y, w, h, SOFT[ton], STRONG[ton], 1.0, 3)
        s.text(x + w / 2, y + 12, b, bs, "Sans-Sb", fill=STRONG[ton])
        yy = y + 22
        for sat in g:
            s.text(x + w / 2, yy, sat, 6.8, "Sans", fill=INK); yy += 8.8

    kut(121, 22, 240, 32, "SDA'da krem renkli, yumuşak koloni", ("24 saatte ürer; mayamsı koku",), "teal")
    s.arrow(241, 54, 241, 64, C_INK, 1.0, 5)
    kut(121, 66, 240, 30, "Germ tüp testi (serumda 37 °C, 2 saat)", (), "gold")
    s.line(241, 96, 241, 104, C_INK, 1.0)
    s.line(96, 104, 386, 104, C_INK, 1.0)
    s.arrow(96, 104, 96, 114, C_INK, 1.0, 5)
    s.arrow(386, 104, 386, 114, C_INK, 1.0, 5)
    kut(0, 116, 192, 58, "Germ tüp POZİTİF", ("C. albicans ya da C. dubliniensis.",
                                              "Ayırt etmek için 42-45 °C'de üretme:",
                                              "C. dubliniensis ÜREYEMEZ."), "acc")
    kut(290, 116, 192, 58, "Germ tüp NEGATİF", ("Albicans dışı türler.",
                                                "Mısır unu-Tween 80 agarda",
                                                "morfolojiye bakılır."), "plum")
    s.rect(0, 182, W, 60, SOFT["sand"], RULE, 0.8, 3)
    s.text(8, 195, "Sonraki basamaklar", 7.8, "Sans-Sb", anchor="start", fill=C_INK)
    sat = ["Mısır unu-Tween 80 agar: klamidospor (+) → C. albicans; ağaca benzer dizilim → C. krusei; yalancı hif yok → C. glabrata.",
           "Üreaz ve karbonhidrat asimilasyon (API, VITEK, Auxacolor) testleri türü kesinleştirir.",
           "MALDI-TOF ya da PCR: biyokimyasal testlerin yanıltabildiği türler (özellikle C. auris) için gereklidir."]
    for i, t in enumerate(sat):
        s.text(8, 208 + i * 11, "• " + t, 7.0, "Sans", anchor="start", fill=INK)
    return s.done()
