# FICHE DE PRODUCTION — Grande Pompe

```text
TITRE EXACT              : Grande Pompe
ARTISTE À L'ÉCRAN        : DSKY
LANGUES                  : français
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif « Grande Pompe* »
                          (fichier .ogg Opus 48 kHz stéréo, durée décodée 2:22,07 — mesurée)
PAROLES / HORODATAGES    : LRC cp1252, 38 lignes, 13.46 → 118.08 s — calage PROVISOIRE (non écouté)
CRÉDITS INTERDITS        : nom présent dans le nom du fichier source (jamais recopié dans un livrable)
                          + « Lavf62.3.100 » (encoder du maître) + tout nom de plateforme
FORMAT DES SCÈNES        : 4:5 — 1080×1350 exact (normalisé par recadrage « cover », sans déformation)
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE
IMAGES DE SCÈNES         : 20 en 2 × 10 (salve A livrée, salve B au prochain tour)
INNOVATION               : étincelles d'or pilotées par la section — voir INNOVATION.md (annoncée AVANT génération)
ANIMATIONS DES PAROLES   : ondulation sinusoïdale lente, dérive horizontale douce, entrée 12 % / sortie 10 %,
                          taille auto 66 → 46 px, une encre par vers (mesurée), halo opposé, alpha-over
STYLE ET PALETTE         : seinen + aube colorée (corail, pêche, or, lavande) — choix artiste
PERSONNAGE / ANCRE       : personnage masculin fictif, tenues fermées, skyline côtière à l'aube (scène 01)
REFRAIN                  : début source 42.44 s ; fin source provisoire (fin = début suivant)
TEASER (1 seul, 10,00 s) : [42.44, 52.44] source (refrain) — statut : à rendre (salve B)
COUVERTURES              : 2 (carrée MP3 + verticale) — 100 % IA, texte dans l'image — statut : à générer
DOSSIER                  : productions/grande-pompe/
```

## Zones sûres et bandes de paroles (§6)

- Format final 1080 × 1920, 30 i/s. Scènes 4:5 1080×1350 → agrandies à 1536 × 1920
  (échelle uniforme 1,4222), fenêtre 1080 de large, glissement max ±108 px (10 % de la largeur),
  zoom lent ≤ 4 % — **aucun étirement, aucun bord noir, aucun outpainting**.
- Paroles : bande nominale y = 620 → 1340, largeur mesurée ≤ 740 px, centrées.
  **Écarts connus (visage dégagé) :** scènes à visage bas (05, 06, 10 — visage jusqu'à
  y ≈ 760 après recadrage) → bande de texte abaissée à y = 800 → 1400. Écart écrit ici, pas subi.
- Aucun texte ni élément essentiel dans y < 144 ni sous y = 1574 ; rien d'essentiel en x ≥ 910
  entre y = 960 et 1690 (commandes TikTok). Badge en y = 160 ; filet en y = 1540 (x 60 → 900) ;
  sticker WTBW en (70, 1430) ; clochette en (950, 300) — hors zones interdites.
- Aucun drapeau, QR, coordonnées, lien ou logo. Tenues fermées, personnages fictifs.

## Statuts (§1)

