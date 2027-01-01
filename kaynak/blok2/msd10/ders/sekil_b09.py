# -*- coding: utf-8 -*-
# Bolum 9 sekilleri: mukozal dogal direnc, tip I interferonun iki yuzu, CD4 kaybinin yollari
import math
from sekil import *


@fig
def mukozal_direnc():
    s = Sekil(212)
    s.text(W / 2, 13, "Mukozada virüsü karşılayan beş engel", 9.4, "Sans-Sb")
    # mukoza kesiti
    s.rect(0, 150, W, 26, colors.HexColor("#EDC3B2"), colors.HexColor("#B9745C"), 0.8, 0)
    s.text(8, 167, "mukoza epiteli (yüzeyinde CD4 ve koreseptör taşıyan hücreler)", 7.4, "Sans-Md", anchor="start", fill=INK)
    s.rect(0, 176, W, 36, colors.HexColor("#FBEDE6"), None, r=0)
    s.text(8, 192, "lamina propria: CD4+ T hücreleri, makrofaj, dendritik hücre", 7.4, "Sans", anchor="start", fill=INK2)
    s.text(W - 8, 207, "Engelleri aşan virüs, dendritik hücreyle bölgesel lenf düğümüne taşınır.", 7.2, "Sans-It", anchor="end", fill=INK2)

    ad = [("1. Müsinler", "Viryonları birbirine\nyapıştırır; gp120'yi\nzarftan sökebilir", "teal"),
          ("2. Antikor ve\nprolinden zengin\nproteinler", "gp120'ye bağlanır,\nCD4 ile etkileşmesini\nengeller", "acc"),
          ("3. Defensinler ve\nlaktoferrin", "Hücre yüzeyindeki\nHPSG ve koreseptörleri\n(CCR5, CXCR4) tanır;\ngp120 ile yarışıp\nbağlanmasını ENGELLER", "gold"),
          ("4. İnterferonlar", "CXCR4'ü azaltır,\nAPOBEC3G'yi artırır", "plum"),
          ("5. Mikrobiyota ve\nbütünlük", "Sağlam epitel ve\ndengeli flora girişi\nzorlaştırır; ülser ve\niltihap kolaylaştırır", "green")]
    cw = (W - 4 * 7) / 5
    for i, (b, g, t) in enumerate(ad):
        x = i * (cw + 7)
        s.rect(x, 24, cw, 118, SOFT[t], STRONG[t], 1.0, 4)
        yy = 38
        for sat in b.split("\n"):
            s.text(x + cw / 2, yy, sat, 7.8, "Sans-Sb", fill=STRONG[t]); yy += 9.4
        yy += 4
        for sat in g.split("\n"):
            s.text(x + cw / 2, yy, sat, 6.8, "Sans", fill=INK2); yy += 8.6
        s.arrow(x + cw / 2, 144, x + cw / 2, 152, STRONG[t], 1.0, 4)
    return s.done()


@fig
def interferon_iki_yuz():
    s = Sekil(166)
    s.text(W / 2, 13, "Tip I interferon: aynı molekül, iki sonuç", 9.4, "Sans-Sb")
    s.box(0, 24, 234, 58, "Nasıl üretilir?",
          ("HIV'in RNA'sı endozomdaki TLR-7 ve TLR-8'i uyarır.",
           "Uyarılan plazmasitoid dendritik hücreler tip I interferon salgılar."), "sand")
    s.box(248, 24, 234, 58, "Beklenen yarar",
          ("Hücrelerde antiviral programı açar: APOBEC3G artar, CXCR4 azalır.",
           "NK hücresini ve antijen sunumunu güçlendirir."), "teal")
    s.box(0, 92, 482, 66, "Ama sürekli salgılandığında zarar verir",
          ("Koreseptör CCR5'in yüzeyde artmasına yol açar: virüse daha çok hedef hücre oluşur.",
           "CD4+ T hücrelerinde apoptozu tetikler ve antijene özgül CD4+ ile CD8+ yanıtları sınırlar.",
           "IDO enzimini uyarır; işlevsiz ve baskılayıcı düzenleyici T hücreleri (Treg) ortaya çıkar.",
           "Sonuç: kronik iltihap sürer, bağışıklık yanıtı güçlenmek yerine yıpranır."), "acc")
    return s.done()


@fig
def cd4_kaybi():
    s = Sekil(214)
    s.text(W / 2, 13, "CD4+ T hücreleri hangi yollarla azalır?", 9.4, "Sans-Sb")
    s.box(0, 24, 234, 86, "Doğrudan (virüsün kendisi)",
          ("Çoğalan virüs hücre zarının bütünlüğünü bozar: sitopatik etki.",
           "Tomurcuklanan viryonlar zarda delikler bırakır.",
           "Enfekte hücre, sitotoksik T hücresi tarafından öldürülür.",
           "Kemik iliğindeki öncü hücreler ve destek dokusu zarar görür."), "plum")
    s.box(248, 24, 234, 86, "Dolaylı (konağın yanıtı)",
          ("Apoptoz: enfekte olmayan komşu hücreler de ölür.",
           "Sinsityum: gp120 taşıyan hücre komşularıyla kaynaşır, hepsi ölür (çoğunlukla beyinde).",
           "Antikora bağımlı sitotoksisite: gp120'ye bağlanan antikorlar hücreyi hedef gösterir.",
           "Kronik aktivasyon: hücreler tükenir, lenf düğümü fibrozla dolar."), "acc")
    yy = 124
    s.text(0, yy, "Erken dönemde kaybın merkezi: bağırsak (GALT)", 8.6, "Sans-Sb", anchor="start", fill=C_TEAL)
    s.rect(0, yy + 8, 482, 78, SOFT["teal"], C_TEAL, 1.0, 4)
    ad = [("1", "GALT vücudun en büyük lenfoid dokusudur ve hücrelerinin çoğu CCR5 taşıyan hafıza CD4+ T hücresidir."),
          ("2", "Enfeksiyonun ilk haftalarında buradaki CD4+ hücrelerin büyük bölümü kaybolur; kayıp kalıcıdır."),
          ("3", "Th17 hücrelerinin azalmasıyla bağırsak epitelinin onarımı ve nötrofil çağrısı bozulur."),
          ("4", "Bakteri ürünleri kana sızar (mikrobiyal translokasyon); bu da sürekli bağışıklık uyarısı yaratır."),
          ("5", "Sürekli uyarı, enfekte olmayan hücrelerin de tükenmesine ve hastalığın ilerlemesine yol açar.")]
    for i, (n, g) in enumerate(ad):
        y = yy + 22 + i * 13.4
        s.circle(14, y - 3, 6.4, C_TEAL, None); s.text(14, y - 0.6, n, 6.8, "Sans-Sb", fill=colors.white)
        s.text(26, y, g, 7.4, "Sans", anchor="start", fill=INK)
    return s.done()
