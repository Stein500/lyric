# INNOVATION — annoncée AVANT toute génération (v7.6 §2)

**Titre :** « Plancher de contraste par glyphe » (PCPG)
**Statut :** ANNONCÉE à l'artiste le 2026-12-06, avant la première image générée.

## 1. Problème constaté sur ce morceau

La v7.6 §4 reconnaît que les images générées « gênent parfois la lecture ». Le contrôle pigmentaire
prévu au §7.2 mesure **une luminance moyenne par vers**. Or, sur un clip bâtı sur 20 photos
golden-hour, chaque vers traverse des zones très différentes (ciel safran clair, mur ocre, ombre
verte des palmiers, poussière en contre-jour). Une moyenne de vers peut donc être « fond moyen »
alors que **deux glyphes** sont posés sur un ciel surexposé : le vers est déclaré lisible, et il
ne l'est pas. Le défaut est invisible dans un journal par vers.

## 2. Principe retenu

On mesure **sous chaque glyphe**, pas sous le vers.

1. Les glyphes sont d'abord placés exactement (chaos déterministe + onde à l'instant t).
2. Pour chaque glyphe, on échantillonne la **luminance réelle du fond composé** (avant texte) dans
   sa boîte, au percentile 90 (pire cas clair) **et** au percentile 10 (pire cas sombre).
3. On calcule le **rapport de contraste WCAG** de trois encres candidates :
   crème `#F6E7C1`, noir profond `#12100D`, doré `#E8B23A`.
4. Règle par défaut du §7.2 conservée (fond < 92 → crème ; > 150 → noir ; sinon doré), **sauf** si
   cette encre tombe sous le plancher : on prend alors l'encre qui maximise le contraste.
5. **Plancher : 4,5:1.** Si même la meilleure encre est sous 4,5:1, on ajoute un **contour de
   contraste opposé** (jamais un voile, jamais une plaque) et on **re-mesure** l'anneau de contour
   pour prouver que le plancher est atteint.
6. Chaque ligne écrit dans `journal-encre.jsonl` : luminance min/moy/max du fond, encre retenue,
   contraste avant, contraste après, glyphes sous plancher.

## 3. Comment c'est vérifié (mesurable, pas déclaratif)

- `journal-encre.jsonl` : une entrée par vers, avec `contraste_min_avant`, `contraste_min_apres`,
  `glyphes_sous_plancher_avant`, `glyphes_sous_plancher_apres`.
- Objectif chiffré : **0 glyphe sous 4,5:1 après correction** sur l'ensemble des 47 vers.
- 3 images témoins rendues avant le rendu long : un vers sur fond sombre, un sur fond clair, un
  à cheval sur les deux → on vérifie que les glyphes changent d'encre *à l'intérieur du même vers*.
  Ce sont ces témoins qui prouvent l'innovation (une règle par vers ne peut pas produire ce
  résultat).
- Écart assumé : le contraste WCAG est calculé sur la luminance du fond ; le rendu vidéo ajoute
  grain et mouvement. Le journal mesure donc le **fond réellement composité**, pas l'image source.

## 4. Pourquoi ce n'est pas la règle du §7.2

Le §7.2 impose une encre par vers, choisie sur une luminance de vers. Le PCPG descend au glyphe,
impose un plancher numérique vérifié après coup, et **rouvre la décision** quand le plancher n'est
pas tenu. Il ne remplace pas le §7.2 : il le rend falsifiable.

## 5. Deuxième apport (secondaire, non revendiqué comme l'innovation principale)

**Vers ancrés sur l'onde mesurée, pas sur le LRC seul** : la dérive verticale de chaque glyphe est
modulée par l'enveloppe RMS mesurée du maître dans la fenêtre du vers (amplitude ≤ 10 px), ce qui
absorbe les micro-décalages du LRC (deux vers du pont sont à 1,7 s). Le journal des RMS sert aussi
de **diagnostic de calage** : un vers dont le LRC annonce du texte pendant un silence est signalé
`calage_provisoire`.

## 6. Si l'innovation ne peut pas être appliquée

Elle sera signalée **non appliquée** dans la livraison, avec la raison, et le §7.2 seul fera foi.
Aucun chiffre ne sera inventé.
