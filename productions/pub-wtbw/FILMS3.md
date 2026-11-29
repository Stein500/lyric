# TROIS FILMS · UNE SEULE CHANSON CHACUN

Trois directions artistiques franchement différentes, une seule chanson par film —
pas de montage de quatre extraits, mais **un seul morceau, coupé une fois**, choisi pour
ce qu'il dit. Les cartes apparaissent **sur les timecodes réels des paroles** (lus dans
les `.txt` au format LRC).

## 1. FORCE — « Je me relève toujours » · 30,88 s

| | |
|---|---|
| Coupe | 01:04,2 → 01:35,1 |
| Paroles | 01:07,5 « Je tombe, je me relève » → 01:31,7 « On a tenté de me briser… » |
| Image | noir & blanc, contraste dur, temps d'orage : route de latérite, pluie sur tôle, baobab nu |
| Typographie | Playfair **capitales**, ancrée en bas à gauche, filet fin, `DSKY WTBW` en bas à gauche |
| Rythme | 8 cartes, fondu 0,55 s, travelling +5,5 % |

Ce que ça dit : la chute et le redressement. Le noir et blanc n'est pas une coquetterie —
il retire la couleur pour ne laisser que la texture (la pluie, la boue, l'écorce).

## 2. SOURIRE — « Noukiko tché wê » · 31,74 s

| | |
|---|---|
| Coupe | 00:12,9 → 00:44,6 |
| Paroles | 00:16,2 « c'est mon sourire à moi » → 00:41,4 « mon sourire est à moi » |
| Image | couleur chaude assumée : citrons et oranges sur wax, théière en laiton, rideau traversé de soleil |
| Typographie | Playfair centré, ancré en bas, règle dorée, italique crème pour la seconde ligne |
| Rythme | 9 cartes — le film le plus rapide des trois |

Ce que ça dit : la joie qui ne se laisse pas voler. Le jaune des citrons fait le travail
que la typographie ne doit pas faire.

## 3. AUBE — « Le goût bon de la vie » · 23,61 s

| | |
|---|---|
| Coupe | 00:10,1 → 00:33,7 |
| Paroles | 00:13,3 « Le goût bon de la vie » → 00:29,6 « Vivi oor, je savoure chaque instant » |
| Image | photo plein cadre en haut, **bande papier crème** en bas, filet terracotta |
| Typographie | encre foncée sur papier, Playfair centré, italique terre cuite |
| Rythme | 7 cartes, le plus lent et le plus aéré |

Ce que ça dit : la carte postale. C'est le seul des trois où le texte ne se pose pas sur
la photo mais sur du papier — d'où l'impression de calme.

---

## Ce qui est commun aux trois

- **1080 × 1920, 30 fps, H.264 high, AAC 192 k, `+faststart`**, mesuré à **−14 LUFS**.
- **`DSKY WTBW` sur chaque plan** (avec le sigle) : en bas à gauche pour FORCE, centré
  pour SOURIRE, dans la bande papier pour AUBE — plus une carte finale en grand.
- Grain fin (σ 1,9) et travelling lent : la vidéo ne « bouge » jamais assez pour distraire
  de la parole.
- Aucune image de personne, aucun visage. Les 9 fonds ont été générés (modèle d'image),
  tout le texte est posé au pixel (PIL + Montserrat / Playfair Display).
- Audio : **une seule chanson par film**, extrait continu, `loudnorm` deux passes + correction
  mesurée (-1,2 / -0,6 / -0,5 dB) pour tomber sur -14,0.

## Régénérer

```bash
python3 films3.py --audio        # les 3 bandes (extrait + normalisation)
python3 films3.py --stills       # planches de contrôle dans /home/user/work/stills3
python3 films3.py                # les 3 films
python3 films3.py sourire        # un seul
```

Fichier : `films3.py` · fonds : `assets3/` (for-01…03, sou-01…03, aub-01…03).
