#!/bin/bash
# Kullanim: ./yap.sh <kitap> [cikti.pdf]   -> yapi denetimi + uretim + gonderme/yetim/artik denetimleri
set -e; cd "$(dirname "$0")"; export D2K3_KITAP=$1; [ -n "$2" ] && export D2K3_CIKTI=$2
# Kaynak kurali: Pamukkale (PAU) izi varsa uretim durur (bkz. ../KAYNAK_KURALI.md)
if grep -rniE 'pamukkale|paü|pau\.edu|d2m18|modül 18|msd-?[0-9]' $1/icerik $1/sorular.txt $1/sunum_harita.txt; then echo "DURDU: PAU kaynagi bulundu"; exit 1; fi
for f in $1/icerik/b[0-9][0-9].txt; do python3 araclar/yapi_denetimi.py $f | grep -v "^sorular\|SAYISI 0" | sed "s|^|$(basename $f) |" || true; done
python3 uret.py; P=${2:-../../../ciktilar/d2k3/$(python3 -c "import json;print(json.load(open('$1/ayar.json'))['dosya'])")}
python3 araclar/capraz_gonderme.py | tail -8; python3 araclar/yetim_baslik.py "$P" | tail -6; pdfinfo "$P" | grep Pages
pdftotext -layout "$P" - | grep -nE '==|@[A-Z]{3,}|\|%|\|=|\*\*|UYARI|<sup|<sub|&lt;|&amp;|■|□|\(cid:' | head || true
