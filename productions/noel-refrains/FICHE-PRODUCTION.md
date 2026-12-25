# Fiche de production — Noël, refrains et clips complets

## Chansons

- **Bells of Joy** : refrain source 52,17 → 77,45 s ; audio maître décodé 138,623146 s ; 32 vers affichés dans le clip complet ; 10 images.
- **Beat wê ce soir** : refrain source 3,51 → 23,91 s ; audio maître décodé 168,019604 s ; 40 vers affichés dans le clip complet ; 10 images.
- `Joyeux Noël au Bénin` reste hors de cette production.

## Choix de livraison

- Format vertical **5:9 explicite**, **1080 × 1944**, 30 i/s.
- Les deux refrains sont livrés séparément ; les deux clips complets sont livrés ensuite, sans remplacer les refrains.
- Les clips complets contiennent tout l'audio maître et une fin de **5,00 s** ; titre bref à l'ouverture et carte `MERCI · WTBW` à la fin.
- Chaque teaser futur sera **unique par chanson et contiendra totalement son refrain** ; les teasers ne sont pas rendus dans cette étape.
- Artiste à l'écran : non confirmé. Le badge alterne **WTBW** et le titre exact ; aucun nom n'est inventé.
- Prompt universel courant : **[v8.3](../../PROMPT_UNIVERSEL_v8.3.md)**.

## Images et style

- Univers de Noël béninois chaleureux, personnages fictifs, aucun texte dans les images générées.
- Paroles ajoutées par le moteur : Caveat 700, halo opaque, encre adaptative, médaille ensō.
- Les 20 images IA sont normalisées en 5:9. Les clips complets réutilisent les **10 images de chaque chanson** sur toute la durée.
- Pour les refrains de **Bells of Joy**, les plans 03 et 05 sont substitués à la scène 02 afin de ne pas couvrir les visages bas ; cette substitution est propre au refrain. Les clips complets utilisent les 10 scènes dans l'ordre et sont documentés séparément.

## Livrables des refrains

- `livrables/refrain-bells-of-joy-5x9.mp4` : 25,300 s, 759 images, 7 478 163 octets ; SHA-256 `096c78cf4eda6bcac9c5d0663c67459f3786dd8d62dffd417a9b8a91c01909aa`.
- `livrables/refrain-beat-we-ce-soir-5x9.mp4` : 20,400 s, 612 images, 7 379 984 octets ; SHA-256 `d2de8e3a0904646e56df1d27b7100cd31dde64868155b5edd103193003cd884b`.
- Contrôles `qa/controle.json` : **conformes pour les deux refrains**.

## Livrables des clips complets

- `livrables/clip-bells-of-joy-5x9.mp4` : **143,633 s**, 4 309 images, **37 798 822 octets** ; SHA-256 `4cf0e3e48e86497939189bf491967000a748525b97f3df2286095539a8f40def`.
- `livrables/clip-beat-we-ce-soir-5x9.mp4` : **173,033 s**, 5 191 images, **52 862 262 octets** ; SHA-256 `31052988384d6fbfd4b6d17e89429b68e97df9bb9a0ac2fe8adef98218845aeb`.
- Les deux fichiers sont en H.264/AAC, 1080 × 1944, 30 i/s, BT.709, avec faststart et métadonnées techniques supprimées.
- Contrôles `qa/controle-clips.json` : **conforme=true pour les deux clips**. Frames noires et gels détectés : 0 ; corrélation audio : **0,9994** pour Bells of Joy et **0,9999** pour Beat wê ce soir, décalage 0 ms ; progression circulaire vérifiée.
- Mesures audio réelles : Bells of Joy **−13,9 LUFS**, crête vraie **−0,5 dBTP** ; Beat wê ce soir **−14,2 LUFS**, crête vraie **−1,1 dBTP**. Ces valeurs sont publiées sans les présenter comme une normalisation supplémentaire.
- Scanner `livrables/scan-report.json` : **159 fichiers, 0 occurrence interdite, 0 erreur de métadonnées**, 4 tests synthétiques à l'envers réussis.
- OCR et écoute humaine : **non mesurés**. Les frames extraites des MP4 et les bornes des 72 vers ont été contrôlées ; cela ne vaut pas validation OCR ou écoute.
- **Poids à signaler dans la PR** : le clip Beat fait 52 862 262 octets (environ 50,4 Mio), juste au-dessus de 50 Mio mais sous la limite GitHub de 100 Mio. L'exception est explicite ; les deux clips sont publiés sur la branche pour permettre les URLs figées sur SHA.

## Commandes

```bash
python -m venv .venv
.venv/bin/pip install -r productions/noel-refrains/requirements.txt
.venv/bin/python productions/noel-refrains/scripts/construire_cartes.py
.venv/bin/python productions/noel-refrains/scripts/normaliser_scenes.py
.venv/bin/python productions/noel-refrains/scripts/rendre_refrains.py --song all --temoins
.venv/bin/python productions/noel-refrains/scripts/rendre_refrains.py --song all
.venv/bin/python productions/noel-refrains/scripts/rendre_clips.py --song all --temoins
.venv/bin/python productions/noel-refrains/scripts/rendre_clips.py --song all
.venv/bin/python productions/noel-refrains/scripts/controler.py --mode refrains
.venv/bin/python productions/noel-refrains/scripts/controler.py --mode clips
.venv/bin/python productions/noel-refrains/scripts/scan_deliverables.py
```

Les dossiers `scenes/`, `scenes_5x9/`, `work/`, les témoins et les images de QA sont ignorés par Git. Les scripts, la configuration, les rapports JSON et les quatre MP4 explicitement listés dans `.gitignore` sont versionnés.
