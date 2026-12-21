#!/bin/bash
# kitap.sh <ders> "<başlık>" "<altlık>": src/*.txt → html → pdf
set -e
K="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$K/build/md2book.py" "$K/kitaplar/$1/src" "$K/kitaplar/$1"
cd "$K" && bash build/build.sh "$K/kitaplar/$1" "$2" "$3"
