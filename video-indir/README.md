# Video indirici

Bağlantısı verilen sayfadaki videoyu indirir. Arka planda yt-dlp kullanır.

## Claude ile
Bu depoya bağlı bir oturumda bağlantıyı gönderip "indir" demek yeterli. Bulut ortamının ağ ayarı o siteye izin vermelidir.

## Kendi bilgisayarında
Python 3.10+ gerekir. YouTube için ayrıca Node.js kur.

    python3 video-indir/indir.py "https://…"

Windows'ta `python3` yerine `py` yaz. Dosyalar `video-indir/indirilenler/` klasörüne iner.

    --ses               yalnızca ses
    --kalite 720        en çok 720p
    --liste             oynatma listesinin tamamı
    --tarayici chrome   tarayıcında giriş yaptığın siteler için

Yalnızca indirme hakkın olan içerikler için kullan. DRM korumalı yayınlar (Netflix, Disney+ vb.) indirilemez.
