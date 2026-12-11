# Production — En Dessous — Le Monstre Réveillé

État du dossier au 11 décembre 2026 : 20 scènes finalisées en deux salves de 10 (ancre incluse), clip complet, teaser de 10 s, MP3 et deux covers composées. L'artiste n'est pas confirmé; aucun nom n'apparaît dans les images livrées ou les tags. Rien n'a été publié.

Le maître audio et le LRC restent à la racine du dépôt et ne sont pas recopiés dans ce dossier. Les scripts les recherchent via les motifs de `production.json`; ne pas remplacer le master ni publier son nom complet. L'audio a été conservé et seulement réencodé pour les fichiers vidéo/MP3.

## Fichiers principaux

- `scenes/salve-a/` et `scenes/salve-b/` : sources 4:5, toutes en 1080×1350.
- `previews/salve-a-10-scenes.jpg` et `previews/salve-b-10-scenes.jpg` : planches des salves.
- `livrables/clip-en-dessous-monstre-reveille.mp4` : clip vertical complet.
- `livrables/teaser-en-dessous-monstre-reveille.mp4` : teaser de 10 secondes.
- `livrables/en-dessous-monstre-reveille.mp3` : MP3 320 kb/s avec titre, album et cover carrée; sans frame artiste.
- `covers/cover-vertical.jpg` et `covers/cover-square.jpg` : composition scriptée à partir d'illustrations IA existantes; lettrage exact vérifié.
- `verses_map.json`, `CARTE-VERS.md` : horodatages LRC conservés, crédits techniques masqués, fins provisoires.
- `livrables/media-qa.json`, `cover-qa.json`, `scene-ocr-report.json`, `scan-report.json` et `typography-contrast.json` : rapports de contrôle.

## Reproduction locale

```sh
python3 -m venv .venv
.venv/bin/pip install -r productions/en-dessous-monstre-reveille/requirements.txt
.venv/bin/python productions/en-dessous-monstre-reveille/scripts/build_verses_map.py
.venv/bin/python productions/en-dessous-monstre-reveille/scripts/build_covers.py
.venv/bin/python productions/en-dessous-monstre-reveille/scripts/render_video.py --mode clip
.venv/bin/python productions/en-dessous-monstre-reveille/scripts/render_video.py --mode teaser
.venv/bin/python productions/en-dessous-monstre-reveille/scripts/render_video.py --mode mp3
.venv/bin/python productions/en-dessous-monstre-reveille/scripts/verify_media.py
.venv/bin/python productions/en-dessous-monstre-reveille/scripts/scan_deliverables.py
```

Le rendu vérifie le ratio natif avant d'appliquer un recadrage uniforme 4:5→9:16. Les scripts utilisent d'abord le FFmpeg système (utile dans Termux), puis `imageio-ffmpeg` comme repli. `build_covers.py` réutilise deux scènes IA et dessine le titre depuis une chaîne littérale; il ne lance pas un modèle image. L'OCR de scènes a été exécuté séparément avec RapidOCR 1.4.4 dans l'environnement de production et n'est pas une dépendance nécessaire au rendu.

Les fins de lignes et quelques expressions restent provisoires faute d'écoute humaine. `media-qa.json` consigne les contrôles réellement lancés; le scanner lit octets, noms de fichiers et métadonnées puis vérifie ses détecteurs par insertion synthétique en mémoire, sans écrire le crédit de test au rapport.
