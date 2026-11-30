# INNOVATION ANNONCÉE AVANT GÉNÉRATION — v7.4

**Innovation retenue : la lisibilité adaptative pigmentaire.**

Le problème nommé par l'artiste : « des fois les couleurs des images générées gênent » la lecture.
Un contour fixe ne suffit pas, parce que la bande de paroles traverse parfois une zone très claire
(néon, brume blanche) et parfois une zone très sombre (boue, nuit).

Solution : avant de dessiner chaque vers, le moteur **mesure la luminance réelle du fond** sur la
zone exacte que le texte va occuper, puis **choisit automatiquement l'encre** :

- fond sombre → encre crème chaude, contour noir épais ;
- fond clair → encre noire, contour crème épais (inversion du contraste) ;
- fond moyen → encre bicolore, halo double.

Ce n'est pas un voile ni une plaque sur les paroles : c'est la couleur des glyphes qui s'adapte,
mesure à l'appui. Chaque vers consigne sa luminance mesurée et l'encre retenue dans
`verses_map.json`, donc la décision est traçable et vérifiable, pas esthétique.

**Deuxième apport : le chaos déterministe.** L'écriture chaotique applique à chaque glyphe une
rotation, une échelle et un décalage pseudo-aléatoires mais **déterministes** (même seed = même
rendu). Le mot ondule, l'ensemble reste calqué sur une ligne de base stable : chaos visible,
lecture intacte.

**Troisième apport : la respiration du chaos.** L'amplitude du désordre suit l'énergie du vers :
calme sur les couplets, débordante sur le refrain. Le chaos devient musical, pas décoratif.

Écrit avant toute génération de la version v7.4.
