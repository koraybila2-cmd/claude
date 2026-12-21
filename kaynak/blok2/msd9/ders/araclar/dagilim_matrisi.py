# MSD-9: bölüm × konu dağınıklık matrisi ("tek ev" kuralı denetimi).
# Kullanım: python3 -I araclar/dagilim_matrisi.py [--yogun]
# Satır sayıları hastalık anahtar sözcüklerinin her bölümde kaç satırda geçtiğini gösterir; "dışarıda" ev bölümü dışındaki satırlardır.
# --yogun: ev dışı bölümlerde bir hastalığa ayrılmış uzun paragrafları listeler (evde olmayan yeni bilgi var mı bakmak için).
# -*- coding: utf-8 -*-
import re, glob, os, sys, collections
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'icerik') + os.sep
H = {
 'Anne ölümü': (r'anne ölüm', 1),
 'Tetanoz aşısı': (r'tetanoz', 2),
 'Abortus türleri': (r'abortus', 3),
 'Tekrarlayan kayıp/APS': (r'tekrarlayan gebelik kayb|antifosfolipit|antikardiyolipin', 3),
 'Serklaj': (r'serklaj|servikal yetmezlik', 3),
 'Müller anomalileri': (r'müller|bikorn|septat uterus|mrkh', 3),
 'Ektopik gebelik': (r'ektopik|heterotopik', 4),
 'Mol hidatiform': (r'mol hidatiform|komplet mol|parsiyel mol', 5),
 'Koryokarsinom': (r'koryokarsinom', 5),
 'PSTT/ETT': (r'plasental bölge trofoblastik|epiteloid trofoblastik|pstt', 5),
 'Plasenta previa': (r'previa', 6),
 'Ablasyo plasenta': (r'ablasyo|dekolman', 6),
 'Preeklampsi': (r'preeklampsi|eklampsi', 7),
 'HELLP': (r'hellp', 7),
 'Toksoplazma': (r'toksoplazm|toxoplasma', 8),
 'Rubella': (r'rubella|kızamıkçık', 8),
 'CMV': (r'\bcmv\b|sitomegalo', 8),
 'Herpes': (r'herpes|\bhsv\b', 8),
 'Varisella': (r'varisella|su çiçeği|suçiçeği|\bvzv\b|vzig', 8),
 'Parvovirüs B19': (r'parvo', 8),
 'Listeria': (r'listeri', 8),
 'Sifiliz': (r'sifiliz|treponema', 8),
 'Katekolaminler': (r'dopamin|dobutamin|izoproterenol|noradrenalin', 9),
 'Nazal dekonjestan': (r'dekonjestan|oksimetazolin|psödoefedrin|nafazolin', 9),
 'β2 agonistleri': (r'salbutamol|salmeterol|formoterol|ritodrin|terbutalin', 9),
 'Dolaylı sempatomimetik': (r'amfetamin|efedrin|tiramin', 9),
 'Klonidin/metildopa': (r'klonidin|metildopa|guanfasin|rilmenidin', 10),
 'α blokerler': (r'prazosin|fenoksibenzamin|fentolamin|tamsulosin|doksazosin|terazosin', 10),
 'β blokerler': (r'propranolol|metoprolol|atenolol|labetalol|karvedilol|β bloker|beta bloker', 10),
 'Nöron blokerleri': (r'rezerpin|guanetidin|metitirozin', 10),
 'Nifedipin': (r'nifedipin', 11),
 'İndometazin': (r'indometazin', 11),
 'Atosiban': (r'atosiban', 11),
 'Magnezyum sülfat': (r'magnezyum', 11),
 'Gebelik sonlandırma': (r'gebelik sonlandırma|tahliye|istek üzerine', 12),
}
cap = collections.OrderedDict()
for f in sorted(glob.glob(D + 'b[0-9][0-9].txt')):
    n = int(os.path.basename(f)[1:3])
    cap[n] = open(f, encoding='utf-8').read().lower().split('\n')
print('hastalık'.ljust(22), ' '.join(f'B{n:02d}' for n in cap))
for ad, (rx, ev) in H.items():
    r = re.compile(rx)
    sat = {n: sum(1 for l in L if r.search(l)) for n, L in cap.items()}
    toplam = sum(sat.values())
    dis = sum(v for n, v in sat.items() if n != ev)
    print(ad.ljust(18), f'ev=B{ev:02d}', ' '.join(f'{sat[n]:3d}' for n in cap), f' | dışarıda {dis}/{toplam}')


if '--yogun' in sys.argv:
    print()
    print('Ev dışı yoğun paragraflar (280+ karakter, 3+ anahtar sözcük):')
    bulundu = 0
    for ad, (rx, ev) in H.items():
        r = re.compile(rx, re.I)
        for n, L in cap.items():
            if n == ev: continue
            for i, l in enumerate(L, 1):
                if len(l) > 280 and len(r.findall(l)) >= 3 and not l.startswith(('|', 'X:', 'S:', 'A)', 'B)', 'C)', 'D)', 'E)', '@KANCA', '- ')):
                    bulundu += 1
                    print(f'{ad} (ev B{ev:02d}) | B{n:02d}:{i} | {l[:170]}')
    print('toplam', bulundu)
    
