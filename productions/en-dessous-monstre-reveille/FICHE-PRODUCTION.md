# Fiche de production

- **Titre exact retenu :** En Dessous - Le Monstre Réveillé (repris du nom du maître; tags de titre absents).
- **Artiste retenu :** Treblo (déduit du suffixe du nom du maître; tags artiste absents, donc à considérer comme provisoire tant qu'une écoute/confirmation humaine n'a pas eu lieu).
- **Langues :** français; quelques expressions de langue béninoise, identification non validée.
- **Audio maître :** OGG Opus, recherché par motif `En Dessous - Le Monstre Réveillé*.ogg`; conservé sans modification. Durée décodée mesurée par granule Opus : **136,626229 s**. Audio non écouté par une personne.
- **Mesure audio maître :** FFmpeg `ebur128=peak=true` : **−14,2 LUFS-I**, **4,0 LU LRA**, **−1,0 dBFS true peak** (valeurs affichées/arrondies par l'outil). Pas de modification du contenu annoncée.
- **Paroles / horodatages :** LRC source en Windows-1252; débuts conservés. Les fins ne sont pas vérifiées, donc `null` et calage provisoire. Trous LRC repérés : 12,01→27,01 s, 67,00→81,30 s, 107,47→122,55 s.
- **Crédit technique :** une ligne d'intro du LRC est détectée à partir du motif générique « beat »; elle est disponible dans le source mais omise de `texte_source` livré, `texte_affiche: null`, `masque: credit_technique`. Aucune écriture de ce crédit à l'écran.
- **Format scènes :** 4:5 natif, 1080×1350 après normalisation non-déformante.
- **Mode :** paroles défilantes animées; encre décidée par vers; texte séparé des fonds.
- **Images :** 20 prévues, ancre comprise, deux salves de 10. Style heavy metal / anime seinen original. Après 10 appels d'image, 9 fichiers ont été créés; la planche révèle 7 scènes exploitables à première vue, 2 à régénérer (bandes blanches latérales) et 1 manquante (génération bloquée). Salve A non complète; OCR et inspection 1:1 non faits. La correction de ces 3 scènes précède la salve B.
- **Innovation :** voir `INNOVATION.md` (annoncée avant génération).
- **Refrain :** provisoire, 50,02→64,43 s puis reprise 92,85→107,47 s.
- **Teaser unique :** 10,00 s / 300 frames visés; source 55,05→65,05 s. Cette borne mord sur le début de la ligne suivante; compromis à signaler.
- **Covers :** au moins deux IA, une verticale et une carrée intégrée au MP3; lettrage dans l'image, contrôle à 1:1 et régénération si faute.
- **Dossier :** `productions/en-dessous-monstre-reveille/`.

## État honnête

Proposé : plan visuel, choix de scène, calage de fin, teaser. Mesuré : durée du maître, LUFS-I, LRA, true peak. Non écouté : audio et articulation des fins. Pas encore généré, validé, rendu ou livré : images, covers, MP3, clip, teaser et rapport final.