| Étape | Statut |
|---|---|
| Sources + LRC + carte des vers | **contrôlé** (encodage cp1252 vérifié sur les octets, 2 artefacts corrigés et consignés) |
| Salve A (scènes 01 → 10) | **généré + inspecté** (aucun texte à l'œil ; **05 et 10 à régénérer** : casting incohérent, déclaré) |
| Salve B (scènes 11 → 20) | **généré + inspecté** (aucun texte ; normalisés 1080×1350) |
| Moteur de paroles + ports §7.0 | **contrôlé** : 38/38 vers, largeur max 737 px, 0 chevauchement, encres crème/noir/doré mesurées |
| Fondu entre scènes | **corrigé et revérifié** (ancien → nouvelle sur 0,4 s ; un fantôme inversé avait été détecté sur frame de test) |
| Teaser (300 frames, 10,00 s) | **rendu + contrôlé** (frames=300, 1080×1920, faststart, noir 0,10 : aucun, ebur128 −13,4 LUFS) — **à re-rendre après régénération de la scène 05** (visible en fondu d'ouverture) |
| Innovation (étincelles) | **validée** : 1845 px dorés nets au refrain vs 0 en couplet (différence ON/OFF), facteur ∞ ≥ 5 — `reports/rapport_innovation.json` |
| Clip complet | **proposé** (≈ 5 min de rendu) — après régénérations |
| Covers (carrée + verticale) | **proposé** (limite de 10 images/tour atteinte) |
| MP3 + scanner + contrôles complets | scripts **versionnés et testés** (scanner : KO détecté sur test, puis conforme après zappage `encoder`) — exécution finale après covers |

## Ce qui n'a pas été vérifié

- **L'audio n'a pas été écouté** (pas d'oreille humaine dans le bac à sable) : calage LRC
  provisoire ; si l'intro contient un crédit parlé, l'artiste doit le signaler pour que
  l'intro visuelle devienne muette (§9) et le clip sera régénéré.
- Détection de texte dans les images : **inspection visuelle humaine (moi) à 1:1**, pas d'OCR
  outillé — déclaré comme tel.

---

## PRODUCTION FINALE (2026-12-12)

### Livrables (`livrables/`)
| Fichier | Taille | État |
|---|---|---|
| `clip-grande-pompe.mp4` | 54 965 614 o (**> 50 Mo — signalé**) | rendu, contrôlé, **défauts : 0** |
| `teaser-grande-pompe.mp4` | ~5 Mo | re-rendu après régénérations, **défauts : 0** |
| `mp3-grande-pompe.mp3` | 7 583 952 o | encodé du maître, 320 kb/s, 48 kHz, 4 frames ID3 (TIT2/TPE1/TALB/APIC) |

### Contrôles réels (`reports/controles.json`) — `defauts: 0`
- clip : 147,07 s, 1080×1920, 30 i/s, 4412/4412 frames décodées, faststart ✓, aac ; blackdetect 0.10 = **0** ; freezedetect (défaut) = **0** ; freezedetect −70 dB = **0** ; ebur128 = **−14,1 LUFS** (≥ −14), LRA 6,8.
- teaser : 10,000 s, **300/300 frames**, blackdetect 0.10 = 0, −13,4 LUFS.
- mp3 : 142,104 s, 320 000 b/s, 48 kHz, stéréo, tags conformes, −14,0 LUFS.
- (blackdetect à seuil 0.98 signale le quasi-blanc : non pertinent, le test de noir est le 0.10.)

### Contrôle de crédits (`reports/scan_interdits.json`)
5/5 livrables conformes : interdits `treblo` = 0, `lavf` = 0 ; contrôles de marque (isom/mp42/avc1, dsky/grande sur mp3, ihdr/idat sur png) = 0 ; test à l'enverse mp3 = 0 (précision : les tags MP3 sont UTF-16, la présence exacte de DSKY/GRANDE POMPE y est vérifiée structurellement via mutagen dans les contrôles).

### Qualité image
- `reports/planche-clip.png` : planche16 plans (2,0 → 144,0 s) — inspection : scènes, bandes, encres, carte finale conformes.
- `reports/crop-cover-square.png` + `crop-cover-vertical.png` + `crop-cover-square-wtbw.png` : crops 1:1 du lettrage — **orthographe exacte « GRANDE POMPE » / « DSKY » / « WTBW »**, aucun autre texte.
- Scènes 05 et 10 régénérées (casting ouest-africain, scène 10 sans tour) puis normalisées 1080×1350.
- 20 scènes générées par IA, teinte « Seinen et aube colorée », gates 38/38 (737 px max), 0 chevauchement.

### Innovation (`reports/rapport_innovation.json`)
Réf ON/OFF : bande y<620 active côté refrain (1845 px mesurées) vs couplet (0 px) ✓.

### Limites déclarées
- L'audio n'a **pas été écouté** : contrôles mesurés uniquement (ebur128, blackdetect, freezedetect, frames).
- Détection de texte = **inspection visuelle** (planche, crops, frames), pas d'OCR.
- La source maître n'est **pas dans le dépôt** : déposer `Grande Pompe*.ogg` à la racine pour rejouer les scripts.
- Le rendu clip (~25 min sous sandbox) sera bien plus lent sous Termux.
