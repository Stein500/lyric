# Salves d'images — Rasengan Chidori (v2 Naruto / Sasuke / Kakashi)

Changement de direction au tour 3, **demande explicite de l'artiste** : « utiliser de vraies
images générées de Naruto et Sasuke en action, Kakashi, les utilisateurs du Rasengan et du Chidori ».
La v1 (héros fictif béninois, 20 images) est archivée dans `archive-v1-fictif/` et **n'est pas livrée**.

20 images au total, 2 salves de 10. **Salve A v2 (01–10) livrée au tour 3.**
**Salve B v2 : 9/10 livrées au tour 4** — scène 13 en échec transitoire puis limite de 10 images/tour atteinte au réessai : **scène 13 en premier au prochain tour**.

## Charte commune v2

- 3 ancres : Naruto (cheveux blonds en pics, marques de moustaches, veste orange/noir, Rasengan bleu),
  Sasuke (cheveux noirs, tenue claire col montant, Chidori violet), Kakashi (cheveux argentés, masque,
  bandeau incliné, veste kaki, lame de foudre).
- Visage **haut** (menton < 35–40 %), énergie (sphère/foudre) **basse**, coin haut-gauche calme.
- `NO TEXT AT ALL, no letters, no logo, no clan symbol, no flag, no watermark, no QR code.`
- `plans.json` inchangé (numéros de scènes) ; les sujets sont remappés dans `scene_plan.json`.

## Salve A v2 — faite (2026-12-23)

| # | Fichier | Sujet |
|---|---|---|
| 01 | `scene-01-naruto-ancre.jpg` | Ancre Naruto, Rasengan bas, roc des Hokage au crépuscule |
| 02 | `scene-02-sasuke-ancre.jpg` | Ancre Sasuke, Chidori bas, vallée des statues sous l'orage |
| 03 | `scene-03-kakashi-ancre.jpg` | Ancre Kakashi, foudre en paume basse, toits au coucher du soleil |
| 04 | `scene-04-duel.jpg` | Duel : Rasengan contre Chidori, choc central bas |
| 05 | `scene-05-naruto-spirale.jpg` | Naruto façonne le Rasengan, forêt dorée |
| 06 | `scene-06-sasuke-chidori.jpg` | Frappe Chidori de Sasuke, oiseaux de foudre |
| 07 | `scene-07-kakashi-maitre.jpg` | Kakashi guide la main de Naruto (têtes plus basses : paroles sous les mentons) |
| 08 | `scene-08-naruto-course.jpg` | Course dans le village, traînée de vent |
| 09 | `scene-09-sasuke-orage.jpg` | Sasuke dans l'orage, éclair géant |
| 10 | `scene-10-kakashi-nuit.jpg` | Kakashi accroupi sur un toit, lame de foudre, lune |

Contrôle : `qa/CONTACT-salve-a-v2-naruto.jpg` — les 3 personnages reconnaissables et cohérents, aucun texte.

Références par scène : 01 Naruto, 02 Sasuke, 03 Kakashi, 04 Naruto+Sasuke, 05 Naruto,
06 Sasuke, 07 Kakashi+Naruto, 08 Naruto, 09 Sasuke, 10 Kakashi.

## Salve B v2 — 9/10 faites (tour 4), scène 13 restante

Contrôle visuel : `qa/CONTACT-salve-b-v2-naruto.jpg` et `qa/CONTACT-19-scenes-v2.jpg` —
Naruto/Sasuke/Kakashi cohérents, aucun texte. Scène 20 : trio de dos petit, paysage dominant (fond de carte finale).

| # | Fichier cible | Référence | Sujet |
|---|---|---|---|
| 11 | `scene-11-naruto-rochers.jpg` | Naruto | Le tourbillon du Rasengan brise un mur de rochers |
| 12 | `scene-12-sasuke-concentre.jpg` | Sasuke | Concentré, anneaux de foudre autour du Chidori, yeux fermés |
| 13 | `scene-13-naruto-etincelles.jpg` | Naruto | Chaque étincelle trace sa route, Voie lactée |
| 14 | `scene-14-kakashi-equilibre.jpg` | Kakashi (+Naruto+Sasuke) | Kakashi équilibre Rasengan et Chidori entre ses deux élèves |
| 15 | `scene-15-naruto-victoire.jpg` | Naruto | Victoire validée, poing levé, coucher de soleil sur le village |
| 16 | `scene-16-sasuke-voix.jpg` | Sasuke | La foudre répond à sa voix, cri vers l'orage |
| 17 | `scene-17-kakashi-toits.jpg` | Kakashi | Debout sur les toits à l'aube, village calme |
| 18 | `scene-18-naruto-aube.jpg` | Naruto | Nouveau départ validé, aube, roc des Hokage |
| 19 | `scene-19-final-boom.jpg` | Naruto+Sasuke | Boom final : Rasengan contre Chidori, explosion contrôlée |
| 20 | `scene-20-trio-horizon.jpg` | les 3 ancres | Final : trio de dos face à l'horizon, Rasengan à gauche, Chidori à droite |

Scène 13 restante : prompt prêt ci-dessus (référence Naruto) — à générer en premier au prochain tour,
puis normaliser 1536×1920, planche-contact, boîte `visages.json` « 13 ».

## Salve C — tour 5 (10 images demandées par l'artiste)

1. **Scène 13 livrée** (`scenes/salve-b/scene-13-naruto-etincelles.jpg`) : Naruto regardant la
   Voie lactée, traînée d'étincelles en spirale. Point faible signalé : visage au milieu du cadre
   (menton ~58 %), pas haut — les paroles seront placées sous le menton par le moteur.
2. **6 covers 100 % générées dans l'image** (`covers/`, normalisées 1080×1350 / 1080×1080) :
   verticale duel, verticale trio, verticale Sasuke, carrée duel, carrée Naruto, carrée duel-mains.
   Lettrage vérifié en zoom : « Rasengan Chidori », « Vent et Foudre », « WTBW » — **conforme sur les 6**.
3. **3 scènes alternatives** (`scenes/salve-c/`, hors `plans.json` par défaut, au choix) :
   21 = alt-07 maître (têtes plus hautes), 22 = alt-19 duel (visages grands en haut),
   23 = alt-20 trio proche (de dos, gros plan ; le symbole au dos de Kakashi est celui du costume).

**Total v2 : 20/20 scènes + 3 alternatives + 6 covers.**
