# Fiche de production — Rasengan Chidori (Vent et Foudre)

```
TITRE EXACT              : Rasengan Chidori
SOUS-TITRE / ALBUM       : Vent et Foudre
ARTISTE À L'ÉCRAN        : non confirmé — badge animé WTBW ↔ titre, aucun nom inventé
LANGUES                  : français, langue béninoise
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif Rasengan*.ogg
PAROLES / HORODATAGES    : Rasengan*.lrc (cp1252), 58 vers, 2 vers-crédit masqués
CRÉDITS INTERDITS        : aucun à l'écran, dans les tags, les octets ou les noms de fichiers
FORMAT DES SCÈNES        : 4:5 natif — générées ~912×1136, normalisées 1536×1920 sans étirement
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE, ×2
POLICE / TAILLE          : Caveat 700 — base 132 px, échelle 132→116→100→86→74→64→56→48, 5 lignes max, largeur ≤ 740 px
IMAGES DE SCÈNES         : 20 (3 ancres comprises), en 2 salves de 10 — v2 salve A faite, salve B au prochain tour
FORMATS DE LIVRAISON      : 9:16 (1080×1920) + 4:5 (1080×1350) — zones sûres du prompt v8.0 §6
MOTEUR                    : réutilisé de productions/wanyiyi (branche arena/c406c32a-lyric),
                            lui-même issu de la recette « Nés Pour Briller » :
                            halo solide opaque, encre P10/P90, badge animé même habillage
STYLE ET PALETTE         : v2 (tour 3, demande explicite) anime Naruto en action — Rasengan bleu,
                            Chidori violet, village ninja, vallée des statues, aube et tempête
PERSONNAGES / ANCRES     : v2 Naruto (Rasengan), Sasuke (Chidori), Kakashi (sensei masqué) — 3 ancres
                            scènes 01-03. La v1 héros fictif est archivée (archive-v1-fictif/), non livrée.
                            Visage haut (menton < ~35–40 %), énergie basse, coin haut-gauche calme.
                            Note : personnages d'une œuvre sous droit d'auteur, fan-made à la demande de l'artiste.
REFRAIN                  : [9,66–33,69], [60,36–81,95], [121,0–146,0] provisoires (d'après le LRC)
TEASER (1 seul, 10,00 s) : 9:16 — provisoire source [13,91–23,91], à confirmer après les images
COUVERTURES              : ≥ 2, 100 % IA texte compris — à générer après les scènes
MP3                      : option MP3_DELIVERY = false (défaut v8.0)
OPTIONS                  : REFRAIN_GIF / MAKING_OF / ALT_GRADE / MOTION_COVER = false
DOSSIER                  : productions/rasengan-chidori/
```

## État au 2026-12-23 (tour 1 — images d'abord)

- Moteur copié depuis le dépôt « Nés Pour Briller » via `productions/wanyiyi`
  (scripts + Caveat-700.ttf) : `scripts/moteur.py`, `rendre.py`, `construire_cartes.py`,
  `controler.py`, `scan_deliverables.py`, `normaliser_scenes.py`, etc.
- `verses_map.json` construit : 58 vers, les 2 vers de crédit parlé sont conservés
  avec `texte_affiche: null` et `masque: "credit_technique"` (filtre aussi au rendu).
- **Salve A livrée : scènes 01–10** (`scenes/salve-a/`), ancre comprise, normalisées 4:5 exact.
  Contrôle visuel sur planche-contact (`qa/CONTACT-salve-a.jpg`) : même personnage,
  même tenue, visages hauts, **aucun texte** dans les images.
- **Salve B livrée : scènes 11–20** (`scenes/salve-b/`), générées 928×1152 avec l'ancre en
  référence, normalisées 4:5 exact. Contrôle visuel : `qa/CONTACT-salve-b.jpg` et
  `qa/CONTACT-20-scenes.jpg` — même héros, visages hauts, **aucun texte**.
- **20/20 images terminées.** Reste : covers 100 % IA (texte compris), puis rendus.

## Adaptations du moteur faites (tour 2)

1. `moteur.py` : motif source `Rasengan*.ogg` ; badge `('WTBW', 'Rasengan Chidori')` ;
   cartes intro/outro au titre exact ; stickers WTBW recalés sur les silences du refrain.
2. `construire_cartes.py` réécrit pour ce morceau + `controler.py` : motif `Rasengan*.lrc`,
   54 plans calés sur les débuts de vers (aucune scène adjacente répétée), refrains provisoires,
   aucune traduction. Exécuté : `verses_map.json`, `plans.json`, `CARTE-VERS.md` régénérés.
3. `rendre.py` : teaser provisoire 13,91 + 10,00 s, à confirmer sur l'audio.
4. `visages.json` : boîtes **provisoires** 01–20, à vérifier sur frames avant rendu.

## Mise à jour tour 3 — Naruto / Sasuke / Kakashi

- Demande explicite de l'artiste : « de vraies images générées de Naruto et Sasuke en action,
  Kakashi, les utilisateurs du Rasengan et du Chidori ».
