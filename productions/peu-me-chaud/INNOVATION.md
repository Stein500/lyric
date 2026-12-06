# INNOVATION — ENCRE CONTRASTE VÉRIFIÉE

**Annoncée à l’artiste avant toute génération d’image, le 2026-12-02.**

## Problème constaté
Les futurs fonds animés comportent des zones tantôt sombres, tantôt claires. Une couleur de paroles fixe peut donc devenir illisible, surtout avec une écriture manuscrite chaotique et des glyphes de tailles variables.

## Principe retenu
Pour chaque vers, le moteur calcule d’abord la position exacte de chaque glyphe : taille auto-ajustée, chaos déterministe, tracking de sécurité, retour à la ligne, onde verticale et dérive horizontale. Il mesure **ensuite** la luminance réelle du fond dans les rectangles effectivement occupés par les glyphes, puis choisit :

- luminance `< 92` : encre crème ;
- luminance `> 150` : encre noire ;
- entre les deux : encre dorée ;
- contour de contraste opposé dans tous les cas.

Le désordre est borné par une graine stable `(index du vers, index du glyphe)` : même graine, même rendu. Le moteur vérifie les largeurs caractère par caractère et empêche les collisions de glyphes voisins.

## Vérification prévue et critère de réussite
1. Journal `controle/luminance-encre.json` : un enregistrement par vers avec luminance mesurée, encre retenue, largeur maximale, taille et nombre de lignes.
2. Trois frames témoins sur fond sombre et trois sur fond clair : l’inversion crème/noir doit être visible et confirmée par les pixels du rendu.
3. Test automatique de largeur `<= 740 px` pour les 50 vers et test de non-recouvrement des boîtes voisines.
4. Contrôle visuel 1:1 de frames rendues, pas seulement du code.

**Statut au 2026-12-02 : annoncée, implémentation et mesures à produire. Aucune conformité n’est déclarée avant ces contrôles.**

- Préflight fixe partiel effectué : `controle/preflight-typo-fixe.json`, 50 vers, 737 px max, 14 mesures sur images disponibles, toutes crème ; pas encore de preuve sur fond clair ni en animation.

## Reconstruction

Le moteur échantillonne les positions des glyphes pendant la première seconde de chaque vers (`controle/encre-reconstruction.json`). Il retient une seule couleur par vers selon la moyenne, afin d'éviter les clignotements. 32 positions animées sont mesurées par vers ; la suite des plans longs n'est pas échantillonnée et le recadrage FFmpeg peut arrondir à deux pixels. Le résultat ne démontre donc pas une adaptation continue parfaite ni une inversion sur fond réel. Témoins sombre et clair synthétiques : `controle/encre-temoin-sombre.jpg`, `controle/encre-temoin-clair.jpg`.
