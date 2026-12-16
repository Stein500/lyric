# PROMPT DE REPRODUCTION — « Fêtes 2027 » (autonome)

Production : 3 clips 1:30 + 3 statuts 30 s + 1 teaser 10 s + MP3 + 4 covers
Artiste à l'écran : **DSKY** · Signature : **WTBW** · Univers : « Nuit dorée 2027 »

## Source
Maître audio fourni par l'artiste, retrouvé **par motif** (`*Whatever*`), jamais par
son nom complet. Mesures réelles : 244,19 s · 44,1 kHz · stéréo · −12,5 LUFS ·
LRA 7,7 LU · silence de fin 241,99→244,18 s. **Jamais généré, jamais étiré.**
Tranches (fondus entrée 1,5 s / sortie 2,5 s) :
V1 0,00→90,00 s · V2 77,00→167,00 s · V3 154,19→244,19 s.

## Règles absolues
1. **Aucun crédit technique** (beatmaker, producteur, ingénieur, plateforme,
   distributeur) à l'écran, dans les tags, dans les noms de fichiers livrés.
   Vérifié par `scripts/scan_interdits.py` (termes dérivés du motif + tags source,
   test à l'envers obligatoire) — 0 occurrence exigée.
2. **Scènes générées en 4:5** (1080×1350), prompt « vertical 4:5 portrait format »,
   **NO TEXT** ; passage au 9:16 par couverture 1536×1920 + fenêtre glissante
   ±228 px, jamais d'étirement.
3. **Covers 100 % IA**, texte généré DANS l'image (titre exact + DSKY + WTBW),
   orthographe et accents vérifiés à 1:1 ; régénération si défaut.

## Moteur (scripts/moteur.py) — points clés
- 1080×1920 · 30 i/s · H.264 libx264 CRF 20 · yuv420p · BT.709 · +faststart
  · `-map_metadata -1 -fflags +bitexact`.
- Paroles défilantes en **écriture chaotique déterministe** : police gestuelle
  (Caveat 700), rotation ±6° (majuscules ×0,45 — un « T » ne doit pas se lire « 7 »),
  échelle 0,94–1,06, jitter borné, **avances naturelles de la police** (jamais de
  trou dans un mot), auto-ajustement 66→46 px, max 2 lignes, largeur ≤ 720 px.
- **Encre adaptative par vers** : luminance mesurée sous les glyphes réels
  (onde comprise) ; < 92 → crème, > 150 → noir, entre → doré ; halo = opposé de
  l'encre ; remplissage posé PAR-DESSUS le halo (alpha-over) ; une seule encre par
  vers ; métriques consignées par vers (contrastes publiés même < 4,5:1).
- Animation : onde sinusoïdale lente, dérive douce, fondu 12 %/10 %, flottement
  vertical ; aucun voile sur les mots.
- Habillage : badge `DSKY` ↔ `WTBW` (fondu SANS superposition, opacité ≤ 0,72,
  halo sombre), filet de progression (y=1530, x≤880), sticker WTBW, clochette
  vectorielle sans bruitage, carte finale 5,00 s « MERCI · WTBW » + titre + DSKY.
- Innovation « Souffle lumineux » : dispersal d'étincelles aux positions des
  glyphes à la sortie de chaque vers + vague de lumière sous les mots
  (INNOVATION.md, mesures publiées dans rapports/controles.json).
- Zones sûres : rien sous y=144 ni sous y=1574 ; x≥910 évité entre y=960 et 1690 ;
  bande de paroles **descendue à y 940→1340** (priorité « visage dégagé », écart
  consigné dans la fiche).

## Ordre de production
1. `textes/verses.json` (messages par vidéo) → 2. INNOVATION.md (AVANT images) →
3. images 4:5 (ancres + scènes) → 4. `build_clips.py` (`VIDEOS=v1,v2,v3`) →
5. MP3 (`-map_metadata -1`, tags : TIT2/TPE1/TALB/APIC uniquement) →
6. `scan_interdits.py` + `--controle` → 7. `controles.py` → 8. commit/push +
liens figés sur le SHA.

## MP3
48 kHz · stéréo · CBR 320 · tags : **TIT2 « Fêtes 2027 », TPE1 « DSKY »,
TALB « Fêtes 2027 », APIC cover carrée — rien d'autre** (pas de TSSE, TCOM, COMM).
Réencodage déclaré comme traitement (aucune retouche musicale).

---

# SALVE C — Citations motivantes · écrits ×3 · 10 nouvelles scènes

Demande : « change les mots et message… pas seulement pour souhaiter bonne chance,
mais accompagné de citations vraiment d'anim… génère 10 autres images…
tu fais unique 3 clips » + « que les écrits soient 3 fois plus gros ».

## Textes (textes/verses.json)
35 CITATIONS MOTIVANTES courtes (12 + 12 + 11), originales + proverbes du domaine
public, aucune attribution à un tiers. 4 lignes en capitales (énergie ×1,8) :
« LE MEILLEUR ARRIVE. » (V1·10), « TU VAS Y ARRIVER » (V2·02 et V2·11),
« LA GRÂCE SUFFIT. » (V3·09). Mots ≤ 8 caractères de préférence (fit typo).

## Écrits ×3 (moteur.py)
- SIZE_GAIN = 3.0 : taille cible = taille historique (2 lignes max, 66→46 px) × 3.
- wrap_vers : coupure greedy avec limite dynamique
  `lim = (720 - 28·size/66) / 1.06` — borne vérifiée sur rendus :
  largeur_sprite ≈ 1,06 × largeur_ligne + 28 × (size/66) (rotation + jitter +
  halo compris) ; sprite final ≤ 720 px (limite v7.7 : 740 ; x2 ≤ 904,5 < 910).
- 6 lignes max ; hauteur de bloc ≤ BOX_BOT − BOX_TOP = 1090 px (330→1420,
  sous le badge y≤292, au-dessus du sticker/vague/filet).
- jitter/stroke/halo_blur proportionnels (k = size/66) : même graphisme chaotique.
- Résultat : 30/35 citations à ×3,00 exact (198 px) ; 5 plafonnées ×2,27–2,91
  (lignes en capitales ou mots longs) ; min ×2,27.
- Cartes intro/fin : mêmes cibles ×3 (titre 354, MERCI · WTBW 384, D S K Y 156)
  avec fit_block auto-réduit aux zones sûres (≈ ×2 réel sur « Tu vas y arriver »
  et « MERCI · WTBW » — impossibilité géométrique du ×3 plein sur ces chaînes).

## Scènes (clé « scenes » de verses.json, lues par load_scenes)
10 images IA 4:5 (1122×1402) q95, sans texte ni filigrane :
- V1 : ancre-13 (salon de Noël), scene-14 (boules dorées), scene-15 (feux d'artifice),
  scene-16 (toast) — 4 scènes, crossfade 15 frames.
- V2 : ancre-17 (randonneur à l'aube), scene-18 (route), scene-19 (ciel de ville).
- V3 : ancre-20 (cierges), scene-21 (vitrail), scene-22 (mains en prière).

## Rendu — 3 clips uniquement
`VIDEOS=v1,v2,v3 CLIPS_ONLY=1 python3 scripts/build_clips.py`
(statuts/teaser ignorés ; MP3, covers et anciens statuts/teaser de la salve B
inchangés). Contrôles : `python3 scripts/controles.py` (largeur max 740),
`python3 scripts/scan_interdits.py` puis `--controle DSKY`.
