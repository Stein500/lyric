# ENTRE TES MAINS — la prière, paroles animées

Film de **98,90 s**, 1080 × 1920, 30 fps. « Entre Tes mains » en entier, coupé de 0:02,6
à 1:41,5. Ce n'est pas un clip d'anniversaire : c'est la prière telle qu'elle est dite.

## L'idée

Une prière ne se lit pas d'un bloc. Les mots se posent **un par un**, à leur place exacte
dans le chant : chaque mot monte de 14 px, apparaît en 0,26 s, s'allume en **or** une
demi-seconde, puis revient au crème. Le mot suivant prend le relais. Quand la phrase
suivante commence, la précédente s'efface en 0,55 s — jamais de coupure.

Le bloc entier monte doucement de 10 px pendant que la phrase se dit : le texte respire.

## Le découpage

| Temps | Plan | Extrait |
|---|---|---|
| 0:00 → 0:30 | `pri-01` bougies et fumée | « Seigneur, en ce début de semaine… Merci pour la grâce de ce jour » |
| 0:30 → 0:52 | `pri-02` lumière de vitrail sur la pierre | « Ta protection sur ma vie et sur ma famille… La paix dans l'esprit » |
| 0:52 → 1:08 | `pri-03` chapelet sur le lin | « Que Ta volonté soit faite en moi… Remplis mon cœur de foi » |
| 1:08 → 1:26 | `pri-05` bougie dans la fenêtre au crépuscule | « Je Te confie mes projets et mes rêves… » |
| 1:26 → 1:39 | `pri-04` aube sur la mer | « Entre Tes mains, je remets tout. Au nom de Jésus, Amen, debout. » |
| 1:39 → 1:38,9 | carton final | `DSKY WTBW` + « WOLOF TECHSTEIN BEAT WÊ » |

## Le cadre permanent

- En haut à gauche, `ENTRE TES MAINS` en petites capitales espacées, or, filet dessous.
- En bas, au centre : filet, **sigle**, **`DSKY WTBW`** en 36 px.

## Ce qui a été généré

5 fonds (`assets6/`), aucune personne, aucun texte : bougies et fumée, éclats de vitrail
sur un mur de plâtre, chapelet en bois sur lin, aube sur la mer, bougie dans une fenêtre.
Étalonnage : noir chaud, or, contraste dur ; voile bas et vignettage cuits dans l'image
pour que le texte reste lisible sur les flammes.

## Mesures

98,90 s · **−14,0 LUFS** · 8,7 Mo · H.264 high + AAC 192 k + `faststart`.

## Régénérer

```bash
python3 priere.py --stills    # 7 images de contrôle
python3 priere.py             # le film (≈ 6 min de rendu)
```

Une version courte de 30 s peut être tirée en changeant `CUT0` / `CUT1` en tête de script.
