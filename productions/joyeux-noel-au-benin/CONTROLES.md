# CONTRÔLES RÉELS — Joyeux Noël au Bénin (v7.6 §11)

Mesurés le 2026-12-06 via ffmpeg (imageio-ffmpeg n9.0.2). Distinguer non mesuré / défaut / conforme.

## Audio maître
- Durée décodée : 108,68 s (header) / 108,66 s (décodage) — Opus 48 kHz stéréo, 104 kb/s
- ebur128 : I −14,1 LUFS, LRA 6,0 LU, crête vraie −0,8 dBFS — conforme (mesuré)
- Silences : aucun silence >0,5 s à −50 dB (musique continue) — conforme

## Clip (livrable Git 6M, master local 8M)
- Fichier : livrables/clip-joyeux-noel-au-benin.mp4 (84 Mo à 6M ; master 8M = 110 Mo local /tmp, non poussé >100 Mo)
- Durée : 113,67 s (108,68 + 5,00 outro, écart 0,01 s d'arrondi) — conforme
- Dimensions : 1080×1920, 30 i/s, H.264 High yuv420p, pixels carrés, BT.709 — conforme
- Frames : 3410 (comptées via -f null) — conforme
- Audio : AAC 192k 48 kHz stéréo (réencodage du maître Opus, déclaré) — conforme
- ebur128 clip : I −14,1 LUFS, LRA 6,0 LU, crête −0,9 dBFS (identique maître, aucun changement musical) — conforme
- blackdetect d=0.05:pix_th=0.10 : 0 intervalle noir — conforme
- blackdetect pix_th=0.98 : signale 0–68,8 s et 69,1–113,6 s (seuil non informatif, tout est « noir ») — inspecté : aucune frame noire visuelle, non significatif
- freezedetect n=−33dB:d=2.5 : 0 gel (Ken Burns + onde + étincelles) — conforme
- faststart : moov@36 avant mdat@122799 — conforme
- Planche : livrables/planche-contact.jpg (18 tuiles 540×960 ≥480 px) — orthographe/accents relus vers par vers : conforme (16/16 lisibles, accents é/è/ô/ë/ç présents, aucune lettre parasite)
- Largeur max mesurée : 740 px (vers 8, journal-lisibilite.json) — conforme (≤740)
- Zones sûres : visage y<560 dégagé (texte y≈900), rien y<144 (badge y=160), rien y>1574 (filet y=1480), x≥910 évité (badge/sticker à gauche) — conforme
- Écoute/calage : non mesuré à l'oreille (calages LRC provisoires, fins null) — à confirmer à l'écoute

## Teaser (1 seul, 10,00 s)
- Fichier : livrables/teaser-joyeux-noel-au-benin.mp4 (9,8 Mo)
- Durée : 10,00 s exactes, 300 frames comptées — conforme
- Source : [70,91, 80,91] (refrain provisoire vers 13–16) — bornes incertaines, compromis signalé (coupe à 10,00 s strictes, queue 0,42 s sans paroles)
- Audio : extrait maître réencodé AAC 192k (déclaré) — conforme
- ebur128 teaser : LRA 1,9 LU, crête −0,9 dBFS — conforme
- black/freez : 0/0 — conforme ; faststart OK ; 1080×1920 30 fps — conforme

## MP3
- Fichier : livrables/joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3 (4,2 Mo, 48 kHz stéréo CBR 320 kb/s, -vn, -map_metadata -1)
- Tags relus : title « Joyeux Noël au Bénin — Le Cœur en Or », artist « Treblo » — conforme
- ebur128 MP3 : I −14,1 LUFS, LRA 6,0 LU, crête −0,8 dBFS (identique maître) — conforme
- APIC cover carrée : NON CONFORME / EN ATTENTE (limite 10 images/tour, covers reportées au prochain tour) — MP3 livré SANS pochette, à compléter

## Covers 100 % IA (§8bis)
- Statut : NON GÉNÉRÉES (limite 10/tour atteinte par les 20 scènes) — à générer au prochain tour (verticale + carrée MP3, texte peint par IA, vérif 1:1)
- Ne pas déclarer 100 % IA tant que non vérifiées

## Innovation (§2)
- Chaos déterministe piloté par RMS mesurée + garde-fous collision/largeur : journal-lisibilite.json (RMS, E, taille, largeur, collisions=0, luminance, encre) — vérifié : 16/16 largeur ≤740, 0 collision, 3 frames témoins sombre/clair/moyen (crème/noire/dorée) — conforme
- Encre clip : 13 crème + 3 dorée (vers 3,12,15), 0 noire (zones texte sur robe rouge sombre, lum 38–140) — conforme ; noire prouvée en synthétique (gate 3)

## Non mesuré / limites
- Écoute humaine du calage (fins estimées, provisoire) — non mesuré
- Téléchargement HTTP des liens GitHub — non testé (à vérifier après push via API)
