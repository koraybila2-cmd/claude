# MSD-10: bölüm × konu dağınıklık matrisi ("tek ev" kuralı denetimi).
# Kullanım: python3 -I araclar/dagilim_matrisi.py [--yogun]
# Satır sayıları hastalık anahtar sözcüklerinin her bölümde kaç satırda geçtiğini gösterir; "dışarıda" ev bölümü dışındaki satırlardır.
# --yogun: ev dışı bölümlerde bir hastalığa ayrılmış uzun paragrafları listeler (evde olmayan yeni bilgi var mı bakmak için).
# -*- coding: utf-8 -*-
import re, glob, os, sys, collections
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'icerik') + os.sep
H = {
 'Elementer lezyonlar': (r'\bmakül|\bpapül|\bvezikül|\bbül\b|\bpüstül', 1),
 'Diyaskopi': (r'diyaskopi', 1),
 'Kondom/eş tedavisi': (r'kondom|eş tedavisi|partner tedavisi', 2),
 'Gonore': (r'gonore|gonorrhoeae|gonokok', 3),
 'Klamidya': (r'klamidya|chlamydia|trachomatis', 3),
 'Mikoplazma/üreaplazma': (r'mikoplazma|mycoplasma|ureaplasma|üreaplazma', 3),
 'PID': (r'\bpid\b|pelvik inflamatu', 3),
 'Bakteriyel vajinoz': (r'bakteriyel vajinoz|gardnerella|clue', 4),
 'Trikomonas': (r'trikomon|trichomonas', 4),
 'Kandida vajiniti': (r'kandida vajinit|vulvovajinal kandid', 4),
 'Genital herpes': (r'herpes|\bhsv\b', 5),
 'Şankroid': (r'şankroid|ducreyi', 5),
 'LGV': (r'\blgv\b|lenfogranüloma', 5),
 'Donovanoz': (r'donovan|granüloma inguinale|granulomatis', 5),
 'HPV/siğil': (r'\bhpv\b|siğil|kondiloma aküminat', 5),
 'Molluskum': (r'mollusk', 5),
 'Sifiliz kliniği': (r'şankr\b|kondiloma lata|rozeol|\bgom\b|hutchinson', 6),
 'T. pallidum': (r'pallidum', 6),
 'Sifiliz testleri': (r'\bvdrl\b|\brpr\b|fta-abs|tpha|tppa|nontreponemal', 7),
 'HIV genleri': (r'\bgp120\b|\bgp41\b|\bgag\b|\bvif\b|\bnef\b|\bvpu\b', 8),
 'Kısıtlama faktörleri': (r'apobec|samhd1|tetherin|trim5', 8),
 'CD4 kaybı/immün yanıt': (r'cd4\+? t|cd8\+? t|mhc-i', 9),
 'AIDS tanımlayıcı': (r'aids tanımla|kaposi|pnömosist|jirovecii', 10),
 'HIV testleri': (r'western blot|4\. kuşak|p24 antijen|ayırt edici', 11),
 'Candida türleri': (r'glabrata|krusei|auris|dubliniensis|parapsilosis', 12),
 'KMK': (r'mukokutanöz kandid', 12),
 'Amfoterisin B': (r'amfoterisin', 13),
 'Azoller': (r'flukonazol|itrakonazol|ketokonazol|vorikonazol|posakonazol', 13),
 'Ekinokandinler': (r'ekinokandin|kaspofungin|mikafungin', 13),
 'Tetrasiklinler': (r'tetrasiklin|doksisiklin|minosiklin|tigesiklin', 14),
 'Makrolidler': (r'makrolid|azitromisin|klaritromisin|eritromisin', 14),
 'Etik ilkeler': (r'özerkli|yarar sağlama|zarar vermeme|etik ikilem', 15),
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
    
