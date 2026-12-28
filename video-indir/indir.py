#!/usr/bin/env python3
"""Bağlantısı verilen sayfadaki videoyu indirir (yt-dlp + ffmpeg).

kullanım:
  python3 video-indir/indir.py <bağlantı> [<bağlantı> ...]
  --kalite 720     en çok bu yükseklik (varsayılan 1080)
  --ses            yalnızca ses (m4a)
  --liste          oynatma listesinin tamamı (varsayılan: tek video)
  --bilgi          indirmeden başlığı, süreyi ve kaliteleri göster
  --cerez DOSYA    kendi hesabınla açılan sayfalar için cookies.txt
  --tarayici AD    çerezleri bu bilgisayardaki tarayıcıdan al (chrome, firefox, safari, edge)
  --sinir MB       bundan büyük dosyayı sırayla izlenebilen parçalara böl
  --klasor YOL     kayıt klasörü (varsayılan: video-indir/indirilenler)

İlk çalıştırmada yt-dlp'yi bu klasördeki .ortam içine kurar. DRM korumalı yayınlar indirilemez.
"""
import argparse, math, os, shutil, subprocess, sys, time, venv
from pathlib import Path

BURASI = Path(__file__).resolve().parent
ORTAM = BURASI / ".ortam"
PY = ORTAM / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
YENILEME_GUN = 7          # siteler sık değişir; eski yt-dlp en yaygın hata nedenidir


def ortami_hazirla():
    damga = ORTAM / "guncellendi"
    if damga.exists() and time.time() - damga.stat().st_mtime < YENILEME_GUN * 86400:
        return
    print("yt-dlp kuruluyor / güncelleniyor…", file=sys.stderr)
    if not PY.exists():
        venv.create(ORTAM, with_pip=True)
    s = subprocess.run([str(PY), "-m", "pip", "install", "-q", "-U", "yt-dlp[default]", "imageio-ffmpeg"])
    if s.returncode == 0:
        damga.touch()
    elif not damga.exists():
        sys.exit("HATA: yt-dlp kurulamadı.")


def ffmpeg_bul():
    yol = shutil.which("ffmpeg")
    if yol:
        return yol
    s = subprocess.run([str(PY), "-c", "import imageio_ffmpeg as i; print(i.get_ffmpeg_exe())"],
                       capture_output=True, text=True, check=True)
    return s.stdout.strip()


def sure_sn(ffmpeg, dosya):
    cikti = subprocess.run([ffmpeg, "-hide_banner", "-i", str(dosya)], capture_output=True, text=True).stderr
    for satir in cikti.splitlines():
        if "Duration:" in satir and "N/A" not in satir:
            s, d, sn = satir.split("Duration:")[1].split(",")[0].strip().split(":")
            return int(s) * 3600 + int(d) * 60 + float(sn)
    return None


