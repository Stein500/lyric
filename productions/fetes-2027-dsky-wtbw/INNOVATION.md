# INNOVATION — annoncée AVANT génération des images

**Production :** Fêtes 2027 (3 clips) · DSKY · WTBW
**Annoncée le :** 2026-12-15, avant toute génération d'image (salves A et B) et avant tout rendu.

## Innovation retenue : « SOUFFLE LUMINEUX »

Deux effets couplés, construits par le moteur de paroles, jamais par l'image générée :

1. **Dispersal d'étincelles en fin de vers.** À la sortie de chaque message
   (derniers 10 % de sa durée), les glyphes eux-mêmes se dispersent : une pluie
   d'étincelles dorées est semée **aux positions réelles des glyphes** (onde
   comprise), puis monte doucement hors de la bande de texte avant de
   s'éteindre. Le mot « respire » au lieu de disparaître net.
2. **Vague de lumière.** Un ruban sinusoïdal doré, lent et bas-alpha, traverse
   la bande de texte sous les mots, en phase avec l'ondulation des vers : la
   ligne de vie visuelle de la série.

## Vérification annoncée

- **Dispersal** : script de contrôle qui compte les particules d'étincelles
  présentes dans les fenêtres [fin de vers −0,3 s, fin de vers +1,2 s] sur des
  frames extraites (comptage de pixels dorés hors bande de halo), et compare
  avec une fenêtre témoin sans fin de vers. Résultat chiffré publié
  (`rapports/innovation-souffle.json`), même si le comptage est faible.
- **Vague** : mesure de la présence du ruban sur frames témoins (3 phases),
  et mesure de son absence sous les glyphes (aucun voile sur les mots).

## Ce qui peut échouer (accepté d'avance)

- Sur les scènes les plus lumineuses (bokeh doré dense), les étincelles
  peuvent être peu contrastées : le comptage sera publié tel quel, sans
  rehaussement après coup.
- Si le comptage témoin et le comptage « fin de vers » sont identiques, l'effet
  est déclaré **non vérifié**, pas « réussi ».

## Rappel de règle

Aucun crédit technique à l'écran ni dans les métadonnées ni dans les noms de
fichiers. Le scanner d'interdits (§2 du prompt v7.7) est exécuté sur chaque
livrable, avec test à l'envers, et son rapport est publié.
