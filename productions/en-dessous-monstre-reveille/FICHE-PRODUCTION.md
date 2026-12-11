# Fiche de production — En Dessous — Le Monstre Réveillé

## Attribution et sources

- **Titre de travail exact :** En Dessous — Le Monstre Réveillé.
- **Artiste :** non confirmé. Aucun nom nominatif n'est affiché ou écrit en métadonnées tant qu'il n'est pas confirmé.
- **Audio source :** maître OGG/Opus conservé sans modification; durée décodée **136,626229167 s**. Mesure FFmpeg `ebur128=peak=true` : **−14,2 LUFS-I**, **4,0 LU LRA**, **−1,0 dBFS true peak**. Aucun écoute humaine effectuée.
- **Réencodage déclaré :** piste AAC 48 kHz stéréo dans les vidéos; MP3 320 kb/s, 48 kHz stéréo. Aucun audio généré ni effet sonore ajouté.
- **Paroles :** LRC CP1252; horodatages de début et accents conservés. Les fins restent inconnues et les apparitions provisoires faute d'écoute. Trous relevés : 12,01→27,01 s, 67,00→81,30 s, 107,47→122,55 s.
- **Crédits techniques :** lignes repérées et masquées, y compris pendant leur fenêtre d'introduction; rien n'est affiché, écrit en tags ni recopié dans les livrables. Le scanner est dynamique depuis le LRC source et ne divulgue pas le terme recherché.

## Images et rendu

- **Style :** heavy metal / anime seinen original; personnage fictif adulte, tenue fermée, visage dégagé.
- **Scènes :** 20/20, ancre comprise, deux salves de 10. Sources normalisées exactement en **1080×1350 (4:5)** par recadrage uniforme, sans étirement ni outpainting; clip en **1080×1920 (9:16)** par recadrage uniforme.
- **Contrôle visuel des scènes :** les 20 images inspectées individuellement à pleine résolution. RapidOCR 1.4.4 : **0 texte détecté sur 20**. Planches A et B revues.
- **Paroles :** défilement animé ascendant avec fondu, déplacement doux et halo; 28 lignes calculées, largeur maximale mesurée **729 px / 740 px**. Fin des lignes non écoutée; calage déclaré provisoire. Mesures de contraste par vers dans `livrables/typography-contrast.json`.
- **Clip complet :** 4249 images, 30 fps, **141,633333 s** (cible audio + 5 s = **141,626229 s**; arrondi à l'image entière suivante), H.264/AAC, faststart. Décodage complet, `blackdetect` à `pix_th=0.10` et `freezedetect` à −70 dB sans événement détecté. Barre de progression, signature WTBW, clochette visuelle silencieuse et carte finale. Contrôle de planches d'images-clés, pas de visionnage humain intégral.
- **Teaser :** unique, **10,00 s / 300 images**, 1080×1920, 30 fps, H.264/AAC; source 55,05→65,05 s. La borne traverse le début d'une ligne à 61,65 s : compromis consigné. Contrôle visuel d'images-clés et décodage complets.
- **Covers :** deux compositions depuis les illustrations IA existantes (verticale 1080×1350 et carrée 1080×1080). La typographie exacte est posée de façon déterministe par `scripts/build_covers.py`; le texte source est contrôlé et les deux couvertures ont été revues à 1:1. **Aucune nouvelle génération image-modèle de couverture n'a été produite dans ce tour**; ces fichiers sont des compositions, pas de nouvelles sorties image-modèle. Aucun nom d'artiste ajouté.
- **MP3 :** 320 kb/s, 48 kHz stéréo, **136,656 s**; tags ID3 `TIT2`, `TALB`, `APIC` uniquement. Pas de frame artiste/crédit technique.

## Contrôles, statut et divulgation

- `livrables/media-qa.json` : décodage, flux, compte d'images, mesures audio, détections noir/gel, faststart, durée MP3 et dimensions des covers; test réussi.
- `livrables/cover-qa.json` : présence du titre OCR; le moteur OCR normalise accents, casse et tiret, donc l'exactitude est vérifiée par la chaîne littérale du script et l'inspection 1:1.
- `livrables/scene-ocr-report.json` : 20/20 analysées, aucun texte détecté.
- `livrables/scan-report.json` : 48 fichiers inspectés; **0 occurrence interdite**, 0 erreur de contrôle de métadonnées. Test synthétique inverse positif : 1 détection chacune pour octets, nom de fichier et métadonnées.
- **Déclaration IA :** les 20 illustrations de scène sont générées par IA; les covers réutilisent deux de ces images avec une composition typographique scriptée; les paroles, progression et carte finale sont compositées par script. Audio non généré, seulement réencodé pour les formats de sortie.
- Aucun fichier n'a été publié. Le nom d'artiste demeure non confirmé; captions et hashtags sans nom d'artiste restent provisoires. Aucune validation d'écoute humaine n'est revendiquée.
