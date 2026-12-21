# MSD-8: bölüm × hastalık dağınıklık matrisi ("tek ev" kuralı denetimi).
# Kullanım: python3 -I araclar/dagilim_matrisi.py [--yogun]
# Satır sayıları hastalık anahtar sözcüklerinin her bölümde kaç satırda geçtiğini gösterir; "dışarıda" ev bölümü dışındaki satırlardır.
# --yogun: ev dışı bölümlerde bir hastalığa ayrılmış uzun paragrafları listeler (evde olmayan yeni bilgi var mı bakmak için).
# -*- coding: utf-8 -*-
import re, glob, os, sys, collections
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'icerik') + os.sep
H = {
 'Sıtma': (r'sıtma|plasmodium|malarya|falciparum|anopheles|antimalaryal', 10),
 'Bruselloz': (r'bruselloz|brucella|brusella', 6),
 'Q ateşi': (r'q ateşi|q humması|coxiella', 7),
 'Rickettsia': (r'rickettsia|riketsiyoz|tifüs|benekli ateş|orientia|şiggil', 7),
 'Tularemi': (r'tularemi|francisella', 7),
 'Bartonella': (r'bartonella|kedi tırmığı', 7),
 'Anaplasma/Ehrlichia': (r'anaplasma|ehrlichia|erlişiyoz|anaplazmoz', 7),
 'Lyme/Borrelia': (r'lyme|borrelia|dönek ateş', 8),
 'Leptospiroz': (r'leptospir', 8),
 'Şarbon': (r'şarbon|anthrax|bacillus anthracis', 8),
 'Veba': (r'\bveba\b|yersinia pestis', 8),
 'KKKA': (r'kkka|kırım.kongo|nairovir', 9),
 'Dang': (r'\bdang\b|dengue', 9),
 'Zika': (r'zika', 9),
 'Chikungunya': (r'chikungunya|çikungunya', 9),
 'Sarı humma': (r'sarı humma', 9),
 'Hanta': (r'hanta', 9),
 'Ebola/Lassa': (r'ebola|lassa', 9),
 'Kuş gribi': (r'kuş gribi|h5n1', 9),
 'Layşmanyaz': (r'layşman|leishmania|kala.azar|şark çıbanı', 11),
 'Chagas': (r'chagas|t\. cruzi|trypanosoma cruzi', 11),
 'Uyku hastalığı': (r'uyku hastalığı|tsetse|gambiense|rhodesiense', 11),
 'Toksoplazma': (r'toksoplazm|toxoplasma', 11),
 'Filarya': (r'filarya|wuchereria|onchocerca|loa loa', 12),
 'Şistozomiyaz': (r'şistozom|schistosoma|bilharz', 12),
 'Ekinokokkoz': (r'ekinokok|echinococcus|kist hidatik', 12),
 'Amebiyaz': (r'amebiyaz|entamoeba|e\. histolytica', 13),
 'Giardiyaz': (r'giardi', 13),
 'Babesiyoz': (r'babesi', 10),
 'Uyuz': (r'uyuz|sarcoptes', 5),
 'Pediküloz': (r'pediküloz|bit enfestasyon|pediculus', 5),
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
    dis = sum(v for n, v in sat.items() if n != ev and n != 14)
    print(ad.ljust(18), f'ev=B{ev:02d}', ' '.join(f'{sat[n]:3d}' for n in cap), f' | dışarıda {dis}/{toplam}')


if '--yogun' in sys.argv:
    print()
    print('Ev dışı yoğun paragraflar (280+ karakter, 3+ anahtar sözcük):')
    bulundu = 0
    for ad, (rx, ev) in H.items():
        r = re.compile(rx, re.I)
        for n, L in cap.items():
            if n in (ev, 14): continue
            for i, l in enumerate(L, 1):
                if len(l) > 280 and len(r.findall(l)) >= 3 and not l.startswith(('|', 'X:', 'S:', 'A)', 'B)', 'C)', 'D)', 'E)', '@KANCA', '- ')):
                    bulundu += 1
                    print(f'{ad} (ev B{ev:02d}) | B{n:02d}:{i} | {l[:170]}')
    print('toplam', bulundu)
    
