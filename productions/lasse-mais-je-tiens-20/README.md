# Production — Lassé Mais Je Tiens

État du dossier : 20 scènes anime 4:5 (ancre comprise) en deux salves de 10, clip complet, teaser de 10 s, MP3 et deux covers composées. L'artiste n'est pas confirmé ; aucun nom nominatif n'apparaît dans les images livrées ni dans les tags. Rien n'a été publié.

Le maître audio et le LRC restent à la racine du dépôt et ne sont pas recopiés dans ce dossier. Les scripts les recherchent via les motifs de `production.json`. L'audio a été conservé et seulement réencodé pour les fichiers vidéo/MP3.

## Fichiers principaux

- `scenes/salve-a/`, `scenes/salve-b/` : 20 sources 4:5, toutes normalisées en 1080×1350 (recadrage uniforme, sans étirement).
- `covers/cover-vertical.jpg` et `covers/cover-square.jpg` : compositions scriptées depuis des illustrations IA existantes ; lettrage exact posé par `build_covers.py`.
- `livrables/clip-lasse-mais-je-tiens.mp4` : clip vertical complet (audio + 5,00 s de carte finale).
- `livrables/teaser-lasse-mais-je-tiens.mp4` : teaser de 10 secondes (300 images).
- `livrables/lasse-mais-je-tiens.mp3` : MP3 320 kb/s avec titre, album et cover carrée ; sans frame artiste.
- `verses_map.json` : horodatages LRC conservés, signature technique masquée, fins provisoires.
- `livrables/media-qa.json`, `cover-qa.json`, `scene-ocr-report.json`, `scan-report.json`, `typography-contrast.json`, `frame-ocr-report.json` : rapports de contrôle.

## Badge animé

Le badge en haut est dessiné dans la **même police Caveat 700** et la **même écriture chaotique bornée** que les paroles (rotation, échelle, ondulation), et **alterne** `WTBW` ↔ `Lassé Mais Je Tiens` avec un fondu croisé (l'artiste n'est pas confirmé). Opacité ≤ 0,78.

## Paroles : taille et lisibilité

Les paroles sont volontairement **environ 2× plus grosses** que la moyenne (base **132 px** en Caveat 700, contre 66 px dans une mise en page classique), avec un **halo épais quasi opaque** choisi parmi encre crème/noir/doré. Le choix se fait sur les extrémités de luminance du fond mesuré **sous les glyphes réels** (percentiles 10 et 90) : le halo doit contraster avec les deux extrémités, pas seulement avec la moyenne. Le remplissage est posé **par-dessus** le halo (alpha-over), en une seule encre par vers. Largeur maximale 740 px, 5 lignes maximum, écriture chaotique déterministe (rotation, échelle et jitter bornés par glyphe, avancées naturelles).

## Reproduction locale

```sh
python3 -m venv .venv
.venv/bin/pip install -r productions/lasse-mais-je-tiens-20/requirements.txt
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/build_verses_map.py
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/normalize_scenes.py
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/build_covers.py
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/render_video.py --mode clip
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/render_video.py --mode teaser
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/render_video.py --mode mp3
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/verify_media.py
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/scan_deliverables.py
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/ocr_scenes.py
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/cover_qa.py
.venv/bin/python productions/lasse-mais-je-tiens-20/scripts/frame_ocr.py
```

Le rendu vérifie le ratio natif avant d'appliquer un recadrage uniforme 4:5→9:16. Les scripts utilisent d'abord le FFmpeg système (utile dans Termux), puis `imageio-ffmpeg` comme repli. `build_covers.py` réutilise deux scènes IA et dessine le titre depuis une chaîne littérale ; il ne lance pas un modèle image.

Les fins de lignes et quelques expressions restent provisoires faute d'écoute humaine. `media-qa.json` consigne les contrôles réellement lancés ; le scanner lit octets, noms de fichiers et métadonnées, puis vérifie ses détecteurs par insertion synthétique en mémoire, sans écrire les termes interdits au rapport.
