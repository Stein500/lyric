# FICHE DE PRODUCTION — « SACRIFICE DE MES PARENTS... ON FAIT LE SON »

**Statut global : PROPOSÉ — NON VALIDÉ.** Aucun audio, aucune image, aucune mesure et aucune validation
d'artiste ne sont déclarés ici. Cette fiche suit `PROMPT_UNIVERSEL_v8.4.md` (annexe du prompt v8.4).

```text
TITRE EXACT              : « SACRIFICE DE MES PARENTS... ON FAIT LE SON »  (à confirmer : ponctuation et capitales)
ARTISTE À L'ÉCRAN        : DSKY                       (à confirmer — sinon repli badge WTBW ↔ TITRE)
LANGUES                  : à confirmer
CRÉDITS INTERDITS        : aucun crédit technique à l'écran, ni dans les tags, ni dans les noms de fichiers (§3)
AUDIO MAÎTRE             : À CONFIRMER PAR NOM DE FICHIER (les 45 MP3 de main ont été contrôlés via
                           titres ID3 et paroles intégrées : aucun ne porte « Sacrifice de mes parents...
                           on fait le son » ; l'artiste indique que le MP3 est déjà dans main)
PAROLES / HORODATAGES    : À FOURNIR (fichier .txt / .lrc ; accents et horodatages conservés)
COUPLETS (1 / 2 / 3)     : à renseigner depuis le fichier de paroles :
                           Couplet 1 : vers [ … → … ]
                           Couplet 2 : vers [ … → … ]
                           Couplet 3 : vers [ … → … ]
FORMAT DES SCÈNES        : 5.5:7 — 1540×1960 (11:14 exact ; ou 924×1176 selon l'outil)
STYLE                    : MANGA / ANIME par défaut ; storyboard 3 couplets : PROPOSÉ — NON VALIDÉ
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE, ×2
POLICE / TAILLE          : Caveat 700 — base 132 px (SIZE_GAIN 2.0), 5 lignes max, largeur ≤ 740 px
IMAGES DE SCÈNES         : nombre et salves à convenir avec l'artiste (ancre comprise)
FORMAT DE LIVRAISON      : 5.5:7 (1100×1400) UNIQUE — 9:16 BANNI À VIE ; clip = teaser
ZONES SÛRES              : y < 100 et y > 1300 libres ; paroles x 180 → 920, y 520 → 1140 sous le menton ;
                           éviter x ≥ 930 entre y 700 → 1200 ; médaille centre (175, 226), rayon 100
POPS                     : créneaux A (haut), B (bas y 1150→1290), C (central, sans parole) ;
                           collision par frame avec les paroles = 0, sinon report
MOTEUR RÉUTILISÉ         : à chercher d'abord dans Stein500/lyric (§15) avant toute création
PROGRESSION              : circulaire obligatoire (médaille ensō, §10.2)
BADGE 3 TEMPS            : DSKY → WTBW → SACRIFICE DE MES PARENTS... ON FAIT LE SON
                           (2,4 s/terme, fondu 0,4 s, même peintre Caveat 700 + halo solide, au centre de la médaille)
PERSONNAGE / ANCRE       : aucune ancre générée — à proposer puis valider avant toute salve
TEASER (1 seul, 10,00 s) : 1100×1400 = exactement la résolution du clip ; extrait refrain à proposer à l'écoute
COUVERTURES              : ≥ 2 (1100×1400 + 1080×1080), 100 % IA texte compris
MP3                      : option MP3_DELIVERY = false par défaut
OPTIONS                  : REFRAIN_GIF / MAKING_OF / ALT_GRADE / MOTION_COVER = false par défaut
DOSSIER                  : productions/sacrifice-de-mes-parents-on-fait-le-son/
```

## Points bloquants avant la première image

1. **Nom du fichier MP3** : le MP3 est dans `main` selon l'artiste, mais aucun des 45 titres ID3 / paroles
   intégrées ne correspond à « Sacrifice de mes parents... on fait le son ». Confirmer le fichier exact.
2. **Paroles exactes horodatées** : sans elles, pas de `verses_map.json`, pas de découpage en 3 couplets,
   pas de calendrier des paroles (donnée maîtresse pour le test anti-chevauchement des pops), pas de calage.
3. **Confirmation du titre exact et de `DSKY`** pour le 3ᵉ et le 1ᵉʳ terme du badge. Titre long : deux
   lignes dans la médaille avec auto-réduction ; aucune abréviation inventée.
4. **Décision sur le storyboard de proposition** (§4.4) : `Manga / Anime confirmé`, `Storyboard adopté
   pour tout le morceau`, ou `Storyboard adopté pour un couplet précis`. Tant que rien n'est validé,
   **aucune image finale hors Manga / Anime**.
5. **Recherche dans le dépôt GitHub (§15)** : identifier un moteur réutilisable et l'adapter avant de
   coder ; puis ancre Manga / Anime 5.5:7 unique à valider avant les salves.

## Ce que la v8.4 verrouille sur ce morceau

- **Format unique :** 5.5:7 natif 1100 × 1400 pour le clip **et** le teaser 10,00 s (300 frames).
  **9:16 banni à vie**, aucun second format de clip ni de teaser.
- **Badge dans la médaille ensō :** `DSKY` (2,4 s) → `WTBW` (2,4 s) → `<TITRE EXACT>` (2,4 s), fondu
  croisé 0,4 s, même peintre que les paroles ; contrôle des 3 termes sur frames rendues.
- **Pops :** clochette uniquement en fenêtre sans parole ; like / commenter / partager en créneau A ou B
  si `bbox(pop) ∩ bbox(paroles) = 0` sur chaque frame (+12 px de marge) ; sinon report. Zéro pop derrière
  les paroles, audit final publié (objectif 0 frame en collision).
- **Interdits :** aucun crédit technique (écran, tags, octets, noms de fichiers), scanner + test à l'envers
  obligatoires (§3).

## Ordre de production (v8.4)

1. Chercher le moteur et les scripts dans `Stein500/lyric` (§15) ; confirmer l'audio et les paroles.
2. Mesurer le maître (durée décodée, LUFS, crête, LRA) et construire `verses_map.json` (crédits parlés masqués).
3. Valider titre, artiste, style / storyboard, palette et ancre Manga / Anime en 5.5:7.
4. Salves d'images de scènes, planche contact, frames témoins (largeur, collision glyphes, encre P10/P90, halo).
5. Rendu **1100 × 1400** en une passe → contrôles §12.3 (OCR, angle du cercle, son, audit pops/paroles,
   badge 3 temps, scanner des interdits + test à l'envers) → teaser 10 s à la même résolution → covers →
   livraison avec captions, hashtags et commandes Termux figées sur SHA.
