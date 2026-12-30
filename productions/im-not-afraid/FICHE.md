# FICHE DE PRODUCTION — « I'm not afraid » (DSKY WTBW)

**Spécification :** PROMPT UNIVERSEL DE PRODUCTION LYRICS **v8.3** (spec gouvernante, supersede v8.5).
**Branche :** `arena/dcdbaaa4-lyric` · **§15 :** moteur réutilisé de `productions/wanyiyi` (`arena/c406c32a-lyric`), copié puis adapté.

## Livrables
- **Clip 9:16** `clip-im-not-afraid-9x16.mp4` — 1080×1920, 30 i/s, 220.12 s (6604 images), H.264/AAC BT.709 faststart.
- **Clip 5.5:7** `clip-im-not-afraid-5.5x7.mp4` — 1100×1400, 30 i/s, 220.12 s (6604 images), zóom lent ≤4 %, rien recadré.
- **Teaser 9:16** `teaser-im-not-afraid-9x16.mp4` — 1080×1920, **10.00 s exact = 300 images**, extrait du maître couvrant le refrain.
- **2 covers 100 % IA** (texte compris, orthographe vérifiée 1:1) : `cover-im-not-afraid-11x14.png` (1100×1400) + `cover-im-not-afraid-1x1.png` (1080×1080).

## Scènes (20, §15)
20 scènes IA générées en **2 salves de 10** :
- **Salve A** (01–10) : renaissance, debout, chaînes, brouillard, vide, flamme, carburant, eau, bas, étoile.
- **Salve B** (11–20) : refrain1, genoux, rêve, route, retour, chute, renaissance2, refrain2, calme, aube.
Format **native 5.5:7 (11:14 exact, 1540×1960)**, normalisées sans étirement. Style : fond noir, phoenix Bénin (vert/or/rouge), braises/fumée, typographie bâton/graffiti, désaturation des couplets → saturation maximale au dernier refrain. **Aucun texte dans les images IA.**

## Paroles & mise en page
- Base **132 px** (échelle 176→48), ≤5 lignes, largeur mesurée ≤740 px. Caveat 700.
- Halo **solide** 100 % opaque ; encre choisie sur P10/P90 du fond sous les glyphes, **une encre par couplet**.
- Traductions à l'écran à 65 %, couleur réservée, contraste ≥4.5:1.
- **Badge animé** : « DSKY WTBW » ↔ « WTBW » fondu.
- **Médaille de progression circulaire (ensō)** obligatoire ; **cœur playhead** qui bat avec l'audio.
- **Carte finale :** « MERCI · WTBW » + « I'm not afraid — DSKY WTBW ».
- **Crédit technique :** interdit absolu (§3). Les lignes de crédit parlé (`Wolof TechStein beat wê!`) sont masquées (`texte_affiche: null`, `masque: credit_technique`).

## Note sur le teaser
Le teaser 10.00 s débute à **89.9 s** (début du refrain). 89.9 + 10.0 = **99.9 s**, ce qui **coupe le vers s6_3** (« I'm not afraid, I'm not afraid », 98.0–102.5 s) en fin de teaser — signalé comme demandé.

## Moteur (§15)
Copié de `productions/wanyiyi` et adapté :
- Formats `9x16` + `5.5x7` ; source audio MP3 maître (`I'm not afraid- Daïsky.mp3`).
- `verses_moteur.json` (41 vers affichés, crédits masqués), `plans.json` (20 scènes), `visages.json` (aucune boîte → texte libre).
- Cartes titre/final adaptées ; badge artiste ↔ WTBW ; stickers CTA (ABONNE-TOI/LIKE/COMMENTE/PARTAGE).
- Contrôles : `controler.py` (dimensions, images, noir, gel, cercle, son, crédits interdits + test à l'envers), `scanner.py` (§3.4).
