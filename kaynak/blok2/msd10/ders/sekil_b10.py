# -*- coding: utf-8 -*-
# Bolum 10 sekilleri: dogal seyir egrisi, CD4 esikleri, bulas riski
from sekil import *


def _smooth(pts):
    """Noktalardan yumusak egri (yalniz M/L/Q kullanir)."""
    c = [("M", pts[0][0], pts[0][1])]
    for i in range(1, len(pts) - 1):
        mx = (pts[i][0] + pts[i + 1][0]) / 2.0
        my = (pts[i][1] + pts[i + 1][1]) / 2.0
        c.append(("Q", pts[i][0], pts[i][1], mx, my))
    c.append(("L", pts[-1][0], pts[-1][1]))
    return c


@fig
def hiv_seyir():
    s = Sekil(252)
    L, R, T, B = 40, 462, 34, 176
    s.text(W / 2, 13, "HIV enfeksiyonunun doğal seyri: CD4, viral yük ve antikor", 9.4, "Sans-Sb")
    s.text(W / 2, 25, "Soldaki bölüm ilk 12 hafta, sağdaki bölüm yıllardır; ölçekler farklıdır.", 7.2, "Sans-It", fill=INK2)
    # cerceve
    s.rect(L, T, R - L, B - T, colors.HexColor("#FDFCFA"), RULE, 0.8, 2)
    KIR = 170  # akut/kronik sinir
    s.line(KIR, T, KIR, B, RULE, 0.8, dash=(2, 2))
    # CD4 esikleri
    for deger, y in ((500, T + 74), (200, T + 112)):
        s.line(L, y, R, y, colors.HexColor("#C9C2B6"), 0.6, dash=(3, 3))
        s.text(L - 4, y + 2.5, str(deger), 6.8, "Sans", anchor="end", fill=INK2)
    s.text(L - 4, T + 10, "CD4", 6.8, "Sans-Sb", anchor="end", fill=C_TEAL)
    s.text(R + 4, T + 10, "viral", 6.8, "Sans-Sb", anchor="start", fill=C_ACC)
    s.text(R + 4, T + 19, "yük", 6.8, "Sans-Sb", anchor="start", fill=C_ACC)
    # CD4 egrisi
    cd4 = [(L, T + 12), (L + 26, T + 22), (L + 58, T + 86), (L + 104, T + 54), (KIR, T + 48),
           (KIR + 60, T + 58), (KIR + 140, T + 76), (KIR + 210, T + 104), (KIR + 260, T + 126), (R - 4, T + 134)]
    s.path(_smooth(cd4), None, C_TEAL, 1.8)
    # viral yuk
    vy = [(L, B - 2), (L + 30, B - 6), (L + 58, T + 8), (L + 96, T + 72), (KIR, T + 92),
          (KIR + 90, T + 90), (KIR + 180, T + 80), (KIR + 250, T + 52), (R - 4, T + 30)]
    s.path(_smooth(vy), None, C_ACC, 1.8)
    # antikor
    ak = [(L + 40, B - 3), (L + 62, B - 8), (L + 96, T + 96), (KIR, T + 80), (KIR + 120, T + 74), (R - 4, T + 72)]
    s.path(_smooth(ak), None, C_PLUM, 1.4, dash=(4, 2))
    # etiketler
    s.text(L + 62, T + 4, "viremi tepesi", 6.8, "Sans-Md", fill=C_ACC)
    s.text(KIR + 60, T + 102, "viral set point (3-6 ayda oturur)", 6.8, "Sans", fill=C_ACC)
    s.text(KIR + 120, T + 64, "antikor (serokonversiyon 14-45 gün)", 6.8, "Sans", fill=C_PLUM)
    s.text(L + 52, T + 98, "lenfopeni", 6.6, "Sans-Md", fill=C_TEAL)
    s.text(L + 118, T + 44, "lenfositoz", 6.6, "Sans-Md", fill=C_TEAL)
    # x ekseni etiketleri
    s.text(L + 2, B + 11, "0", 6.8, "Sans", anchor="start", fill=INK2)
    s.text(L + 58, B + 11, "2-4. hafta", 6.8, "Sans", fill=INK2)
    s.text(KIR, B + 11, "~3. ay", 6.8, "Sans", fill=INK2)
    s.text(KIR + 130, B + 11, "8-10 yıl", 6.8, "Sans", fill=INK2)
    s.text(R - 20, B + 11, "AIDS", 6.8, "Sans-Sb", fill=C_ACC)
    # evre kutulari
    ev = [(L, KIR - L, "Primer HIV enfeksiyonu", "acc"),
          (KIR, 212, "Kronik asemptomatik evre (8-10 yıl)", "teal"),
          (KIR + 212, R - KIR - 212, "AIDS", "plum")]
    for x, w, t, ton in ev:
        s.rect(x, B + 16, w, 17, SOFT[ton], STRONG[ton], 0.8, 2)
        s.text(x + w / 2, B + 27, t, 6.9, "Sans-Md", fill=STRONG[ton])
    s.text(L, 242, "Kandaki CD4 düşerken mukozadaki (bağırsak) CD4 kaybı daha erken ve daha ağırdır; "
                   "bağışıklık etkinleşmesi ise baştan sona yükselir.", 7.2, "Sans-It", anchor="start", fill=INK2)
    return s.done()


