# Production — Nés Pour Briller

État du dossier : 10 scènes anime 4:5 (ancre comprise) en une salve de 10, clip complet, teaser de 10 s, MP3 et deux covers composées. L'artiste n'est pas confirmé ; aucun nom nominatif n'apparaît dans les images livrées ni dans les tags. Rien n'a été publié.

Le maître audio et le LRC restent à la racine du dépôt et ne sont pas recopiés dans ce dossier. Les scripts les recherchent via les motifs de `production.json` ; ne pas remplacer le master ni publier son nom complet. L'audio a été conservé et seulement réencodé pour les fichiers vidéo/MP3.

## Fichiers principaux

- `scenes/` : 10 sources 4:5, toutes normalisées en 1080×1350 (recadrage uniforme, sans étirement).
- `covers/cover-vertical.jpg` et `covers/cover-square.jpg` : compositions scriptées depuis des illustrations IA existantes ; lettrage exact posé par `build_covers.py`.
- `livrables/clip-nes-pour-briller.mp4` : clip vertical complet (audio + 5,00 s de carte finale).
- `livrables/teaser-nes-pour-briller.mp4` : teaser de 10 secondes (300 images).
- `livrables/nes-pour-briller.mp3` : MP3 320 kb/s avec titre, album et cover carrée ; sans frame artiste.
- `verses_map.json`, `CARTE-VERS.md` : horodatages LRC conservés, crédit technique masqué, fins provisoires, corrections d'encodage consignées.
- `livrables/media-qa.json`, `cover-qa.json`, `scene-ocr-report.json`, `scan-report.json`, `typography-contrast.json` : rapports de contrôle.

## Reproduction locale

```sh
python3 -m venv .venv
.venv/bin/pip install -r productions/nos-pour-briller/requirements.txt
.venv/bin/python productions/nos-pour-briller/scripts/build_verses_map.py
.venv/bin/python productions/nos-pour-briller/scripts/build_covers.py
.venv/bin/python productions/nos-pour-briller/scripts/render_video.py --mode clip
.venv/bin/python productions/nos-pour-briller/scripts/render_video.py --mode teaser
.venv/bin/python productions/nos-pour-briller/scripts/render_video.py --mode mp3
.venv/bin/python productions/nos-pour-briller/scripts/verify_media.py
.venv/bin/python productions/nos-pour-briller/scripts/scan_deliverables.py
.venv/bin/python productions/nos-pour-briller/scripts/ocr_scenes.py
.venv/bin/python productions/nos-pour-briller/scripts/cover_qa.py
```

Le rendu vérifie le ratio natif avant d'appliquer un recadrage uniforme 4:5→9:16. Les scripts utilisent d'abord le FFmpeg système (utile dans Termux), puis `imageio-ffmpeg` comme repli. `build_covers.py` réutilise deux scènes IA et dessine le titre depuis une chaîne littérale ; il ne lance pas un modèle image.

Les fins de lignes et quelques expressions restent provisoires faute d'écoute humaine. `media-qa.json` consigne les contrôles réellement lancés ; le scanner lit octets, noms de fichiers et métadonnées, puis vérifie ses détecteurs par insertion synthétique en mémoire, sans écrire les termes interdits au rapport.
