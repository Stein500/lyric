# INNOVATION — annoncée avant génération

**Production :** « Lassé Mais Je Tiens » — **proposée** le 19 décembre 2026, avant les appels de génération d'images.

## Innovation proposée

Un arc anime doux et résilient en **20 scènes 4:5 natives** (ancre comprise), livrées en deux salves de 10. Le personnage est un enfant béninois de 6 ans, fictif, fatigué mais résilient ; la trajectoire visuelle monte : ancre, lit, cartable, escalier, classe, couloir, horizon lointain, ami, retombe, soleil, pluie, arbre, ciel, plante, lanterne, montée, sommet, sourire, bras ouverts, debout. Le passage en 9:16 se fait par agrandissement uniforme et fenêtre panoramique horizontale, jamais par étirement ni outpainting.

Le lettrage défilant est un calque séparé en **Caveat 700, base 132 px (≈2× la moyenne)**, avec variations pseudo-aléatoires mais déterministes par glyphe et déplacement vertical ascendant. Une seule encre est choisie par vers à partir des extrémités de luminance mesurées sous le masque réel du lettrage (percentiles 10 et 90) ; le halo est l'opposé et **quasi opaque**, posé en dessous du remplissage. L'image bouge par panoramique et fondu, le texte reste net.

**Apport de ce tour : la lisibilité mesurée sous les glyphes.** Après un premier rendu où les couleurs des paroles se fondaient dans celles des décors, le critère de choix a été changé : on ne regarde plus la luminance moyenne mais les deux extrémités (P10/P90) du fond **réellement visible entre les glyphes**, et on impose un halo élargi (dilatation + flou + seuil) pour garantir un détourage solide. Les ratios halo/fond (P10 et P90) et encre/fond sont consignés par vers dans `livrables/typography-contrast.json`, même sous 4,5:1. Le filtre halo est appliqué sur la boîte englobante des glyphes pour garder le rendu rapide.

Le rendu ajoute un filet de progression, la signature WTBW, une clochette visuelle silencieuse et une carte finale ; aucun nom d'artiste non confirmé ni effet sonore n'est ajouté.

## Vérification prévue

- Ratios réels des 20 fichiers : exactement 4:5 après normalisation non-déformante.
- Cohérence ancre/personnage et palette : décors générés avec l'ancre en référence ; contrôle OCR et dimensions (pas de revue visuelle humaine).
- Largeur de chaque vers, tracking compris : contrôle scripté, seuil maximal 740 px, 5 lignes maximum, 132 → 116 → 100 → 86 → 74 → 64 → 56 → 48 px.
- Luminance/choix d'encre/halo : consignés par vers ; contraste halo/fond aux extrémités et encre/fond au percentile 25 également consignés, même sous 4,5:1.
- Pas de crédit technique visible : filtre de rendu et scanner post-rendu. La ligne masquée reste `disponible: true` ; son contenu source n'est pas recopié dans le dossier livré.

**Statut :** innovation proposée avant génération puis implémentée. Dimensions, lisibilité, rendu audio/vidéo, OCR des fonds et absence de texte généré sur les 20 fonds sont consignés dans les rapports `livrables/`. L'écoute humaine des paroles et l'approbation utilisateur finale ne sont pas revendiquées.
