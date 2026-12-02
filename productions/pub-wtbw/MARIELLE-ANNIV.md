# MARIELLE · 3 DÉCEMBRE 2026 — deux films, deux couvertures

Deux films pour son anniversaire, **une chanson chacun**, dans la famille « fleurs »
mais montés plus haut : or & chandelle d'un côté, crème & terracotta de l'autre.
`DSKY WTBW` en bas de **chaque plan**, sigle à gauche, 36 px — visible sans écraser.

## Film 1 · PÉTALES — 27,60 s

| | |
|---|---|
| Chanson | **Calm in off down** (25,5 s → 53,1 s) |
| Image | roses pâles et bougie dans la pénombre, pétales sur l'eau noire, pivoines blanches |
| Palette | crème `#FBF6EC` · or `#D8B47A` · noir chaud `#0A0604` |
| Typo | Playfair centré ; ligne 2 en italique or adouci, ombre portée |
| Cartes | 7 : titre « MARIELLE / 3 décembre 2026 », 5 phrases, carte finale « JOYEUX ANNIVERSAIRE / Marielle. » |

> Il y a des femmes qui n'ont pas besoin de bruit pour éclairer.
> Tu es de celles-là.
> Une année de plus, et toujours la même lumière.
> Ce que tu donnes ne se perd jamais.
> Ce soir, on éteint tout le reste.

## Film 2 · AURORE — 27,20 s

| | |
|---|---|
| Chanson | **Gbètché vivi** (12,6 s → 39,8 s) |
| Image | lin froissé en contre-jour, pivoines au ruban, pétales, fenêtre dorée |
| Palette | crème `#FBF6EC` · terracotta `#C4795C` · encre `#1E1612` |
| Typo | Playfair centré, encre sur voile clair ; ligne 2 en italique terracotta |
| Cartes | 7 : titre, 5 phrases, carte finale « BON ANNIVERSAIRE / Marielle. » |

> Certaines personnes arrivent comme le matin.
> Sans bruit. Et tout s'éclaire.
> Tu as traversé l'année avec ta douceur intacte.
> Que cette année te rende tout ce que tu offres.
> Aujourd'hui, c'est ton jour.

## Les couvertures

| Fichier | Format | Contenu |
|---|---|---|
| `COVER-MARIELLE-PETALES-1080x1920.jpg` | 9:16 | chandelle et roses, `MARIELLE` 118 px, « 3 décembre 2026 » |
| `COVER-MARIELLE-PETALES-1080x1350.jpg` | 4:5 | idem, recadré pour le fil |
| `COVER-MARIELLE-AURORE-1080x1920.jpg` | 9:16 | fenêtre dorée, même hiérarchie, encre + terracotta |
| `COVER-MARIELLE-AURORE-1080x1350.jpg` | 4:5 | idem |

Hiérarchie des couvertures : le prénom d'abord (`MARIELLE`, 118 px), la date en italique,
un filet, puis `DSKY WTBW` discret en bas — la marque ne prend jamais la place de la personne.

## Mesures

| Fichier | Durée | Son | Poids |
|---|---|---|---|
| `FILM-MARIELLE-PETALES-9x16.mp4` | 27,60 s | −14,0 LUFS | 5,6 Mo |
| `FILM-MARIELLE-AURORE-9x16.mp4` | 27,20 s | −14,0 LUFS | 6,4 Mo |

1080 × 1920, 30 fps, H.264 high, AAC 192 k, `+faststart`. Aucune personne sur les images,
typographie posée au pixel (PIL + Playfair Display / Montserrat).

## Régénérer

```bash
python3 marielle_birthday.py --stills     # planches de contrôle
python3 marielle_birthday.py --audio      # les 2 bandes
python3 marielle_birthday.py              # 2 films + 4 couvertures
```

Fonds : `assets5/` (pet-01 chandelle · pet-02 pivoines au ruban · pet-03 pétales sur l'eau ·
pet-04 lin en contre-jour).
