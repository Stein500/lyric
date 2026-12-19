# Fiche de production — Nés Pour Briller

## Attribution et sources

- **Titre exact :** Nés Pour Briller.
- **Artiste :** non confirmé. Aucun nom nominatif n'est affiché à l'écran ni écrit dans les métadonnées. Le badge reste `WTBW` (l'artiste n'étant pas confirmé, la bascule artiste ↔ WTBW n'a pas lieu).
- **Audio source :** maître OGG/Opus conservé sans modification, désigné par le motif `Nés Pour Briller*.ogg`; durée décodée **173,871020833 s**. Mesure FFmpeg `ebur128=peak=true` : **−14,1 LUFS-I**, **3,6 LU LRA**, **−0,9 dBFS true peak**. Aucune écoute humaine effectuée.
- **Réencodage déclaré :** piste AAC 48 kHz stéréo dans les vidéos ; MP3 320 kb/s, 48 kHz stéréo. Aucun audio, voix ou bruitage généré.
- **Paroles :** LRC Windows-1252 ; horodatages de début conservés. Les fins restent `null` (calage provisoire, non écouté). Trou signalé : 125,40 → 148,67 s (instrumental). Correction d'affichage consignée : `cSur` → `cœur` (2 vers, artefacts d'encodage ; `texte_source` garde la lecture brute).
- **Crédits interdits :** le terme de crédit technique est détecté dans le LRC source et dérivé au moment de l'analyse ; il n'est ni recopié dans les livrables ni écrit dans ce dossier. Le nom de la plateforme figure dans le nom du fichier source : il n'est ni affiché, ni tagué, ni recopié. Le scanner teste deux termes et ne les divulgue pas.

## Images et rendu

- **Style :** anime seinen original, cel-shaded, indigo profond, cyan électrique, or chaud, crème.
- **Personnage / ancre :** homme noir béninois fictif adulte, locs courtes torsadées, yeux ambrés, veste indigo fermée brodée or et garniture cyan ; ancre commune à toutes les scènes.
- **Scènes :** 10/10, ancre comprise, une salve de 10. Sources normalisées exactement en **1080×1350 (4:5)** par recadrage uniforme, sans étirement ni outpainting ; clip en **1080×1920 (9:16)** par agrandissement uniforme 1536×1920 et fenêtre panoramique.
- **Contrôle des scènes :** OCR RapidOCR 1.4.4 sur 10/10 : **0 texte confirmé** ; 2 détections de faible confiance non confirmées à 4× (scènes 4 et 6), listées dans `livrables/scene-ocr-report.json` pour revue humaine. Pas de revue visuelle humaine.
- **Paroles :** défilement animé ascendant, police marqueur, désordre borné déterministe, une encre par vers choisie par la luminance mesurée sous le masque réel, halo opposé. Largeur maximale mesurée **724 px / 740 px** ; deux vers longs passent à 40 px (66 → 56 → 46 → 40). Contrastes par vers dans `livrables/typography-contrast.json`.
- **Vagues et étincelles :** couche déterministe en quatre phases, posée derrière les paroles (bandes cyan/or en bas, étincelles fines dans les deux tiers inférieurs) ; jamais sur les glyphes ni le visage.
- **Clip complet :** 5367 images, 30 i/s, **178,90 s** (audio 173,871 s + 5,00 s de carte finale), 1080×1920, H.264/AAC, faststart. `blackdetect` `pix_th=0.10` : 0 événement ; `pic_th=0.98` : 0 événement ; `pix_th=0.98` : fausse alerte (seuil par pixel,voir note) ; `freezedetect` −70 dB : 0 événement.
- **Teaser :** unique, **10,00 s / 300 images**, 1080×1920, 30 i/s, H.264/AAC ; source 106,62 → 116,62 s (refrain final). Aucune coupe de syllabe signalée à la lecture du LRC.
- **Covers :** deux compositions scriptées depuis des illustrations IA existantes (verticale 1080×1350, carrée 1080×1080). Le titrage exact est posé par `scripts/build_covers.py` (chaîne littérale) ; OCR : titre complet lu sur la carrée, première ligne lue sur la verticale. **Ce ne sont pas de nouvelles sorties image-modèle** : le lettrage est composé par script, pas peint par le modèle.
- **MP3 :** 320 kb/s, 48 kHz stéréo, **173,904 s** ; frames ID3 `TIT2`, `TALB`, `APIC` uniquement. Aucune frame artiste/crédit technique.

## Contrôles, statut et divulgation

- `livrables/media-qa.json` : décodage, flux, comptes d'images, mesures audio, détections noir/gel, faststart, durée MP3, dimensions des covers ; **test réussi**.
- `livrables/scene-ocr-report.json` : 10/10 scènes, 0 texte confirmé, 2 faux positifs listés.
- `livrables/frame-ocr-report.json` : paroles visibles sur les images clés, fenêtre de crédit **sans aucun texte**, carte finale titrée, aucun terme interdit lu.
- `livrables/cover-qa.json` : dimensions et métadonnées des covers.
- `livrables/scan-report.json` : 36 fichiers ; **0 occurrence interdite** ; tests inverses synthétiques réussis (2 termes).
- **Déclaration IA :** les 10 illustrations de scène sont générées par IA ; les covers réutilisent deux de ces images avec un lettrage scripté ; paroles, progression, vagues/étincelles et carte finale sont composés par script. Audio non généré, seulement réencodé.
- **Non mesuré / non fait :** aucune écoute humaine des paroles (fins provisoires) ; aucune revue visuelle humaine des scènes et du rendu ; aucune validation de l'artiste. Les 2 faux positifs OCR sont listés pour revue.
- **Fichiers > 50 Mo :** aucun (clip 37,1 Mo, MP3 7,5 Mo).
- **Publication :** poussé sur la branche de session `arena/2e677dac-lyric` ; médias et rapports figés au commit `9693adbd3ce831b5920f576036358e359f1f43b4`.
