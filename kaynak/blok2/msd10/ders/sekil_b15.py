# -*- coding: utf-8 -*-
# Bolum 15 sekilleri: dort kutu yontemi, ilke catismasinda karar basamaklari
from sekil import *


@fig
def dort_kutu():
    s = Sekil(330)
    s.text(W / 2, 13, "Dört kutu yöntemi", 9.8, "Sans-Sb")
    s.text(W / 2, 25, "Karar vermeden önce dört kutunun dördü de doldurulur; kutular sırayla okunur, sonra birlikte tartılır.",
           7.2, "Sans-It", fill=INK2)

    gw = (W - 12) / 2
    gh = 124
    y0, y1 = 36, 36 + gh + 12

    def kutu(x, y, baslik, ilke, renk, sorular):
        s.rect(x, y, gw, gh, SOFT[renk], STRONG[renk], 1.1, 4)
        s.rect(x, y, gw, 25, STRONG[renk], None, 0, 4)
        s.rect(x, y + 17, gw, 8, STRONG[renk], None, 0, 0)
        s.text(x + 9, y + 11, baslik, 8.2, "Sans-Sb", anchor="start", fill=colors.white)
        s.text(x + 9, y + 21, ilke, 6.6, "Sans", anchor="start", fill=colors.white)
        for i, q in enumerate(sorular):
            dev = q.startswith(" ")
            s.text(x + (15 if dev else 9), y + 38 + i * 11.5, q.strip() if dev else "• " + q,
                   7.0, "Sans", anchor="start", fill=INK)

    kutu(0, y0, "1 · TIBBİ BELİRLEYİCİLER", "Yarar sağlama · zarar vermeme", "teal",
         ["Tıbbi sorun nedir? Akut mu, kronik mi?",
          "Kritik, acil ya da geri dönüşümlü mü?",
          "Tedavinin hedefleri neler?",
          "Başarı şansı nedir? Başarısız olursa?",
          "Nasıl yararlı olunur, zarar nasıl",
          "  engellenir?"])
    kutu(gw + 12, y0, "2 · HASTA TERCİHLERİ", "Özerkliğe saygı", "acc",
         ["Hastanın karar verme yeterliği var mı?",
          "Tedavi konusundaki kararı nedir?",
          "Aydınlatılmış onamı alındı mı?",
          "Yeterli değilse yerine kim karar verecek?",
          "Önceden yazılı bir bildirimi",
          "  (advance directive) var mı?"])
    kutu(0, y1, "3 · YAŞAM KALİTESİ", "Yarar · zarar vermeme · özerklik", "gold",
         ["Normal yaşama dönme beklentisi nedir?",
          "Yetersizlik (sakatlık) riski nedir?",
          "Değerlendirmede önyargı var mı?",
          "Tedaviyi kesmek için bir plan var mı?",
          "Palyatif bakım planı nedir?"])
    kutu(gw + 12, y1, "4 · ÇEVRESEL ÖZELLİKLER", "Adalet", "plum",
         ["Ailenin ve sağlık çalışanlarının kararı",
          "  etkileyen konuları neler?",
          "Dinî ve kültürel etkenler var mı?",
          "Ekonomik durum, kaynaklara ulaşım?",
          "Çıkar çatışması var mı?",
          "Hukuki sınırlar neler?"])
    return s.done()


@fig
def ilke_catismasi():
    s = Sekil(214)
    s.text(W / 2, 13, "Bir ilkeyi çiğnemek zorunda kalırsan: beş basamak", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Bu basamaklar ihlali meşru kılmaz; ihlalin gerekçesini, sınırını ve bedelini görünür kılar.",
           7.2, "Sans-It", fill=INK2)

    adim = [("1", "Gerçekçi bir neden bul", "İlkeyi çiğnemenin somut, savunulabilir bir gerekçesi olmalı."),
            ("2", "Başka seçenek olmadığından emin ol", "İlkeyi korumanın bir yolu varsa o yol seçilir."),
            ("3", "En az zarar verecek biçimde yap", "İhlal, amacın gerektirdiği en dar sınırda kalır."),
            ("4", "Etkilerini en aza indir", "Doğan zararı telafi edecek adımlar planlanır."),
            ("5", "Hastayı bilgilendir", "Hangi değerin neden çiğnendiği hastayla paylaşılır.")]
    s.line(14, 60, 14, 180, SOFT["acc"], 2.0)
    y = 38
    for no, bas, acik in adim:
        s.circle(14, y + 13, 11, SOFT["acc"], C_ACC, 1.1)
        s.text(14, y + 16, no, 9.0, "Sans-Sb", fill=C_ACC)
        s.text(34, y + 10, bas, 8.0, "Sans-Sb", anchor="start", fill=C_INK)
        s.text(34, y + 21, acik, 7.2, "Sans", anchor="start", fill=INK)
        y += 34
    return s.done()