@fig
def cd4_esikleri():
    s = Sekil(258)
    s.text(W / 2, 13, "CD4 düştükçe hangi enfeksiyon beklenir?", 9.4, "Sans-Sb")
    T, B = 26, 226
    ekseni = 96
    s.line(ekseni, T, ekseni, B, C_INK, 1.2)
    s.text(ekseni - 6, T - 4, "CD4 (hücre/mm³)", 7.2, "Sans-Sb", anchor="end", fill=C_INK)
    sev = [(500, "500", None, None),
           (470, "normal: 500-1500", None, None),
           (400, "~400", "Herpes zoster (zona)", "Bağışıklık henüz görece iyidir; zona ilk uyarı olabilir."),
           (350, "~350", "Tüberküloz", "Tüberküloz CD4 yüksekken bile ortaya çıkabilir."),
           (300, "~300", "Ağız kandidozu", "Mukoza savunması zayıflar; pamukçuk ilerleyişin habercisidir."),
           (200, "200", "Pneumocystis jirovecii pnömonisi", "AIDS eşiği. Profilaksi bu düzeyde başlar."),
           (150, "~150", "Özofagus kandidozu, mukokutanöz herpes", "Yutma ağrısı ve geçmeyen ülserler."),
           (100, "~100", "Toksoplazmoz, kriptokokkoz, koksidioidomikoz", "Beyin ve meninks tutulumu bu düzeyde sıklaşır."),
           (50, "<50", "MAC, CMV (retinit), kriptosporidiyoz, PML", "En ağır dönem; görme kaybı ve yaygın hastalık.")]
    for deger, etiket, ad, aciklama in sev:
        y = T + (500 - deger) / 500.0 * (B - T - 14) + 8
        s.line(ekseni - 4, y, ekseni, y, C_INK, 1.0)
        if ad is None and deger == 470:
            s.text(ekseni + 8, y + 2.5, etiket, 7.0, "Sans-It", anchor="start", fill=INK2); continue
        s.text(ekseni - 7, y + 2.5, etiket, 7.0, "Sans-Md", anchor="end", fill=C_INK)
        if ad is None:
            continue
        ton = "plum" if deger <= 100 else ("acc" if deger <= 200 else "teal")
        s.rect(ekseni + 8, y - 8.5, W - ekseni - 8, 17, SOFT[ton], STRONG[ton], 0.7, 2)
        s.text(ekseni + 14, y - 0.5, ad, 7.4, "Sans-Sb", anchor="start", fill=STRONG[ton])
        s.text(ekseni + 14, y + 7, aciklama, 6.6, "Sans", anchor="start", fill=INK2)
    s.text(ekseni + 8, 244, "Eşikler kesin sınır değil, beklenti sırasıdır: daha yüksek CD4'te de görülebilirler.",
           7.2, "Sans-It", anchor="start", fill=INK2)
    return s.done()


@fig
def bulas_carpani():
    s = Sekil(200)
    s.text(W / 2, 13, "Cinsel bulaş riskini kaç kat artırıyor?", 9.4, "Sans-Sb")
    X0, BW = 186, 240
    veri = [("Genital herpes", 25, "Ülser, virüsü taşıyan hücrelerin kapıda toplanması"),
            ("Anal ilişki", 8, "İnce ve kolay zedelenen rektum mukozası"),
            ("Sifiliz", 7, "Şankr: kanayan, hücreden zengin açık yara"),
            ("Gonore ve klamidya", 3, "İltihap ve akıntı; mukozada bol lökosit")]
    for i, (ad, kat, neden) in enumerate(veri):
        y = 34 + i * 36
        s.text(X0 - 8, y + 9, ad, 8.0, "Sans-Sb", anchor="end", fill=C_INK)
        s.text(X0 - 8, y + 19, neden, 6.6, "Sans", anchor="end", fill=INK2)
        g = BW * kat / 25.0
        s.rect(X0, y, g, 14, SOFT["acc"], C_ACC, 0.8, 3)
        s.rect(X0, y, min(g, 5), 14, C_ACC, None, 0, 0)
        s.text(X0 + g + 7, y + 10, f"{kat}×", 8.4, "Sans-Sb", anchor="start", fill=C_ACC)
    s.rect(0, 172, W, 26, SOFT["teal"], C_TEAL, 0.8, 3)
    s.text(8, 183, "Ortak neden: mukozanın bütünlüğü bozulur ve bölgeye CD4 taşıyan hücreler toplanır.",
           7.2, "Sans", anchor="start", fill=INK)
    s.text(8, 193, "Bu yüzden her cinsel yolla bulaşan enfeksiyon tanısı aynı zamanda bir HIV testi nedenidir.",
           7.2, "Sans", anchor="start", fill=INK)
    return s.done()
