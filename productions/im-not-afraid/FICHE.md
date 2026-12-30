# FICHE DE PRODUCTION — « I'm not afraid »

## Identité
- **TITRE EXACT** : I'm not afraid
- **ARTISTE À L'ÉCRAN** : **DSKY WTBW** (confirmé par l'artiste le 30-12-2026 ; antérieurement
  « Daïsky » — correction appliquée sur badge, intro, carte finale, cover ; « daisky » ajouté
  à la liste des interdits du scanner)
- **LANGUES** : anglais / français (traduction à l'écran sous chaque vers en anglais)
- **AUDIO MAÎTRE** : source conservée, jamais générée — motif `*I'm not afraid*.mp3`
  (3:35,12, 48 kHz stéréo, 193 kb/s)
- **PAROLES / HORODATAGES** : carte `verses_map.json` produite du document de l'artiste
  (12 scènes, minutage, paroles + traductions). Corrections listées dans la carte.

## Crédits interdits (règle §3)
Liste scannée : `techstein`, `wolof techstein`, `beat wê`, `beat w`, `prod. techstein`,
`producteur`, `beatmaker`, `daisky` (nom remplacé).
- Tag parlé « Wolof TechStein beat wê! » (scènes 3, 11, fin du refrain 1) : **masqué**
  (`masque: credit_technique`, `texte_affiche: null`) — aucun texte à l'écran sur ces passages.
- Intro : « (prod. TechStein) » retiré → titre + artiste seuls.
- Outro : logo « Daïsky Pro × TechStein » retiré → carte « MERCI · WTBW » + titre + artiste.

## Réglages techniques
- **Format des scènes** : 5:8 — 1375×2200 natif (recadrage centré 5:8 + Lanczos + unsharp léger)
- **Mode** : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE, ×2
- **Police / taille** : Caveat 700 (variable, axis 700) — base 132 px (SIZE_GAIN 2.0),
  échelle 176→48 px, 5 lignes max, **largeur mesurée ≤ 740 px sur tous les vers**
  (porte de mesure §7.0 validée — `build/ink_log_clip.json`)
- **Encre adaptative** : décision par vers sur P10/P90 du fond mesuré sous les glyphes réels ;
  paires opposées incre/halo (§7.2). Résultat majoritaire : noir + halo clair (fonds sombres),
  séparation P10/P90 ≈ 19–20:1 ; contraste glyphe↔fond au P25 consigné **même sous 4,5:1**
  (≈1,05 — la séparation est portée par le halo, conformément à la métrique §7.2).
- **Halo solide** : dilatation + flou large + seuil dur sur la boîte des glyphes (§7.3)
- **Animations** : ondulation sinusoïdale, dérive, fondu 12 %/10 %
- **Badge** : alternance **DSKY WTBW ↔ WTBW** fondu croisé, Caveat 700, encre adaptative,
  halo solide, opacity ≤ 0,78, largeur capée à 240 px
- **Progression circulaire** : ensō tracé au pinceau, cœur rouge battant sur le volume réel
  (RMS par trame depuis le maître), fermeture à la fin du morceau
- **Personnage / ancre** : phénix aux couleurs du Bénin (fragments → plein vol)
- **Style** : univers fourni par l'artiste (phoenix béninois, flammes, fond noir, arc de
  couleur désaturé → saturation maximale), constant sur les 12 scènes et la cover ;
  typographie « brush » rendue par l'écriture gestuelle Caveat (décision consignée §0.3-4)
- **Images de scènes** : 12, salves 10 + 2 (salve A livrée, salve B livrée)
- **Format de livraison** : 5:8 (1100×1760) UNIQUEMENT — zones sûres : haut y<110, bas y>1660,
  quadrant haut-gauche médaille (cx 176, cy 230, r 100)

## Livrables
| Livrable | Fichier | Taille | Statut |
|---|---|---|---|
| **Clip 5:8** | `build/clip-im-not-afraid.mp4` | 34,325,795 octets (34,3 Mo) | livré |
| **Teaser 5:8** | `build/teaser-im-not-afraid.mp4` | 4,257,570 octets (4,3 Mo) | livré |
| **Cover 5:8** | `build/cover-im-not-afraid.png` | 3,147,368 octets (3,1 Mo) | livré — à lettrage |

