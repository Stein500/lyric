# MARIELLE · 3 DÉCEMBRE 2026 — série « calme & couleur »

**10 visuels passe-partout · 1 film 9:16 de 23,2 s · 1 couverture.**
Aucune photo d'elle n'existe dans ce dossier : les fonds sont des natures mortes et des
paysages photographiques (aucune personne, aucun visage, aucun texte généré), et toute la
typographie est posée par le moteur (PIL) — jamais par un modèle d'image.

---

## 1. Palette

| Rôle | Hex |
|---|---|
| Encre | `#FBF6EC` (crème) |
| Accent | `#C4795C` (terracotta) |
| Ombre chaude | `#1F1813` |
| Ambiance photo | crème, sable, rose poudré, sauge, bleu poussière — **couleur, jamais saturée** |

Traitement : voile dégradé chaud sur le bas (0,66), vignettage (0,34), grain fin (σ 0,007),
texte ombré en douceur pour rester lisible sur les zones claires.

## 2. Les 10 visuels (1080 × 1350)

| # | Fichier | Image | Ligne 1 (Playfair) | Ligne 2 (italique) | Kicker |
|---|---|---|---|---|---|
| 01 | `MARIELLE-01-1080x1350.jpg` | lit de lin, matin | LE CALME AUSSI | est un cadeau. | MARIELLE · POUR TOI |
| 02 | `MARIELLE-02-1080x1350.jpg` | tasse, fenêtre | PRENDRE LE TEMPS. | Le matin t'appartient. | 3 DÉCEMBRE |
| 03 | `MARIELLE-03-1080x1350.jpg` | champ doré | RIEN À PROUVER. | Juste respirer. | MARIELLE |
| 04 | `MARIELLE-04-1080x1350.jpg` | pivoines | TU ES DE CES PERSONNES | qui rassurent. | POUR CELLE QUI ÉCOUTE |
| 05 | `MARIELLE-05-1080x1350.jpg` | chemin d'oliviers | LE CHEMIN EST LONG. | Marche à ton rythme. | MARIELLE |
| 06 | `MARIELLE-06-1080x1350.jpg` | citronnier | IL Y A DES JOURS | qui sourient tout seuls. | 3 DÉCEMBRE |
| 07 | `MARIELLE-07-1080x1350.jpg` | livre, fleurs séchées | CE QUI RESTE | quand on ferme les yeux. | MARIELLE |
| 08 | `MARIELLE-08-1080x1350.jpg` | pluie, vitre | LA PLUIE N'A JAMAIS | annulé le printemps. | MARIELLE |
| 09 | `MARIELLE-09-1080x1350.jpg` | mer au crépuscule | LE MONDE EST GRAND. | Tu y as ta place. | 3 DÉCEMBRE 2026 |
| 10 | `MARIELLE-10-1080x1350.jpg` | gâteau, bougie | 3 DÉCEMBRE 2026 | Joyeux anniversaire, Marielle. | WTBW |

## 3. Le film (`FILM-MARIELLE-9x16.mp4`)

1080 × 1920 · 30 fps · **23,20 s** · H.264 + AAC 192 k · **−14,2 LUFS**, crête **−1,4 dBFS**.
6 cartes de 3,87 s, fondu enchaîné 0,55 s, travelling lent (aucun zoom brusque), grain σ 0,006.

| # | Visuel | Texte |
|---|---|---|
| 1 | mer | POUR TOI, MARIELLE / *3 décembre* |
| 2 | pivoines | TU ES DE CES PERSONNES / *qui rassurent.* |
| 3 | champ | RIEN À PROUVER. / *Juste respirer.* |
| 4 | citronnier | IL Y A DES JOURS / *qui sourient tout seuls.* |
| 5 | oliviers | LE CHEMIN EST LONG. / *Marche à ton rythme.* |
| 6 | gâteau | JOYEUX ANNIVERSAIRE, / *Marielle.* — WTBW · 3 DÉCEMBRE 2026 |

## 4. La musique (audio de l'artiste uniquement, aucun son généré)

Montage de 4 extraits, 6,2 s chacun, fondu 0,6 s, normalisé −14 LUFS :

| # | Morceau | Départ | Pourquoi celui-là |
|---|---|---|---|
| 1 | **Calm in off down** | 0:12,0 | le calme, littéralement dans le titre |
| 2 | **Noukiko tché wê** | 0:06,8 | le sourire — « ton sourire » |
| 3 | **Le goût bon de la vie** | 0:09,9 | la joie simple, sans excès |
| 4 | **Ayon dèkpè** | 0:20,0 | la chaleur pour finir |

## 5. Couverture (`COVER-MARIELLE-1080x1920.jpg`)

Le gâteau et sa bougie, la date en Playfair, la phrase en italique, la signature **WTBW** discrète.
Sert de miniature WhatsApp / TikTok / statut.

## 6. Captions

**Statut WhatsApp (le plus probable)**
> 3 décembre. Joyeux anniversaire Marielle. 🕯️ Un an de plus, une paix de plus.

**Instagram / Facebook**
> Il y a des personnes qui rassurent sans rien dire. Aujourd'hui, c'est ton jour, Marielle.
> 🕯️ 3 décembre 2026 — WTBW

**TikTok (si elle veut le poster elle-même)**
> POV : quelqu'un t'offre une chanson pour ton anniversaire. 3 décembre. 🕯️

**Hashtags** (5 à 8, jamais sur WhatsApp)
`#joyeuxanniversaire #3decembre #WTBW #Marielle #Cotonou #Benin #calme #passepartout`

## 7. Usage

- les 10 visuels se publient **en carrousel** (une histoire par jour jusqu'au 3 décembre) ;
- le film se poste **le jour même**, ou s'envoie en privé — c'est prévu pour ça ;
- la couverture va en miniature si le film est mis sur TikTok ou YouTube.

## 8. Télécharger (Termux, reprenable)

```bash
pkg install -y curl
curl -L -C - --retry 10 -o get-marielle.sh \
  https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/marielle-3-decembre/get-marielle.sh
sh get-marielle.sh
```
`-C -` reprend où le téléchargement s'est arrêté ; chaque fichier est vérifié par sa taille.
Les 12 commandes individuelles sont dans `livrables/COMMANDES-TERMUX.txt`.

## 9. Régénérer

```bash
python3 build_bed.py --marielle     # → cache/bed_marielle.m4a (23,3 s)
python3 marielle.py --stills        # contrôle visuel des 6 cartes du film
python3 marielle.py                 # 10 visuels + couverture + film
```
