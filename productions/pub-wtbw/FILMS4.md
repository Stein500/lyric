# SÉRIE « FLEURS » — 4 films, une chanson chacun

Quatre films courts, tous sur la même famille d'images (fleurs, tissus, lumière de fin
d'après-midi), mais **chacun sa palette** — c'est la couleur qui change l'humeur, pas la
mise en page.

| Film | Chanson | Coupe | Durée | Palette |
|---|---|---|---|---|
| `FILM-FLEUR-ROSE` | Tu es trop belle | 00:16,6 → 00:47,0 | 30,35 s | rose poudré `#E0B0A8` |
| `FILM-FLEUR-LILAS` | Nonvi konou | 00:12,3 → 00:36,3 | 24,00 s | lilas `#C6AED6` |
| `FILM-FLEUR-IVOIRE` | Entre tes mains | 00:06,7 → 00:36,8 | 30,08 s | ivoire `#F0E7D8` |
| `FILM-FLEUR-BORDEAUX` | Dès le début | 00:16,1 → 00:41,0 | 24,90 s | bordeaux `#C25A50` |

## Le design « fleur »

- **Cadre intérieur double** (1 px, deux passes) — effet carte imprimée.
- Titre de la chanson en haut, en petites capitales espacées, plus `DSKY WTBW` juste dessous.
- Bloc de texte **centré, ancré en bas**, ligne 1 en Playfair crème, filet d'accent, ligne 2
  en italique teintée (mélange accent + crème pour rester lisible sur les fonds sombres),
  ombre portée de 2 px sur chaque ligne.
- **Signature `DSKY WTBW` + sigle en bas au centre**, dans la couleur d'accent.
- Voile sombre en dégradé sur le bas (0,40 + 0,44 × luminosité de la zone) : sur les murs
  clairs (bougainvillier) il monte, sur les fonds sombres (dahlias) il s'efface.

## Les images

8 fonds générés (aucune personne, aucun texte) dans `assets4/` :

| Fichier | Image | Utilisé par |
|---|---|---|
| `flo-01` | pivoines roses dans un vase, lin | ROSE |
| `flo-02` | roses séchées + eucalyptus sur papier | LILAS, BORDEAUX |
| `flo-03` | lilas mauve, bokeh | LILAS |
| `flo-04` | tulipes blanches sur lin ivoire | IVOIRE |
| `flo-05` | pétales sur drap froissé | ROSE, IVOIRE |
| `flo-06` | bougainvillier rose sur mur blanc | ROSE, BORDEAUX |
| `flo-07` | dahlias bordeaux, lumière latérale | BORDEAUX |
| `flo-08` | fleurs sauvages en carafe, ombres longues | LILAS, IVOIRE |

## Audio

Une seule chanson par film, extrait continu, `loudnorm` + correction mesurée pour tomber
sur **−14,0 à −14,1 LUFS** :

- ROSE −14,0 · LILAS −14,1 · IVOIRE −14,1 · BORDEAUX −14,1 LUFS.

## Régénérer

```bash
python3 films4.py --stills     # planches de contrôle
python3 films4.py --audio      # les 4 bandes
python3 films4.py              # les 4 films
python3 films4.py bordeaux     # un seul
```

Moteur partagé : `films3.py` (typographie, grain, travelling, montage audio).
