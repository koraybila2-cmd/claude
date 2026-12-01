# -*- coding: utf-8 -*-
# Bolum 11 sekilleri: antihelmintik ilaclar
from sekil import *

@fig
def ilac_hedef():
    s = Sekil(292)
    s.title("Antihelmintik ilaçlar: solucanı hangi noktadan vururlar?")
    n = 3; g = 8; pw = (W - (n - 1) * g) / n
    kol = [("SPASTİK FELÇ", "kas kasılı kalır", "acc",
            [("Pirantel pamoat, levamizol", "Nikotinik reseptör agonisti: sürekli uyarı"),
             ("Prazikuantel", "Ca²⁺ girişi (TRPM kanalı): kasılma ve yüzey hasarı"),
             ("Metrifonat", "Kolinesteraz inhibisyonu: asetilkolin birikir")]),
           ("FLASK (GEVŞEK) FELÇ", "kas gevşek kalır", "teal",
            [("İvermektin", "Glutamat-kapılı Cl⁻ kanalı (ve GABA): Cl⁻ girer, hücre hiperpolarize olur"),
             ("Piperazin", "GABA agonisti: Cl⁻ kanalı açılır")]),
           ("ENERJİYİ VE YAPIYI BOZANLAR", "felç yerine açlık", "gold",
            [("Benzimidazoller", "β-tübülin: mikrotübül ↓, glukoz alımı ↓, ATP ↓"),
             ("Niklozamid, bitionol", "Oksidatif fosforilasyon / anaerop enerji ↓"),
             ("Dietilkarbamazin", "Mikrofilerde araşidonik asit metabolizması")])]
    for k, (ad, alt, tone, ilaclar) in enumerate(kol):
        x0 = k * (pw + g)
        s.rect(x0, 22, pw, 34, SOFT[tone], STRONG[tone], 1.0, r=5)
        s.text(x0 + pw / 2, 36, ad, 8.4, "Sans-Sb", "middle", STRONG[tone])
        s.text(x0 + pw / 2, 48, alt, 7.0, "Sans-It", "middle", INK2)
        for i, (a, b) in enumerate(ilaclar):
            y = 64 + i * 56
            s.rect(x0, y, pw, 50, colors.white, STRONG[tone], 0.9, r=4)
            s.text(x0 + 6, y + 13, a, 8.2, "Sans-Sb", "start", INK)
            s.para(x0 + 6, y + 25, b, pw - 12, 7.0, "Sans", "start", INK2, 8.4)
    s.rect(0, 238, W, 46, SOFT["sand"], GREY, 0.8, r=5)
    s.para(8, 251, "Zıt mekanizmalı ilaçlar birlikte verilmez: piperazin (gevşek felç) ile pirantel (spastik felç) birbirinin etkisini bozar. Bağırsak dışı (sistemik) helmintlerde, örneğin kist hidatik ve sistiserkozda, iyi emilen albendazol tercih edilir; mebendazol bağırsakta kalır.", W - 16, 7.4, "Sans", "start", INK2, 9.2)
    return s.done()