- Les 20 images v1 (héros fictif) sont déplacées dans `archive-v1-fictif/` (`git mv`), **non livrées**.
- **Salve A v2 générée (01–10)** avec les ancres 01 Naruto / 02 Sasuke / 03 Kakashi en référence
  pour les scènes correspondantes, normalisées 1536×1920. Contrôle `qa/CONTACT-salve-a-v2-naruto.jpg` :
  personnages reconnaissables, aucun texte détecté visuellement. Point faible signalé : scène 07,
  têtes plus basses — le moteur placera les paroles sous les mentons.
- `scene_plan.json`, `prompts_scenes.json`, `visages.json`, `production.json` mis à jour (v2).
  `plans.json` inchangé (mêmes numéros de scènes).
- **Salve B v2 (11–20) au prochain tour** (limite 10 images/tour atteinte) : prompts dans `SALVES.md`.

## Mise à jour tour 4 — salve B v2 (9/10)

- L'artiste a réaffirmé la même demande Naruto/Sasuke/Kakashi : la salve A v2 du tour 3
  n'a **pas** été régénérée, la salve B v2 a été générée dans la continuité.
- **9 images livrées (11, 12, 14–20)**, normalisées 1536×1920, contrôle
  `qa/CONTACT-salve-b-v2-naruto.jpg` / `qa/CONTACT-19-scenes-v2.jpg` : aucun texte.
- **Scène 13 (Naruto, étincelles/Voie lactée) : génération en échec transitoire, puis limite de
  10 images/tour atteinte lors du réessai** — elle sera la **première image du prochain tour**.
  Total actuel : **19/20 images v2**.
- `visages.json` : boîtes provisoires des scènes générées ajoutées (11, 12, 14–20).

## Mise à jour tour 5 — scène 13, covers, alternatives

- Scène 13 enfin générée (1re image du tour) : **20/20 scènes v2 terminées**, normalisées 1536×1920.
  Faiblesse signalée : visage au milieu (regard vers le ciel), menton ~58 %.
- **6 covers 100 % IA, texte généré dans l'image** : 3 verticales 1080×1350 + 3 carrées 1080×1080.
  Vérification à 1:1 (`qa/ZOOM-TEXTES-covers.jpg`, `qa/CONTACT-covers-v2.jpg`) : titre, sous-titre
  et « WTBW » correctement orthographiés sur les 6, visages dégagés. Choix provisoire de l'artiste
  à faire parmi les 6 (défaut proposé : verticale-1-duel + carrée-1-duel).
- 3 alternatives 21–23 en `scenes/salve-c/` (propositions, `plans.json` inchangé par défaut).
- Reste à faire : installation des dépendances du moteur, mesure des largeurs de vers (portes §7.0),
  frames témoins d'encre, rendus 9:16 + 4:5 + teaser 10 s, contrôles §12 et scanner §3.

## Mise à jour tour 6 — Naruto uniquement, 5.5:7, vidéos livrées

- Demande explicite : uniquement Naruto dans les vidéos ; le 4:5 est abandonné au profit du
  **5.5:7 (1100×1400)**. La v2 Naruto/Sasuke/Kakashi est archivée (`archive-v2-naruto-sasuke-kakashi/`).
- 10 nouvelles scènes Naruto solo générées ; jeu vidéo v3 = **17 scènes Naruto**
  (7 réutilisées + 10 nouvelles), normalisées 1540×1960 (11:14 exact). **Scène 13 « voix »
  défectueuse (tête dédoublée) exclue des plans** (`qa/defauts/`) : 16 scènes utilisées sur 54 plans.
- Moteur adapté : format `5x7`, `SRC 1540x1960`, badge titre sur deux lignes (lisible),
  encodage session `preset fast, crf 26, maxrate 5M` (chaque fichier < 51 Mo).
- **Rendus** (`livrables/`) : clip 9:16 1080×1920 (5113 i, 170,433 s, 50 437 874 o),
  clip 5.5:7 1100×1400 (5113 i, 170,433 s, 48 027 467 o), teaser 9:16 (300 i, 10,000 s, 3 352 331 o).
  Audio réel mesuré : 165,419 s.
- **Contrôles réels** (`qa/controle.json`, `scripts/controler.py`, code 0) : H.264/AAC, 30 i/s,
  BT.709, faststart oui ; interdits = **0** sur les 3 fichiers, test à l'envers positif ;
  noir standard (pix_th 0.10) = 0, noir strict (0.98) relevé (14/4/1 segments, scènes de nuit) ;
  gels = 0 aux deux seuils ; LUFS -14,7 / LRA 5,7 / crête vraie -0,5 dB (teaser -14,2/0,4/-1,6) ;
  cercle de progression mesuré conforme (±0,03).
- Frames de contrôle (`qa/frames-finales/`) : intro = titre seul ; **aucun texte pendant les
  passages de crédit parlé** (t=7 s et t=156 s) ; outro = « MERCI · WTBW · Rasengan Chidori ».
- Largeurs de vers : max mesurée 740 px (portes §7.0) ; encre adaptée vérifiée sur témoins
  (`qa/TEMOINS-5x7.jpg`, `qa/TEMOINS-9x16.jpg`). Médaille signalée « touche » sur plans 01/07
  (chevauche les pointes de cheveux dans les boîtes provisoires, pas les visages sur les témoins).
- **Non vérifié** : l'audio n'a pas été écouté ; les bornes du teaser (13,91 + 10 s, d'après le LRC)
  et les départs de vers restent provisoires au sens du prompt.
