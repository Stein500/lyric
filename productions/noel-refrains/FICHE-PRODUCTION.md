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

## État au tour de préparation

- Limite de l’outil : 10 images IA par tour.
- Images IA déjà générées : 6 pour Bells of Joy et 4 pour Beat wê ce soir.
- Les images témoins et les rapports de lisibilité sont des QA partiels, pas des clips livrés.
- Aucun clip final n’est déclaré tant que chaque salve n’a pas 10 images normalisées.
- OCR et écoute humaine : non mesurés.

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
