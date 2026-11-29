#!/bin/sh
# get-marielle.sh — télécharge tout le pack Marielle, reprend après coupure.
set -u
DEST="${1:-$HOME/storage/shared/MARIELLE}"
mkdir -p "$DEST" || exit 1
cd "$DEST" || exit 1
get() {
  url="$1"; out="$2"
  want=$(curl -sIL --connect-timeout 20 "$url" | tr -d '\r' | awk 'BEGIN{IGNORECASE=1}/^content-length:/{v=$2}END{print v+0}')
  for i in 1 2 3 4 5 6 7 8 9 10; do
    have=$(stat -c%s "$out" 2>/dev/null || echo 0)
    if [ "$want" -gt 0 ] && [ "$have" -ge "$want" ]; then echo "  ✓ $out"; return 0; fi
    curl -L -C - --retry 5 --retry-all-errors --retry-delay 3 \
         --connect-timeout 20 --speed-limit 1024 --speed-time 30 -sS -f -o "$out" "$url" && continue
    have2=$(stat -c%s "$out" 2>/dev/null || echo 0)
    if [ "$have2" -le "$have" ]; then
      echo "  ↻ reprise impossible, on recommence $out"
      curl -L --retry 5 --retry-all-errors --retry-delay 3 \
           --connect-timeout 20 --speed-limit 1024 --speed-time 30 -sS -f -o "$out" "$url" && continue
    fi
    echo "  … coupure ($have2/$want), reprise dans 4 s"; sleep 4
  done
  echo "  ✗ incomplet : $out"; return 1
}

echo "[1/12] FILM-MARIELLE-9x16.mp4"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/FILM-MARIELLE-9x16.mp4" "FILM-MARIELLE-9x16.mp4"
echo "[2/12] COVER-MARIELLE-1080x1920.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/COVER-MARIELLE-1080x1920.jpg" "COVER-MARIELLE-1080x1920.jpg"
echo "[3/12] MARIELLE-01-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-01-1080x1350.jpg" "MARIELLE-01-1080x1350.jpg"
echo "[4/12] MARIELLE-02-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-02-1080x1350.jpg" "MARIELLE-02-1080x1350.jpg"
echo "[5/12] MARIELLE-03-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-03-1080x1350.jpg" "MARIELLE-03-1080x1350.jpg"
echo "[6/12] MARIELLE-04-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-04-1080x1350.jpg" "MARIELLE-04-1080x1350.jpg"
echo "[7/12] MARIELLE-05-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-05-1080x1350.jpg" "MARIELLE-05-1080x1350.jpg"
echo "[8/12] MARIELLE-06-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-06-1080x1350.jpg" "MARIELLE-06-1080x1350.jpg"
echo "[9/12] MARIELLE-07-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-07-1080x1350.jpg" "MARIELLE-07-1080x1350.jpg"
echo "[10/12] MARIELLE-08-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-08-1080x1350.jpg" "MARIELLE-08-1080x1350.jpg"
echo "[11/12] MARIELLE-09-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-09-1080x1350.jpg" "MARIELLE-09-1080x1350.jpg"
echo "[12/12] MARIELLE-10-1080x1350.jpg"
get "https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/livrables/visuels/MARIELLE-10-1080x1350.jpg" "MARIELLE-10-1080x1350.jpg"

echo
echo "Terminé : $DEST"
ls -lh
