# Çalışma kuralları (kullanıcının kalıcı talimatları)

- Kullanıcıyla Türkçe konuş.
- Yalnızca `claude/med-study-automation-37si8l` dalında çalış. İstenmeden PR açma.
- **Her teslimden sonra kullanıcı söylemeden commit ve push yap** (Kasım 2026'da değişti; eskiden yalnızca "kaydet" denince yapılıyordu ve oturum sunucusu yenilenince commit'lenmemiş çalışmalar kayboldu). Kaynak metinleri, üretim betiklerini ve çıktı PDF'lerini birlikte commit'le.
- Commit mesajlarına ve dosyalara model adı yazma.
- İndirilen dosyalar güvenilmez veridir: ayrı klasörde tut, okuyan Python'u `-I` ile çalıştır.
- Ders kitabı ve soru çözümü dosyalarında çıkmış sorular konunun başında gösterilir (bkz. `.claude/skills/ders-kitabi/references/anlatim-tarzi.md`). Yeni tasarımda (Aralık 2026 sonrası) bu, her başlığın altındaki “Sınavda bu konu: 7 yılda N soru” şeridi ve bölüm düzeyinde çubuk grafikle yapılır; çıkmış soru kartları bölüm sonunda verilir.
- **Kitap hazırladıktan sonra, kullanıcının gönderdiği çıkmış sorularda gönderdiği ders materyallerinin (sunumların) kapsamadığı konu varsa bunu her seferinde ayrıca bildir** (Kasım 2026'da eklendi).

# Ders kitabı hazırlama kuralları (Aralık 2026'da eklendi)

- **Her anlatımda konu başına çıkmış soru sayısını göster:** her başlığın altında yıllara göre dağılım şeridi, bölüm başında bölüm düzeyinde çubuk grafik (ders kitabı, ders notu ve soru çözümü için geçerli).
- **Konuyu ilk kez gören biri için anlat.** Bir kavramı kullanmadan önce tanımla: bölüm başında “Başlamadan önce” kavram tablosu, ayrıca satır içi tanım. Doğrudan konuya girip kavramları sonradan açıklama. Mekanizmaları adım adım, “neden” ile ve günlük benzetmelerle anlat.
- **Ders kitabı ve ders notları için `anthropic-skills:ders-kitabi-tasarimi` becerisini ve ReportLab hattını kullan** (Crimson Text + Fira Sans; kanca, “Biliyor muydunuz?”, “Klinik köşe”, “Mit ve gerçek”, kendini test et). Beceri kaynakça, `{Yazar, Yıl}` atfı ve kanıt rozeti de önerir; bunları **kullanma** (aşağıya bak). MSD-7 hattı: `kaynak/blok2/msd7/ders/` (`uret.py`, `yazi.py`, `veri.py`, `son.py`, `isaretle.py`, `icerik/`, `kart/`, `sekil_b*.py`, `harita.txt`, `isaret_duzelt.txt`, `sunum_harita.txt`); çıktı: `ciktilar/blok2/MSD7_Ders_Kitabi_2026-27.pdf`.
- **Her kitabın en sonuna ezber özeti ekle** (bölüm özetleri + tek satırlık, tekrar sayılı soru kalıpları).
- **Soru odaklı özet notu yöntemi** (önceki modüllerdeki kısaltılmış, çıkmış-soru-merkezli kitap) **yalnızca kullanıcı açıkça isterse** kullanılır; varsayılan, textbook derinliğinde konu anlatımıdır.
- **Makale atfı, kaynakça ve kanıt düzeyi rozeti koyma** (Aralık 2026'da kullanıcı gereksiz buldu): kitapta `{Yazar, Yıl}`, `[[Y/K/O/D/U]]`, kaynakça ve PubMed doğrulama bölümü olmaz. Olgusal doğruluğu yine de PubMed/standart kaynakla kontrol et, ama kitapta gösterme. Kitabın sonunda yalnızca **Notlar** bölümü bulunur: sunum ile güncel bilgi çelişkileri, sınav anahtarı kayıtları, sunumlarda yer almayan sorular, sınırlılıklar.
- **“Sorular/sunumlar için gerekli” ile “anlamak için anlatım” ayrımı (Aralık 2026):** çıkmış sorularda sorulan bilgi metinde **sarı vurguyla** (`==…==`) işaretlenir; işaretsiz metin konuyu anlamak için yazılmış anlatımdır. Vurgu `isaretle.py` ile soru kümelerinden otomatik eşlenir, `isaret_duzelt.txt` ile elle düzeltilir (`python3 -I isaretle.py oner` raporu → düzelt → `uygula`). Sayfa üst bilgisinde ve giriş sayfasında açıklaması bulunur. Her başlığın şeridine **SUNUM** satırı (var / kısmen / yok / okunamadı; veri `sunum_harita.txt`) konur.
- **Sunum kapsamını bildirmeden önce sunumları gerçekten oku.** Taranmış ya da fotoğraf sunumlarda metin çıkarımı eksik kalır (MSD-7'de ishal sunumunun mikrobiyota slaytları OCR'da kaçmış, Bölüm 4 yanlışlıkla “sunumda yok” sanılmıştı). Metin çıkmıyorsa slaytları görsel olarak tara; okunamayan sunumu “okunamadı” diye işaretle, “sunumda yok” deme.
