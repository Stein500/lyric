# Livraison — Entre tes mains (TechStein)

## Titre et artiste
- **Titre** : Entre tes mains
- **Artiste** : TechStein

## Captions
Entre tes mains · TechStein · WTBW

## Livrables

| Fichier | Format | Différence / choix |
|---|---|---|
| `livrables/clip-entre-tes-mains-5x7.mp4` | 5.5:7 1100×1400, 30 i/s, 112,10 s | clip natif, rien de rogné (demande explicite : pas de 9:16) |
| `livrables/teaser-entre-tes-mains-9x16.mp4` | 9:16 1080×1920, 10,00 s = 300 i | extrait du hook [85,02 → 95,02] |
| `covers/cover-verticale-1-entre-tes-mains.jpg` | 1100×1400 | **à générer** (limite 10 images/tour) |

MP3 : non livré (option `MP3_DELIVERY = false`).

## Empreintes
- clip-entre-tes-mains-5x7.mp4 : `e66fe42eaeae24dac1e98865cf485b4585969f810f8f51df1f1f2e4691c25386`
- teaser-entre-tes-mains-9x16.mp4 : `1a9073c9cb360f80236d586a41243ad7cf21549dd3e360b0b3f4ea723a018851`

## Contrôles
- `qa/controle.json` : dimensions, images, cadence, codecs, BT.709, faststart, noir, gel, LUFS/LRA/crête,
  angle du cercle ; **0 crédit interdit** + test à l'envers OK.
- `livrables/frame-ocr-report.json` : crédit parlé sans texte, carte finale titre reconnu, **18/18 vers**,
  aucun terme interdit lu.

## Déclaration IA
- Visuels : **oui** (20 scènes générées par IA, normalisées 5.5:7).
- Audio : source prière (maître conservé) + instrumental (source existante), **mixé** (sidechain, plaque de basse,
  normalisation) — aucune génération audio.
- Traitements : moteur de paroles déterministe, halo solide, encre adaptative, badge animé, progression circulaire ensō.

## Non mesuré
- Halo : conforme par construction (recette halo_solide, encre P10/P90) ; vérification visuelle non possible (pas de vision).
- Angle du cercle : mesuré sur les frames rendues (qa/controle.json).
