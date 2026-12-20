# Fiche de production — Lassé Mais Je Tiens

## Attribution et sources

- **Titre exact :** Lassé Mais Je Tiens.
- **Artiste :** non confirmé. Aucun nom nominatif n'est affiché à l'écran ni écrit dans les métadonnées. Le badge reste `WTBW`.
- **Audio source :** maître OGG/Opus conservé sans modification, désigné par le motif `Lassé Mais Je Tiens*.ogg` ; durée décodée **208,793833 s**. Mesure FFmpeg `ebur128=peak=true` : **−14,1 LUFS-I**, **7,0 LU LRA**, **−1,0 dBFS true peak**. Aucune écoute humaine effectuée.
- **Réencodage déclaré :** piste AAC 48 kHz stéréo dans les vidéos ; MP3 320 kb/s, 48 kHz stéréo. Aucun audio, voix ou bruitage généré.
- **Paroles :** LRC Windows-1252 ; horodatages de début conservés. Les fins restent `inconnue` (calage provisoire, non écouté). Le LRC ne contient pas de ligne de crédit explicite ; la signature technique est le token central du nom du fichier source (le nom du beatmaker). Elle est **masquée** : ni affichée, ni recopiée dans ce dossier.
- **Crédits interdits :** les termes sont dérivés au moment de l'analyse (signature du beatmaker + plateforme, présente dans le nom du fichier source). Ils ne sont ni recopiés dans les livrables ni écrits dans ce dossier. Le scanner teste deux termes et ne les divulgue pas.

## Images et rendu

- **Style :** anime enfant doux et résilient, cel-shaded, bleu poussiéreux, or chaud, corail, crème.
- **Personnage / ancre :** enfant béninois fictif de 6 ans, cheveux bouclés courts, t-shirt coloré et short, sandales ; fatigué mais résilient ; ancre commune à toutes les scènes.
- **Scènes :** 20/20, ancre comprise, deux salves de 10. Sources normalisées exactement en **1080×1350 (4:5)** par recadrage uniforme, sans étirement ni outpainting ; clip en **1080×1920 (9:16)** par agrandissement uniforme 1536×1920 et fenêtre panoramique.
- **Contrôle des scènes :** OCR RapidOCR 1.4.4 sur 20/20 : **0 texte confirmé** ; les détections de faible confiance (motifs d'escalier, rambarde, feuillage) sont listées dans `livrables/scene-ocr-report.json` pour revue humaine. Pas de revue visuelle humaine.
- **Paroles :** défilement animé ascendant, **Caveat 700, base 132 px (≈2× la moyenne)**, désordre borné déterministe, une encre par vers choisie sur les extrémités de luminance du fond mesuré **sous les glyphes réels** (P10/P90). Le halo est l'opposé de l'encre, **épais et quasi opaque** (dilatation + flou + seuil), posé **sous** le remplissage. Largeur maximale mesurée **645 px / 740 px** ; 46 vers, tous à 132 px, 4 lignes maximum. Séparation encre/halo vs fond : **7,2 à 8,2:1** au pire cas. Contrastes par vers dans `livrables/typography-contrast.json`.
- **Vagues et étincelles :** couche déterministe en quatre phases, posée derrière les paroles ; jamais sur les glyphes ni le visage.
- **Clip complet :** 6414 images, 30 i/s, **213,80 s** (audio 208,793833 s + 5,00 s de carte finale), 1080×1920, H.264/AAC, faststart. `blackdetect` `pix_th=0.10` : 0 événement ; `pic_th=0.98` : 0 événement ; `freezedetect` −70 dB : 0 événement.
- **Teaser :** unique, **10,00 s / 300 images**, 1080×1920, 30 i/s, H.264/AAC ; source 106,55 → 116,55 s (refrain).
- **Covers :** deux compositions scriptées depuis des illustrations IA existantes (verticale 1080×1350, carrée 1080×1080). Le titrage exact est posé par `scripts/build_covers.py` (chaîne littérale). **Ce ne sont pas de nouvelles sorties image-modèle** : le lettrage est composé par script.
- **MP3 :** 320 kb/s, 48 kHz stéréo, **208,824 s** ; frames ID3 `TIT2`, `TALB`, `APIC` uniquement. Aucune frame artiste/crédit technique.

## Contrôles, statut et divulgation

- `livrables/media-qa.json` : décodage, flux, comptes d'images, mesures audio, détections noir/gel, faststart, durée MP3, dimensions des covers ; **test réussi**.
- `livrables/scene-ocr-report.json` : 20/20 scènes, 0 texte confirmé.
- `livrables/frame-ocr-report.json` : paroles visibles sur les images clés, fenêtre de signature **sans aucun texte**, carte finale titrée (lisère OCR tolérante, lecture brute consignée), aucun terme interdit lu.
- `livrables/cover-qa.json` : dimensions et métadonnées des covers.
- `livrables/scan-report.json` : **0 occurrence interdite** ; tests inverses synthétiques réussis (2 termes).
- **Déclaration IA :** les 20 illustrations de scène sont générées par IA ; les covers réutilisent deux de ces images avec un lettrage scripté ; paroles, progression, vagues/étincelles et carte finale sont composés par script. Audio non généré, seulement réencodé.
- **Non mesuré / non fait :** aucune écoute humaine des paroles (fins provisoires) ; aucune revue visuelle humaine des scènes et du rendu ; aucune validation de l'artiste.
- **Badge animé** : `WTBW` ↔ `Lassé Mais Je Tiens` en Caveat 700, même écriture chaotique bornée et même ondulation que les paroles, fondu croisé 0,7 s, 4 s par état, opacité ≤ 0,78.
- **Publication :** poussé sur la branche de session `arena/2e677dac-lyric` ; médias et rapports figés au commit `92ee252`.
