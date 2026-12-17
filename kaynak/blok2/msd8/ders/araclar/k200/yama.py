# Bolum yama araci: orijinal (yedek440) dosyayi okur, satir numaralarina gore islem uygular, icerik/ klasorune yazar.
# Islemler ORIJINAL satir numaralari uzerindendir; betik tekrar calistirilabilir (her seferinde yedekten baslar).
import re, os
HED = "/home/user/claude/kaynak/blok2/msd8/ders/icerik/"
# Orijinal (ayrintili, 440 sayfalik) metinler git'te a6a6fbd isleminde durur; yoksa buradan cikarilir.
ORJ = "/tmp/k200_yedek440_icerik/"
def _orj_hazirla():
    import subprocess
    os.makedirs(ORJ, exist_ok=True)
    for n in range(1, 15):
        ad = f"b{n:02d}.txt"
        if not os.path.exists(ORJ + ad):
            t = subprocess.run(["git", "-C", HED, "show", f"a6a6fbd:kaynak/blok2/msd8/ders/icerik/{ad}"], capture_output=True, text=True, check=True).stdout
            open(ORJ + ad, "w", encoding="utf-8").write(t)
_orj_hazirla()

def _cift(t, a):
    return len(re.findall(re.escape(a), t)) // 2

class Dosya:
    def __init__(self, ad):
        self.ad = ad
        self.L = open(ORJ + ad, encoding="utf-8").read().split("\n")
        self.silinen = set(); self.yeni = {}; self.sonra = {}; self.hata = []
    def _s(self, a):
        if not (1 <= a <= len(self.L)): self.hata.append(f"{self.ad}: satir yok {a}"); return False
        return True
    def sil(self, a, b=None):
        for i in range(a, (b or a) + 1):
            if self._s(i): self.silinen.add(i)
    def satir(self, a, metin):
        if self._s(a): self.yeni[a] = metin
    def degis(self, a, eski, yeni, hepsi=False):
        if not self._s(a): return
        s = self.yeni.get(a, self.L[a - 1]); n = s.count(eski)
        if n == 0 or (n > 1 and not hepsi):
            self.hata.append(f"{self.ad}:{a} '{eski[:50]}' {n} kez"); return
        self.yeni[a] = s.replace(eski, yeni)
    def turuncu(self, a, alt):
        self.degis(a, alt, "~~" + alt + "~~")
    def ekle(self, a, metin):     # a. satirdan SONRA ekler (a=0: basa)
        self.sonra.setdefault(a, []).append(metin)

    # ---- satir numarasi gerektirmeyen yardimcilar (v2) ----
    def _gecerli(self):
        for i, s in enumerate(self.L, 1):
            if i not in self.silinen:
                yield i, self.yeni.get(i, s)
    def bul(self, rx, bas=1, son=10**9):
        r = re.compile(rx)
        return [i for i, s in self._gecerli() if bas <= i <= son and r.search(s)]
    def goster(self, rx, uz=160):
        for i in self.bul(rx):
            print(i, self.yeni.get(i, self.L[i-1])[:uz])
    def tek(self, alt, rx_satir=None):
        """alt metnini iceren TEK satirin numarasi (yoksa/birden cok ise hata kaydeder)"""
        adaylar = [i for i, s in self._gecerli() if alt in s and (rx_satir is None or re.search(rx_satir, s))]
        if len(adaylar) != 1:
            self.hata.append(f"{self.ad}: '{alt[:50]}' {len(adaylar)} satirda"); return None
        return adaylar[0]
    def tur(self, alt):
        """alt metnini turuncu isaretle (satir numarasi gerekmez)"""
        i = self.tek(alt)
        if i: self.degis(i, alt, "~~" + alt + "~~")
    def turs(self, *alts):
        """her alt metni (tek satirda benzersiz bulunursa) turuncu isaretle; bulunamayani yalnizca bildir"""
        for alt in alts:
            adaylar = [i for i, s in self._gecerli() if alt in s]
            if len(adaylar) != 1:
                print(f"  [turs atlandi] {len(adaylar)} satir: {alt[:60]}"); continue
            i = adaylar[0]; sat = self.yeni.get(i, self.L[i-1])
            a = sat.index(alt)
            # sari ya da turuncu icindeyse atla
            ont = sat[:a]
            if ont.count("==") % 2 == 1 or ont.count("~~") % 2 == 1:
                print(f"  [turs atlandi: vurgu icinde] {alt[:60]}"); continue
            self.yeni[i] = sat.replace(alt, "~~" + alt + "~~", 1)
    def ara_degis(self, eski, yeni):
        i = self.tek(eski)
        if i: self.degis(i, eski, yeni)
    def sil_satir(self, rx):
        """regex ile eslesen TEK satiri sil"""
        l = self.bul(rx)
        if len(l) != 1: self.hata.append(f"{self.ad}: sil_satir '{rx[:40]}' {len(l)} satir"); return
        self.sil(l[0])
    def blok(self, rx_bas, rx_son=r"^(#{1,3} |@YENISORULAR|@SORULAR|@OZET|@/KAVRAMLAR)"):
        """rx_bas ile eslesen tek satirdan, rx_son'a uyan siradaki satira kadar (o satir haric) numara araligi"""
        l = self.bul(rx_bas)
        if len(l) != 1: self.hata.append(f"{self.ad}: blok '{rx_bas[:40]}' {len(l)} satir"); return None
        a = l[0]; b = a
        for i, s in self._gecerli():
            if i > a and re.search(rx_son, s): break
            b = i
        return a, b
    def blok_sil(self, rx_bas, rx_son=r"^(#{1,3} |@YENISORULAR|@SORULAR|@OZET|@/KAVRAMLAR)"):
        r = self.blok(rx_bas, rx_son)
        if r: self.sil(*r)
    def yeni_sorular(self, tutulacak):
        """T: satirinda verilen ifadelerden birini icerenleri tut, ote kalan @YENISORU bloklarini sil"""
        tl = self.bul(r"^T: ")
        bitis = self.bul(r"^@/YENISORU")
        if not tl or len(bitis) != 1: self.hata.append(f"{self.ad}: yeni soru yapisi"); return
        sonu = bitis[0]
        tutulan = []
        for k, a in enumerate(tl):
            b = (tl[k+1] if k + 1 < len(tl) else sonu) - 1
            ad_ = self.yeni.get(a, self.L[a-1])
            if any(x in ad_ for x in tutulacak): tutulan.append(ad_)
            else: self.sil(a, b)
        eksik = [x for x in tutulacak if not any(x in s for s in tutulan)]
        if eksik: self.hata.append(f"{self.ad}: yeni soru bulunamadi {eksik}")
        print(f"  yeni sorular: {len(tutulan)}/{len(tl)}")
    def ozet(self, maddeler):
        a = self.bul(r"^@OZET"); b = self.bul(r"^@/OZET")
        if len(a) != 1 or len(b) != 1: self.hata.append(f"{self.ad}: ozet yapisi"); return
        self.sil(a[0] + 1, b[0] - 1)
        for m in maddeler: self.ekle(a[0], "- " + m)
    def kes(self, bas, son="", yerine=""):
        """bas ile baslayan metinden son'un sonuna kadar olan kismi (ayni satirda) sil / yerine koy"""
        i = self.tek(bas)
        if not i: return
        s = self.yeni.get(i, self.L[i-1]); a = s.index(bas)
        if son:
            b = s.find(son, a + len(bas) - len(son) if son in bas else a + len(bas))
            if b < 0: self.hata.append(f"{self.ad}:{i} kes son yok '{son[:40]}'"); return
            e = b + len(son)
        else:
            e = len(s)
        yn = s[:a] + yerine + s[e:]
        self.yeni[i] = yn.replace("  ", " ").rstrip() if not s[e:].strip() else yn.replace("  ", " ")
    def yaz(self, kuru=False):
        if self.hata:
            print("HATA:"); [print("  ", h) for h in self.hata]; raise SystemExit(1)
        out = []
        for a in self.sonra.get(0, []): out.append(a)
        for i, s in enumerate(self.L, 1):
            if i not in self.silinen: out.append(self.yeni.get(i, s))
            for a in self.sonra.get(i, []): out.append(a)
        yeni = "\n".join(out)
        eski = "\n".join(self.L)
        if not kuru:
            open(HED + self.ad, "w", encoding="utf-8").write(yeni)
        f = lambda t, k: len(re.findall(re.escape(k), t)) // 2
        print(f"{self.ad}: {len(eski.encode())//1000}k -> {len(yeni.encode())//1000}k bayt; sari {f(eski,'==')} -> {f(yeni,'==')}; turuncu {f(eski,'~~')} -> {f(yeni,'~~')}")
