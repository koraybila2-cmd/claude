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
- **Ders kitabı ve ders notları için `anthropic-skills:ders-kitabi-tasarimi` becerisini ve ReportLab hattını kullan** (Crimson Text + Fira Sans; kanca, kanıt rozetleri, “Biliyor muydunuz?”, “Klinik köşe”, “Mit ve gerçek”, kendini test et, kaynakça). MSD-7 hattı: `kaynak/blok2/msd7/ders/` (`uret.py`, `yazi.py`, `veri.py`, `son.py`, `icerik/`, `kart/`, `sekil_b*.py`, `harita.txt`); çıktı: `ciktilar/blok2/MSD7_Ders_Kitabi_2026-27.pdf`.
- **Her kitabın en sonuna ezber özeti ekle** (bölüm özetleri + tek satırlık, tekrar sayılı soru kalıpları).
- **Soru odaklı özet notu yöntemi** (önceki modüllerdeki kısaltılmış, çıkmış-soru-merkezli kitap) **yalnızca kullanıcı açıkça isterse** kullanılır; varsayılan, textbook derinliğinde konu anlatımıdır.
- Her olgusal iddia `{Yazar, Yıl}` atfı ve PubMed ile doğrulanmış kaynakçayla desteklenir; doğrulanamayanlar `[[U]]` ile işaretlenir; kitabın sonunda doğrulama notları bölümü bulunur.
