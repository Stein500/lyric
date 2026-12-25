# Fiche de production — Noël, refrains seuls

## Chansons

- **Bells of Joy** : refrain source 52,17 → 77,45 s ; 6 vers ; 10 images demandées.
- **Beat wê ce soir** : refrain source 3,51 → 23,91 s ; 6 vers ; 10 images demandées.

## Choix de livraison

- Format vertical **5:9**, **1080 × 1944**, 30 i/s.
- Deux refrains séparés, avec leur extrait audio complet du refrain.
- Les clips complets sont une étape ultérieure.
- Chaque teaser futur sera unique par chanson et contiendra le refrain entièrement ; la durée de 10 s du prompt est secondaire à cette consigne actuelle.
- Artiste à l’écran : non confirmé. Le badge alterne **WTBW** et le titre exact ; aucun nom n’est inventé.

## Images et style

- Univers de Noël béninois chaleureux, personnages fictifs, aucun texte dans les images générées.
- Paroles ajoutées par le moteur : Caveat 700, halo opaque, encre adaptative, médaille ensō.
- Les images peuvent être réutilisées. Pour le refrain de **Bells of Joy**, les plans 03 et 05 sont substitués à la scène 02 afin de ne pas couvrir les visages bas ; ce choix est consigné dans `production.json` et les rapports QA.

## Livrables des refrains

- `livrables/refrain-bells-of-joy-5x9.mp4` : 25,300 s, 759 images, 7 478 163 octets ; SHA-256 `096c78cf4eda6bcac9c5d0663c67459f3786dd8d62dffd417a9b8a91c01909aa`.
- `livrables/refrain-beat-we-ce-soir-5x9.mp4` : 20,400 s, 612 images, 7 379 984 octets ; SHA-256 `d2de8e3a0904646e56df1d27b7100cd31dde64868155b5edd103193003cd884b`.
- Les 20 images IA sont normalisées en 5:9. Les deux MP4 sont des refrains seuls, pas les clips complets.
- Contrôles `qa/controle.json` : dimensions, images, cadence, codecs, BT.709, faststart, noir, gel, son et cercle : **conformes pour les deux fichiers**.
- Scanner `livrables/scan-report.json` : 0 occurrence de crédit interdit ; les 4 tests à l’envers détectent chacun 3 occurrences injectées.
- OCR et écoute humaine : non mesurés. La corrélation audio avec le maître est mesurée à 1,0 avec décalage 0 ms.

## Commandes

```bash
python -m venv .venv
.venv/bin/pip install -r productions/noel-refrains/requirements.txt
.venv/bin/python productions/noel-refrains/scripts/construire_cartes.py
.venv/bin/python productions/noel-refrains/scripts/normaliser_scenes.py
.venv/bin/python productions/noel-refrains/scripts/rendre_refrains.py --song all --temoins
.venv/bin/python productions/noel-refrains/scripts/rendre_refrains.py --song all
.venv/bin/python productions/noel-refrains/scripts/controler.py
.venv/bin/python productions/noel-refrains/scripts/scan_deliverables.py
```

Les dossiers `scenes/`, `scenes_5x9/`, `work/` et les vidéos sont ignorés par Git. Les scripts, la configuration et les petites cartes sont versionnés.
