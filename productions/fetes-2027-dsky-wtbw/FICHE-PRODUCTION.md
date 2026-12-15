# FICHE DE PRODUCTION — Fêtes 2027 · 3 clips

```text
TITRE EXACT              : Vidéo 1 « Fêtes 2027 » / Vidéo 2 « Tu vas y arriver » / Vidéo 3 « Prière »
ARTISTE À L'ÉCRAN        : DSKY
SIGNATURE                : WTBW (jamais développé à l'écran)
LANGUES                  : français (mots simples, universels)
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif *Whatever*
                           (1 seul fichier correspondant). Durée décodée mesurée : 244,19 s
                           LUFS intégré : −12,5 LUFS · LRA : 7,7 LU · 44,1 kHz · stéréo · 96 kb/s
                           Silence de fin mesuré : 241,99 s → 244,18 s (2,19 s)
                           Audio NON écouté (pas d'écoute humaine possible ici)
PAROLES / HORODATAGES    : pas de paroles chantées (source instrumentale) ; les messages
                           (vœux / encouragement / prière) sont écrits pour cette production
                           et horodatés dans verses_map.json (calage provisoire puis contrôlé)
CRÉDITS INTERDITS        : tous les noms portés par le nom du fichier source et par ses tags
                           source (dérivés à l'exécution par motif, jamais recopiés) —
                           occurrence exigée : 0 dans tout livrable
FORMAT DES SCÈNES        : 4:5 — 1080×1350, prompt « vertical 4:5 portrait format », NO TEXT
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE
IMAGES DE SCÈNES         : 12 (choix artiste : 12), ancre comprise, covers non comptées —
                           3 ancres + 9 scènes, livrées en 2 salves de 6 (A puis B)
INNOVATION               : « Souffle lumineux » — voir INNOVATION.md (annoncé avant génération)
ANIMATIONS DES PAROLES   : ondulation sinusoïdale lente, dérive horizontale douce,
                           fondu 12 % entrée / 10 % sortie, dispersal d'étincelles en sortie,
                           écriture chaotique déterministe (graine par vers), encre adaptative
                           par vers (crème / noir / doré selon luminance sous glyphes),
                           halo opposé à l'encre, remplissage par-dessus halo
STYLE ET PALETTE         : « Nuit dorée 2027 » (carte blanche de l'artiste, direction choisie
                           par le moteur) — fonds chauds très sombres (ombre/indigo profond),
                           or, bokeh de fêtes, étincelles ; personnages fictifs, tenues fermées
PERSONNAGE / ANCRE       : 3 ancres (une par vidéo) : silhouette/jeune personne fictive
                           encadrant l'univers — visage placé haut dans le 4:5, torse bas
REFRAIN                  : source instrumentale : aucun refrain chanté identifié.
                           Structure musicale NON vérifiée à l'oreille ; tranches calées par
                           mesure (fondus 1,5 s / 2,5 s), calage déclaré provisoire
TRANCHES SOURCE (90,00 s chacune) :
                           V1 : 0,00 s → 90,00 s (début du maître, ouverture naturelle)
                           V2 : 77,00 s → 167,00 s (partie centrale)
                           V3 : 154,19 s → 244,19 s (fin du maître, fin naturelle incluse)
                           Chevauchements dus à la durée réelle (244,19 s < 3 × 90 s) :
                           assumés, déclarés, chaque vidéo reste autonome
STATUT WHATSAPP          : plateforme limitée à 30 s par statut : 3 extraits de 30,00 s
                           (extraits des clips, bornes inter-vers) livrés en plus
TEASER (1 seul, 10,00 s) : 300 frames exactes, extrait réel du maître dans la fenêtre V2
                           autour du message « TU VAS Y ARRIVER » ; bornes exactes dans
                           CARTE-VERS.md (statut : provisoire avant rendu, exact après)
COUVERTURES              : 4 — 3 verticales (une par vidéo) + 1 carrée pour le MP3 —
                           100 % IA, texte généré DANS l'image (titre exact + DSKY + WTBW),
                           orthographe et accents vérifiés à 1:1 ; régénération si défaut
DOSSIER                  : productions/fetes-2027-dsky-wtbw/
FORMAT FINAL             : 1080×1920, 9:16, 30 i/s, H.264 libx264, yuv420p, BT.709, +faststart
ZONES SÛRES              : aucun texte ni élément essentiel sous y=144 ni sous y=1574 ;
                           paroles : largeur mesurée ≤ 740 px, bande y=620→1340 (descendue
                           si visage bas — priorité « visage dégagé ») ; x ≥ 910 évité
                           entre y=960 et y=1690 (commandes TikTok)
```

## Habillage (commun aux 3 vidéos)

- Badge haut : `DSKY` ↔ `WTBW` en fondu croisé (un seul visible), opacité ≤ 0,72.
- Filet de progression doré dans la zone sûre (au-dessus de y=1574).
- Stickers WTBW vectoriels discrets, jamais sur un visage ni sur les mots.
- Clochette visuelle courte (vectorielle, sans bruitage) à l'entrée de la carte finale.
- Carte finale (5,00 s) : `MERCI · WTBW` + titre exact + `DSKY` — rien d'autre.
- Intro (0 → premier message) : titre exact + `DSKY`, ouverture élégante.

## Décisions assumées (hiérarchie §1 : demande explicite > sources > défauts > prompt)

1. **3 vidéos séparées de 1 min 30 s** = priorité 1 de l'artiste : la durée des clips
   est fixée à 90,00 s (2700 frames) avec carte finale de 5,00 s incluse, au lieu de
   « durée source + 5 s » du défaut §5.
2. **Thèmes séparés** : V1 vœux de fin d'année · V2 encouragement (« tu vas y arriver ») ·
   V3 prière — chacun porteur des trois touches, identifiable par tous.
3. **Tranches qui se chevauchent** : la durée décodée (244,19 s) ne couvre pas 3 × 90 s
   sans recouvrement ; aucun audio n'est généré ni étiré, les tranches sont découpées
   dans le maître avec fondus courts.
4. **WhatsApp statut** : 30 s max par statut sur la plateforme → extraits 30 s dédiés
   livrés en plus des 1 min 30 (TikTok / Facebook).
5. **Bande de paroles descendue (§6)** : bande nominale 620→1340 déplacée à
   **940→1340** sur les 3 vidéos — sur les sources 4:5 recadrées le visage descend
   sous y≈560 et la priorité « visage dégagé » s'applique. Écart consigné ici,
   vérifié sur frames (aucun mot sur un visage).
