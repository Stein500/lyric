# QUATRE FILMS · QUATRE FORMATS · QUATRE MOUVEMENTS

Même famille que la prière, mais le texte prend toute la place : corps de **88 à 162 px**
selon le format (contre 72 avant), et quatre animations différentes — une par film.

| | Film | Chanson | Format | Durée | Mouvement |
|---|---|---|---|---|---|
| A | `FILM-PRIERE-A-1x1.mp4` | Entre Tes mains | 1080×1080 | 45,5 s | **la ligne monte** (52 px, 0,55 s) puis s'efface |
| B | `FILM-PRIERE-B-4x5.mp4` | Dès le début | 1080×1350 | 25,6 s | **lettre par lettre**, décalage 0,028 s |
| C | `FILM-PRIERE-C-9x16.mp4` | Calm in off down | 1080×1920 | 32,5 s | **mot par mot**, le mot neuf s'allume en or |
| D | `FILM-PRIERE-D-16x9.mp4` | Gbètché vivi | 1920×1080 | 35,3 s | **glissement horizontal** : entre par la droite, sort par la gauche |

## Les quatre mouvements

- **lines** — la phrase arrive d'un bloc, elle monte de 52 px en 0,55 s avec une décélération
  franche, puis elle s'efface quand la suivante arrive. Le plus posé.
- **letters** — chaque lettre se pose à 28 ms d'intervalle, montée de 26 px. Effet d'écriture
  qui se trace : c'est celui qui colle le mieux à une prière dite lentement.
- **words** — mot par mot, montée de 20 px, le mot qui vient d'apparaître est **en or**
  pendant une demi-seconde. Le plus rythmé.
- **push** — la ligne entre par la droite (60 % de la largeur parcourue) et la précédente
  sort par la gauche. Le seul mouvement latéral, pensé pour le 16:9.

## Les décors

Ils viennent de **tous les dossiers d'images**, anciens et neufs :

| Film | Plans |
|---|---|
| A | `assets7/new-03` fleurs séchées et chapelet · `assets6/pri-03` chapelet · `assets6/pri-01` bougies · `assets7/new-05` eau noire |
| B | `assets6/pri-02` vitrail · `assets7/new-01` flamme · `assets7/new-06` rideau · `assets6/pri-04` aube |
| C | `assets7/new-04` blé au crépuscule · `assets7/new-02` mer · `assets6/pri-05` bougie · `assets4/flo-03` lilas |
| D | `assets7/new-02` mer large · `assets7/new-06` rideau · `assets5/pet-04` lin · `assets7/new-05` eau |

Étalonnages différents pour ne pas répéter la même couleur : **or** (A, B), **acier** (C,
froid, contraste dur), **couleur chaude** (D).

## Le cadre

- Titre en haut à gauche, petites capitales espacées ; **une étoile** à quatre branches en
  haut à droite (dessinée au vecteur, donc nette à toutes les tailles).
- En bas au centre : sigle + **`DSKY WTBW`** à 36 px (46 px en 16:9).
- Carton final sur voile sombre : `DSKY WTBW`, **un cœur** en or, « WOLOF TECHSTEIN BEAT WÊ ».

> Les « emoji » sont dessinés au vecteur (étoile, cœur) : le rendu n'a pas de police
> emoji couleur, et un glyphe vectoriel reste net à n'importe quelle taille.

## Mesures

| Film | LUFS | Poids |
|---|---|---|
| A | −14,0 | 5,4 Mo |
| B | −14,0 | 4,3 Mo |
| C | −14,0 | 5,4 Mo |
| D | −14,0 | 7,0 Mo |

## Régénérer

```bash
python3 priere4.py --stills
python3 priere4.py a b c d
python3 priere4.py c            # un seul
```

Corps de base : `base = min(0.132 × largeur, 0.150 × hauteur)` ; au-delà de 3 lignes en
format large (4 en vertical), la police descend d'un cran automatiquement.
