# -*- coding: utf-8 -*-
# MSD-10 bölüm dosyası yapı denetimi. Kullanım: python3 -I araclar/yapi_denetimi.py icerik/bNN.txt   (ders/ klasöründen)
# Denetler: satırda tek ==; tablo kolon sayısı, genişlik toplamı (100), boş hücre, tablo sonrası boş satır; blok etiketleri; soru ve başlık sayısı.
# "UYARI SAYISI 0" beklenir. Notlar (dogrulama.txt) gibi bölüm olmayan dosyalarda etiket uyarıları normaldir.
import sys,re
p=sys.argv[1]
L=open(p,encoding='utf-8').read().split('\n')
bad=0
# odd '=='
for i,l in enumerate(L,1):
    if l.count('==')%2: print('TEK ==',i,l[:80]); bad+=1
# tables
i=0
while i<len(L):
    l=L[i]
    if l.startswith('|=') or l.startswith('|%') or (l.startswith('| ') and (i==0 or not L[i-1].startswith('|'))):
        j=i; widths=None; rows=[]
        while j<len(L) and L[j].startswith('|'):
            if L[j].startswith('|%'): widths=[int(x) for x in L[j][2:].split()]
            elif L[j].startswith('|='): pass
            else: rows.append((j+1,[c.strip() for c in L[j].strip().strip('|').split('|')]))
            j+=1
        if rows:
            n=len(rows[0][1])
            for ln,r in rows:
                if len(r)!=n: print('KOLON',ln,len(r),'!=',n,r[0][:40]); bad+=1
                if any(c=='' for c in r): print('BOS HUCRE',ln); bad+=1
            if widths:
                if sum(widths)!=100 or len(widths)!=n: print('GENISLIK',rows[0][0],widths,n); bad+=1
            if j<len(L) and L[j].strip()!='': print('TABLO SONRASI BOS DEGIL',j+1,L[j][:50]); bad+=1
        i=j
    else: i+=1
txt='\n'.join(L)
for t in ['@OZET','@/OZET','@YENISORULAR','@YENISORU','@/YENISORU','@SORULAR','@KAVRAMLAR','@/KAVRAMLAR']:
    c=len(re.findall('^'+re.escape(t)+r'\s*$',txt,flags=re.M))
    if c!=1: print('ETIKET',t,c); bad+=1
print('sorular:',len(re.findall(r'^T: ',txt,flags=re.M)),' basliklar:',[m for m in re.findall(r'^## (\d+\.\d+)',txt,flags=re.M)])
print('UYARI SAYISI',bad)