**MP3** : option `MP3_DELIVERY` = **false** — aucun MP3 livré.
**Options** : REFRAIN_GIF / MAKING_OF / ALT_GRADE / MOTION_COVER = **false** (aucune trace).

## Refrain & teaser
- Occurrence 1 : 1:29,9 → 1:46,8 (scène 6, bloc contigu, 16,9 s) — **choisie pour le teaser**
- Occurrence 2 : 2:40,0 → 2:57,0 (scène 10, plus courte) — signalée
- **Teaser** : 507 images = ⌈16,9 × 30⌉, refrain **entier**, aucun vers rogné
- **SIGNATURE teaser** (annoncée avant génération, INNOVATION.md) : typographie curviligne —
  les mots du refrain se gravent sur la courbe de l'ensō qui tourne à l'envers et se referme
  sur le dernier mot. Vérifiée sur frames ; absente du clip (lignes chaotiques) et de la cover.

## Couverture
- **Une seule**, verticale 5:8 1100×1760, **100 % IA**
- **À lettrage** : le texte est généré dans l'image (titre « I'm not afraid », artiste
  « DSKY WTBW », « WTBW »). Vérification à 1:1 **non réalisable par l'agent** (pas de vision
  dans cet environnement) : si l'orthographe du lettrage est fausse, régénération ou bascule
  sur cover sans texte — à confirmer par l'artiste.

## Contrôles réels (§12.3)
**Teaser** — CONFORME : 16,90 s, 507 images, 1100×1760 30 i/s h264 yuv420p BT.709 + AAC 256 kb/s ;
blackdetect propre (pix_th 0,10 et pic_th 0,98) ; **gel : 0 aux deux seuils** (-33 dB et -70 dB) ;
ebur128 I -12,3 LUFS / crête -2,6 dBFS ; angle ensō mesuré sur frames : max **0,75°**.

**Clip** — CONFORME : 3:40,13, **6 604 images** = ⌈(215,12 + 5,00) × 30⌉, 1100×1760 30 i/s
h264 yuv420p BT.709 + AAC 251 kb/s ; blackdetect propre ; gel : **0 à -70 dB** ; gel mesuré à
-33 dB : **0,2 s à t≈1,6 s** (scène 2, fond uni — mouvement présent mais très léger :
différences trame-à-trame mesurées non nulles, -60 à -72 dB ; cas « carte lente » §8, rapporté
tel quel, sans prétention à zéro gel) ; ebur128 crête -1,8 dBFS ; angle ensō mesuré : max
**0,87°** ; `+faststart` (moov avant mdat), aucune métadonnée (`-map_metadata -1`,
`-map_chapters -1`, `+bitexact`).

**Scanner interdits** : CONFORME — 0 occurrence sur les 3 livrables (octets bruts + noms de
fichiers) ; **test à l'envers** : le mot « techstein » injecté est détecté (1 occurrence) →
le scanner fonctionne.

## Déclaration IA
- **Visuels** : oui — 12 scènes + 1 cover générées entièrement par IA (5:8 natif).
- **Audio** : maître fourni par l'artiste, jamais généré ; le clip et le teaser reprennent
  l'extrait réel du maître aux bornes exactes (teaser : refrain entier).
- **Traitements réellement effectués** : normalisation 5:8, moteur de paroles (Caveat 700,
  halo solide, encre adaptative), badge/ensō/stickers générés par code, encode H.264 en une
  seule passe, scanner binaire.

## Non mesuré / limites
- **Pas de vision** dans cet environnement : vérification visuelle des frames, mesure des
  boîtes de visages (§6.4) et contrôle OCR du lettrage cover **non réalisables**. Le placement
  des paroles est fait sur la bande sécurisée basse (y≈1230–1320), hors quadrant médaille.
- Synchronisation : calée par construction sur le même maître et le même timeline que le
  document de l'artiste ; l'audio n'a pas été écouté (contrôle de corrélation audio non
  réalisable sans écoute).
- Tesseract absent : la relecture OCR des vers est remplacée par la vérification déterministe
  du moteur (largeurs mesurées, porte §7.0) + scans de bits.

## Dossier
`productions/im-not-afraid/` — fiche, `production.json`, `verses_map.json`, `INNOVATION.md`,
`engine.py`, `build.py`, `controls.py`, `scanner.py`, `normalize_scenes.py`,
`assets/scenes/*_58.png` (12 scènes normalisées), `build/` (3 livrables + rapports).
