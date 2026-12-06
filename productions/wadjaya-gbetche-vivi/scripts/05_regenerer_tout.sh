#!/usr/bin/env bash
# 05_regenerer_tout.sh — régénère clip + teaser + MP3, puis vérifie les interdits.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== 1/4 clip =="
python3 scripts/render.py --debut 0 --fin 166.843 \
  --sortie renders/clip-gbetche-vivi-1080x1920.mp4

echo "== 2/4 teaser =="
# teaser : on garde l'extrait du refrain, mais SANS jamais afficher le crédit
python3 scripts/render.py --debut 71.30 --fin 81.30 \
  --sortie renders/teaser-10s-1080x1920.mp4

echo "== 3/4 mp3 =="
FF=$(python3 -c "import imageio_ffmpeg;print(imageio_ffmpeg.get_ffmpeg_exe())")
# le motif est obligatoire : un simple *.ogg prendrait le premier fichier venu
SRC=$(ls ../../Wadjaya\ -\ Gb*tch*\ Vivi*.ogg 2>/dev/null | head -1)
[ -n "$SRC" ] || { echo "ERREUR : maître introuvable"; exit 1; }
$FF -y -v error -i "$SRC" -vn -map_metadata -1 -ac 2 -ar 48000 \
  -c:a libmp3lame -b:a 320k renders/wadjaya-gbetche-vivi.mp3
python3 scripts/07_tags_mp3.py

echo "== 4/4 vérification des interdits =="
MOT_INTERDIT="${MOT_INTERDIT:-treblo}" python3 scripts/06_verif_interdits.py
