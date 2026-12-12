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
