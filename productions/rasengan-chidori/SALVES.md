# Salves d'images — Rasengan Chidori

20 images au total (ancre comprise), livrées en 2 salves de 10.
Limite outil : 10 images par tour. **Salve A (01–10) livrée au tour 1.**
**Salve B (11–20) : au prochain tour, avec `scenes/salve-a/scene-01-ancre.jpg` en référence.**

## Charte commune (tous les prompts)

- Même homme que l'ancre : peau brune foncée, dégradé court, barbe nette, tunique fermée indigo
  broderie blanche/or, écharpe tissée. Femme quand elle apparaît : longues tresses perles d'or, tenue fermée.
- Illustration anime cinématographique, `vertical 4:5 portrait format`, spirale de vent cyan,
  foudre violette et or, lagune de Porto-Novo / savane / baobab.
- Visage **haut** dans le cadre (menton au-dessus de 35 % de la hauteur), torse bas calme et propre
  pour les paroles, coin haut-gauche simple, calme et sombre.
- `NO TEXT AT ALL, no letters, no logo, no flag, no watermark, no QR code.`

## Salve A — faite (2026-12-23)

| # | Fichier | Sujet |
|---|---|---|
| 01 | `scene-01-ancre.jpg` | Ancre : spirale cyan main droite, foudre violette main gauche, lagune orageuse |
| 02 | `scene-02-spirale.jpg` | Spirale de vent entre les paumes, rue de Porto-Novo mouillée |
| 03 | `scene-03-oiseaux.jpg` | Mille oiseaux de lumière électrique autour du poing |
| 04 | `scene-04-vent-foudre.jpg` | Vent et foudre fusionnés en sphère tourbillonnante basse |
| 05 | `scene-05-profil.jpg` | Profil déterminé, grand geste en spirale, savane au crépuscule |
| 06 | `scene-06-releve.jpg` | Il se relève après la chute, aube orageuse sur la savane |
| 07 | `scene-07-course.jpg` | Course dans la tempête, traînée de vent cyan |
| 08 | `scene-08-main.jpg` | Paume crépitante d'éclairs violets/or au premier plan bas |
| 09 | `scene-09-duo.jpg` | Elle, main sur son épaule, encouragements avant l'orage |
| 10 | `scene-10-nuit.jpg` | Éclair géant fendant la nuit noire, sphère de vent lumineuse |

Contrôle : planche `qa/CONTACT-salve-a.jpg` — personnage et tenue cohérents, visages hauts, aucun texte.

## Salve B — faite (2026-12-23, tour 2)

Générées avec l'ancre en référence image, normalisées 1536×1920. Contrôle visuel :
`qa/CONTACT-salve-b.jpg` — même héros, visages hauts, aucun texte. **20/20 images terminées.**

Prompts utilisés :

Référence pour chaque prompt : `scenes/salve-a/scene-01-ancre.jpg`
(`images=[...]`), + charte ci-dessus.

| # | Fichier cible | Prompt (sujet) |
|---|---|---|
| 11 | `scenes/salve-b/scene-11-obstacles.jpg` | Le tourbillon brise un mur de rochers, éclats en spirale, aube sur la savane |
| 12 | `scenes/salve-b/scene-12-concentre.jpg` | Concentré sur l'objectif : yeux fermés, anneaux de vent autour de la spirale devant la poitrine |
| 13 | `scenes/salve-b/scene-13-etincelles.jpg` | Chaque étincelle trace sa route : pluie d'étincelles or/violet, Voie lactée sur la savane |
| 14 | `scenes/salve-b/scene-14-esprit.jpg` | Deux forces dans un esprit : méditation, orbite cyan et orbite foudre autour de lui |
| 15 | `scenes/salve-b/scene-15-victoire.jpg` | Victoire validée : poing levé, explosion de lumière dorée, large sourire |
| 16 | `scenes/salve-b/scene-16-voix.jpg` | Le vent répond à sa voix : ondes spirales, oiseaux emportés, tête en arrière chantant |
| 17 | `scenes/salve-b/scene-17-lagune.jpg` | Debout sur la proue d'une pirogue, maisons sur pilotis, foudre lointaine |
| 18 | `scenes/salve-b/scene-18-aube.jpg` | Nouveau départ validé : aube, baobab, cercle d'or derrière lui, spirale calme en paume |
| 19 | `scenes/salve-b/scene-19-boom.jpg` | Boom final : grande explosion contrôlée cyan/violet, joie, aucun dégât |
| 20 | `scenes/salve-b/scene-20-horizon.jpg` | Final : de dos face à l'horizon infini, vent et foudre dans les mains ouvertes, aube immense |

Après génération : normaliser en 4:5 exact (1536×1920, même procédure que la salve A),
planche-contact `qa/CONTACT-salve-b.jpg`, contrôle visage haut / aucun texte, boîtes `visages.json` 11–20.
