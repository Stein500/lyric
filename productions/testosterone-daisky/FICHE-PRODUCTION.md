# FICHE DE PRODUCTION — « Testostérone »

```text
TITRE EXACT              : Testostérone
ARTISTE À L'ÉCRAN        : non confirmé → badge alterné WTBW ↔ TESTOSTÉRONE (jamais de nom inventé)
LANGUES                  : français (aucune traduction à l'écran requise)
AUDIO MAÎTRE             : par motif <Titre>*.mp3 à la racine du dépôt (208,152 s ; −13,3 LUFS ; −1,5 dBFS ; LRA 9,0)
PAROLES / HORODATAGES    : Testostérone.txt (UTF-8) ; marques -M:SS = FIN du vers → début = marque précédente (correction C)
CRÉDITS INTERDITS        : « Wolof TechStein beat wê », « Wolof TechStein », « TechStein », « stein2000 », « beat wê »
FORMAT DES SCÈNES        : 5:8 natif — 1375×2200 (normalisation depuis 832×1248 sans étirement)
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE BORNÉE, ×2
POLICE / TAILLE          : Caveat 700 (variable wght=700) — base 132 px, échelle 176→48 px, 5 lignes max, largeur ≤ 740 px
IMAGES DE SCÈNES         : 24 en 3 salves : A 10/10 livrée, B 10/10, C 4/4
FORMAT DE LIVRAISON      : 5:8 (1100×1760) UNIQUEMENT — clip, teaser et cover
ZONES SÛRES              : y<110 et y>1660 libres ; médaille ensō centre (176,230) rayon 100 ; paroles sous le menton +40 px
STYLE                    : storyboard — consigné AVANT génération dans production.json, constant sur scènes et cover
INNOVATION               : teaser « ENCRES VIVANTES » (§0.4), annoncée dans INNOVATION.md avant génération
ANIMATIONS DES PAROLES   : ondulation, dérive, fondu 12 %/10 %, halo solide (dilatation 15 px + flou + seuil dur)
BADGE                    : WTBW ↔ TESTOSTÉRONE, même peintre Caveat 700 + encre P10/P90 + halo solide, centre de l'ensō
PERSONNAGE / ANCRE       : jeune homme noir, veste de cuir sombre fermée, lavys noir mat / rouge sang, S01
REFRAIN                  : [11,00 → 36,00] s (bloc contigu R1, 4 vers) ; R2 mesuré à 73,94 s, R3 à 160,64 s
TEASER (1 seul, refrain entier) : 5:8 — [11,00, 36,00] s, 750 images, signature « ENCRES VIVANTES » ; statut : à rendre
COVER (1 seule, 5:8)     : sans texte (artiste non confirmé, protection §3), 100 % IA, style storyboard ; statut : à générer
MP3                      : MP3_DELIVERY = false
OPTIONS                  : REFRAIN_GIF / MAKING_OF / ALT_GRADE / MOTION_COVER = false
DOSSIER                  : productions/testosterone-daisky/
```

## Corrections appliquées

- **A — pops WTWB / clochette :** créneau A (`x 330→650, y 120→480`) strictement hors de la bande des paroles (`y ≥ 540`) et hors de la médaille (`x ≤ 276`), test par frame `bbox(pop) ∩ bbox(paroles) = 0` + 12 px de marge ; aucune apparition pendant l'intro muette ni pendant un crédit parlé masqué ; clochette vectorielle courte sans bruitage, jamais sur une syllabe ni un visage.
- **B — style :** storyboard (planches dessinées à l'encre et au lavis noir mat / rouge sang sur papier ivoire), consigné dans `production.json` avant la première génération.
- **C — minutage :** `verses_map.json` reconstruit avec `debut = marque précédente` ; validation par corrélation spectrale du maître (refrains à 12,00 / 73,94 / 160,64 s contre 17 / 80 / 160 s annotés).
