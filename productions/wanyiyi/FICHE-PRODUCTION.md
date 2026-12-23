# Fiche de production — Wanyiyi (L'Amour)

**État : clips et teaser livrés et contrôlés. Covers : pas encore générées (limite d'images de l'outil atteinte).**

| | |
|---|---|
| Titre | Wanyiyi (L'Amour) |
| Artiste à l'écran | aucun : non confirmé. Badge `WTBW` ↔ `Wanyiyi` |
| Langues | japonais (romaji), français, langue béninoise |
| Audio maître | désigné par le motif `Wanyiyi*.ogg`, 174,29 s, −14,1 LUFS, crête −0,9 dBFS. Jamais généré, seulement converti en AAC 256 kb/s |
| Scènes | 20 images générées par IA, 4:5, ancre comprise, 2 salves de 10 |
| Style | anime romantique Bénin × Japon, couple adulte fictif ; rose, or, indigo |
| Options | MP3, GIF, making-of, version alternative, cover animée : toutes à `false` |

## Vidéos

| | 9:16 | 4:5 | Teaser 9:16 |
|---|---|---|---|
| Dimensions | 1080×1920 | 1080×1350 | 1080×1920 |
| Images / durée | 5379 / 179,30 s | 5379 / 179,30 s | 300 / 10,00 s |
| Extrait source | entier + 5 s de carte finale | idem | 36,30 → 46,30 s |
| Volume / crête | −14,1 LUFS / −0,9 dBFS | −14,1 / −0,9 | −13,4 / −1,8 |
| Son comparé au maître | corrélation 0,9998, décalage 0 ms | 0,9998, 0 ms | 0,9999, 0 ms |
| Noir / gels (−70 dB et défaut) | 0 / 0 | 0 / 0 | 0 / 0 |
| Cercle : écart maximal mesuré | 0,2 % du tour | 0,2 % | 0,3 % |
| Vers relus par OCR dans le clip | 51 / 52 | 52 / 52 | planche regardée |
| Images muettes contrôlées (intro + 2 crédits parlés) | 37, texte ajouté 0,0 % | 37, 0,0 % | sans objet |

H.264 yuv420p BT.709, 30 i/s, AAC, faststart ; aucune métadonnée ni nom de logiciel.

- **`frame-ocr-clip-wanyiyi-9x16.json` indique `passed: false`** : l'OCR ne lit pas « djalé » (v12). Le mot a été vérifié à
  l'œil, à 100 %, sur l'image à 35,6 s : il est correct et lisible. Le rapport n'a pas été modifié.
- Test à l'envers des images muettes : la même mesure donne 8 à 21 % sur des images qui portent un texte.

## Paroles

- Caveat 700. Paroles de 116 à 176 px ; traductions de 96 px au moins en 9:16, 88 px en 4:5. Largeur maximale mesurée : 735 px (limite 740).
- Halo opaque, 0 visage couvert, 46 px au moins sous le menton. Défilement vers le haut, 110 px au plus.
- Bandes réellement utilisées : y 877 → 1522 (9:16) et 667 → 1202 (4:5).
- Contraste encre/halo ≥ 18,6 ; traduction/halo ≥ 6,53. Détail par vers : `qa/lisibilite-*.json`.
- Séparation avec le décor sous 4,5 : v12, v15, v23, v28, v34 (9:16, minimum 4,32) ; v08, v23, v39 (4:5, minimum 4,43).

### Écarts assumés avec le prompt v8.0

1. Paroles plus basses que la bande nominale, pour dégager les visages.
2. Taille au-dessus de 132 px pour les vers courts : « paroles bien grosses ».
3. Formule de largeur de ligne remplacée par une coupe à 724 px, puis une mesure des lettres réelles.
4. La traduction a sa propre couleur (or ou vermillon) : deux couleurs dans le même bloc.
5. Cercle de progression à la place du filet droit : demande de l'artiste.
6. Mesure du noir faite avec `pic_th=0.98` au lieu de `pix_th=0.98`, qui signale presque toute l'image à tort.

## À confirmer par l'artiste

- **Nom d'artiste.**
- **Mots en langue béninoise** : affichés tels que dans le LRC, sens non traduit. « Ayon dèkpè, kimi wa kirei » → « Tu es belle » ne traduit que le japonais.
- **Traductions japonaises** : faites par l'IA, à relire.
- **Vers corrigés** : `cSur` → `cœur`, `wakatte ru` → `wakatteru`, `ai shiteru` → `aishiteru`.
- **Cinq départs recalés** au spectrogramme, sans écoute : v13, v20, v52, v53, v54.
- **Voix probable vers 143,9 – 146,7 s**, absente du LRC : rien n'est affiché.
- **Début du teaser** : la fin de « Yiwan noumi, djalé » (LRC jusqu'à 36,95 s) peut s'entendre pendant 0,65 s, sans texte.

## Ce qui n'a pas été vérifié

- Aucune écoute humaine, aucun visionnage en continu : les contrôles portent sur des images et des mesures.
- Aucun test sur téléphone ni sur une plateforme.

## Ce qui a échoué, puis a été corrigé

- Premiers rendus : carte titre affichée avant le crédit parlé, contraire au prompt. Refaits avec une intro muette.
- Fichiers de 104 Mo : ramenés sous 50 Mo, en une seule compression.
- Premiers contrôles trop faibles ou faux : cercle, OCR, BT.709 incomplet, nom de logiciel resté dans les fichiers. Tous repris.
- Résolution : les scènes 02 à 20 ont 922×1152 px utiles, agrandies à 1536×1920. Un léger adoucissement est possible en plein écran.

## Déclaration IA

Les 20 scènes sont générées par IA. Paroles, cercle, badge, vagues, étincelles, pétales, clochette et carte finale sont dessinés par script.
Traductions et mise en page faites par un agent IA. L'audio est celui de l'artiste.

## Refaire le clip

```
pip install -r requirements.txt && cd scripts
python construire_cartes.py && python mise_en_page.py
python rendre.py 9x16 ../livrables/clip-wanyiyi-9x16.mp4
python rendre.py 4x5 ../livrables/clip-wanyiyi-4x5.mp4
python rendre.py teaser ../livrables/teaser-wanyiyi-9x16.mp4
python controler.py ../livrables && python frame_ocr.py clip-wanyiyi-9x16.mp4 && python scan_deliverables.py
```
