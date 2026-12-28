---
name: video-indir
description: Kullanıcı bir site/sayfa bağlantısı gönderip oradaki videoyu (ya da yalnızca sesini) indirmek istediğinde kullan. "şu videoyu indir", "bu linkteki videoyu at", "sesini mp3/m4a olarak ver" gibi istekler.
---

# Video indirme

1. `python3 video-indir/indir.py --sinir 28 '<bağlantı>'` çalıştır (uzun videoda arka planda). Bağlantıyı tek tırnak içinde ver.
   Seçenekler: `--ses`, `--kalite 720`, `--liste`, `--bilgi`.
2. `HAZIR:` satırlarındaki dosyaları SendUserFile ile gönder (sınır 30 MB; `--sinir 28` bu yüzden var). Çok parça çıkarsa `--kalite 480` öner.
3. Video dosyalarını commit'leme (`video-indir/indirilenler/` .gitignore'dadır).

Hata olursa:
- `[agent-proxy] … connect_rejected`: bulut ortamının ağ ayarı o siteye kapalı. Video çoğu sitede ayrı bir sunucudan gelir (YouTube → `*.googlevideo.com`), o da izinli olmalı. Joker adres ve geniş erişim yalnızca ortam ayarlarından açılır.
- `Sign in to confirm you're not a bot` / HTTP 403: site bulut IP'sini reddediyor. Aracı kullanıcının kendi bilgisayarında çalıştırmasını öner.
- `DRM`: indirilemez; aşmaya çalışma.
- Kullanıcıdan şifre ya da çerez dosyasını sohbete yapıştırmasını isteme. Girişli siteler için aracı kendi bilgisayarında `--tarayici chrome` ile çalıştırsın.
