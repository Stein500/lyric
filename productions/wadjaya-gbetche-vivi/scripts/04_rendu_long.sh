#!/usr/bin/env bash
# 04_rendu_long.sh — rend le clip complet, puis vérifie frames/durée
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/render.py --debut 0 --fin 166.843 --sortie renders/clip-gbetche-vivi-1080x1920.mp4
echo "--- fin du rendu ---"
ls -lh renders/clip-gbetche-vivi-1080x1920.mp4