def mp4_yap(ffmpeg, dosya):
    """MP4 değilse MP4'e çevirir: önce yeniden kodlamadan, olmazsa H.264 + AAC olarak. Başaramazsa özgün dosya kalır."""
    if dosya.suffix.lower() == ".mp4":
        return dosya
    hedef, gecici = dosya.with_suffix(".mp4"), dosya.with_suffix(".gecici.mp4")
    print(f"MP4'e çevriliyor: {dosya.name}", file=sys.stderr)
    for kodek in (["-c", "copy"],
                  ["-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                   "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2", "-c:a", "aac"]):
        s = subprocess.run([ffmpeg, "-v", "error", "-y", "-i", str(dosya), "-map", "0:v:0", "-map", "0:a?", *kodek,
                            "-movflags", "+faststart", str(gecici)], capture_output=True, text=True)
        if s.returncode == 0:
            gecici.replace(hedef)
            dosya.unlink()
            return hedef
    gecici.unlink(missing_ok=True)
    print(f"UYARI: MP4'e çevrilemedi, özgün dosya bırakıldı: {s.stderr.strip()[-300:]}", file=sys.stderr)
    return dosya


def bol(ffmpeg, dosya, sinir_mb):
    """Yeniden kodlamadan böler. Kesim anahtar karelere denk geldiği için sığana dek parça sayısı artırılır."""
    sinir = sinir_mb * 1_000_000
    if dosya.stat().st_size <= sinir:
        return [dosya]
    sure = sure_sn(ffmpeg, dosya)
    if not sure:
        print(f"UYARI: süre okunamadı, bölünmedi: {dosya}", file=sys.stderr)
        return [dosya]
    n = math.ceil(dosya.stat().st_size / (sinir * 0.92))
    for _ in range(8):
        kls = dosya.parent / (dosya.stem + "_parcalar")
        shutil.rmtree(kls, ignore_errors=True)
        kls.mkdir()
        subprocess.run([ffmpeg, "-v", "error", "-i", str(dosya), "-map", "0:v?", "-map", "0:a?", "-c", "copy",
                        "-f", "segment", "-segment_time", str(sure / n), "-reset_timestamps", "1",
                        str(kls / ("parca_%02d" + dosya.suffix)).replace("\\", "/")], check=True)
        parcalar = sorted(kls.iterdir())
        if all(p.stat().st_size <= sinir for p in parcalar):
            return parcalar
        n = math.ceil(n * 1.3)
    print(f"UYARI: bazı parçalar {sinir_mb} MB sınırının üstünde kaldı.", file=sys.stderr)
    return parcalar


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("baglanti", nargs="+")
    a.add_argument("--kalite", type=int, default=1080)
    a.add_argument("--ses", action="store_true")
    a.add_argument("--liste", action="store_true")
    a.add_argument("--bilgi", action="store_true")
    a.add_argument("--cerez")
    a.add_argument("--tarayici")
    a.add_argument("--sinir", type=float)
    a.add_argument("--klasor", default=str(BURASI / "indirilenler"))
    s = a.parse_args()
    for b in s.baglanti:
        if not b.lower().startswith(("http://", "https://")):
            a.error(f"http(s) bağlantısı değil: {b}")

    ortami_hazirla()
    ffmpeg = ffmpeg_bul()
    kls = Path(s.klasor).expanduser().resolve()
    kls.mkdir(parents=True, exist_ok=True)
    kayit = kls / f".son_{os.getpid()}.txt"

    k = [str(PY), "-m", "yt_dlp", "--ignore-config", "--ffmpeg-location", ffmpeg,
         "--yes-playlist" if s.liste else "--no-playlist",
         "--retries", "5", "--socket-timeout", "30"]
    if shutil.which("node"):
        k += ["--js-runtimes", "node"]           # YouTube için gerekli
    if os.environ.get("SSL_CERT_FILE"):
        k += ["--compat-options", "no-certifi"]  # vekil sunucunun sertifikası sistem deposundadır
    if s.cerez:
        k += ["--cookies", s.cerez]
    if s.tarayici:
        k += ["--cookies-from-browser", s.tarayici]
    if s.bilgi:
        sys.exit(subprocess.run(k + ["--print", "%(title)s | %(duration_string)s | %(extractor)s",
                                     "--list-formats", "--", *s.baglanti]).returncode)
    if s.ses:
        k += ["-f", "ba[ext=m4a]/ba/b", "-x", "--audio-format", "m4a"]
    else:
        # iPhone/QuickTime da açsın diye aynı çözünürlükte H.264 + AAC öncelikli
        k += ["-f", "bv*+ba/b", "-S", f"res:{s.kalite},vcodec:h264,acodec:aac,ext:mp4:m4a",
              "--merge-output-format", "mp4/mkv"]
    k += ["-P", str(kls), "-o", "%(title).80B [%(id).40B].%(ext)s", "--windows-filenames",
          "--print-to-file", "after_move:filepath", str(kayit), "--progress", "--newline", "--progress-delta", "5",
          "--", *s.baglanti]
    kod = subprocess.run(k).returncode

    dosyalar = []
    if kayit.exists():
        dosyalar = [Path(x) for x in dict.fromkeys(kayit.read_text(encoding="utf-8").splitlines()) if x]
        kayit.unlink()
    for d in dosyalar:
        if not s.ses:
            d = mp4_yap(ffmpeg, d)
        for p in bol(ffmpeg, d, s.sinir) if s.sinir else [d]:
            print(f"HAZIR: {p} ({p.stat().st_size / 1e6:.1f} MB)")
    if kod or not dosyalar:
        print("HATA: indirilemeyen bağlantı var; nedeni yukarıdaki ERROR satırında.", file=sys.stderr)
        sys.exit(kod or 1)


if __name__ == "__main__":
    main()
