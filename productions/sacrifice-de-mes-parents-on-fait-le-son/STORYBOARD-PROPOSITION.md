# STORYBOARD DE PROPOSITION — « SACRIFICE DE MES PARENTS... ON FAIT LE SON »

> **STATUT : PROPOSÉ — NON VALIDÉ.** Aucune image finale n'est générée. Aucune parole n'est inventée : les cases
> portent `[vers exact à fournir]` jusqu'à réception du fichier de paroles horodaté. Règle v8.4 §4.4
> (`PROMPT_UNIVERSEL_v8.4.md`), la production reste **100 % Manga / Anime** tant que l'artiste n'a pas choisi.
>
> **Titre exact (à confirmer) :** SACRIFICE DE MES PARENTS... ON FAIT LE SON
> **Artiste à l'écran (à confirmer) :** DSKY · **Badge 3 temps :** `DSKY` → `WTBW` → `<TITRE EXACT>` dans la
> médaille ensō (§10.1)
> **Format :** 5.5:7 natif 1100 × 1400 — **9:16 banni à vie** ; clip = teaser
> **Paroles :** défilantes animées, Caveat 700 ×2, halo solide, sous le menton (`x 180 → 920`, `y 520 → 1140`)
> **Palette proposée :** encre noire `#050608`, gris d'encre, blanc cassé, **un seul accent ambre `#E8A33D`
> qui apparaît progressivement**
> **Répartition des 3 couplets :** `vers [début → fin]` à renseigner depuis `verses_map.json`
> **Interprétation dramaturgique :** déduite du titre seul, à confirmer ou corriger à l'écoute du morceau.

---

## Direction alternative proposée : « ENCRE & AMBRE PROGRESSIF »

Toujours du **Manga / Anime cel-shaded au trait d'encre** et un personnage unique cohérent, mais trois écarts
délibérés par rapport au **noir & blanc strict** par défaut (v8.4 §4.3) :

| Écart | Par défaut (v8.4) | Proposition | Raison liée aux paroles |
|---|---|---|---|
| **Couleur** | strictement monochrome | 1 accent ambre unique, absent en Couplet 1, discret en Couplet 2, lumineux en Couplet 3 | traduit visuellement le passage du sacrifice silencieux à la lumière du « son » sans rompre l'identité manga |
| **Matière de case** | aplats propres uniformes | trames de papier/journal et craie sur mur en incrustation légère | évoque le travail quotidien des parents (mains, atelier, feuilles, murs) |
| **Découpage** | 1 case = 1 plan stable | cases divisées / sans bordure au moment où le son monte | rend le « on fait le son » physique sans effet agressif ni texte couvert |

---

## COUPLET 1 — Le sacrifice silencieux *(vers [ … → … ])*

| N° | Vers | Action / dramaturgie | Cadrage | Ambiance & lumière | Traitement visuel proposé (écart vs défaut) | Paroles | Pop | Transition |
|---|---|---|---|---|---|---|---|---|
| **C1-01** | `[vers exact à fournir]` | Mains d'un parent qui préparent, referment un cartable avant l'aube ; gestes répétés, sans visage encore | Plan serré sur les mains, visage hors champ | Nuit, lampe basse, ombres d'encre dures | Trame de papier journal très fine sur la table ; **aucun ambre** (monochrome total) | sous le menton, `x 180 → 920`, `y 520 → 1140` | aucun | coupe franche |
| **C1-02** | `[vers exact à fournir]` | Le même parent vu de dos, épaules voûtées, devant une fenêtre encore noire | Plan moyen, dos à 3/4, visage hors champ ou très haut | Contre-jour froid, blancs nets, décors atténués | Trait d'encre plus épais sur la silhouette, fond en halftone serré | sous le menton | créneau B si sans parole | coupe franche |
| **C1-03** | `[vers exact à fournir]` | Détail : chaussures usées, manteau raccommodé, une enveloppe posée ; le coût concret du sacrifice | Insert serré, composition calme | Gris d'encre, un seul reflet blanc | Texture craie sur mur en arrière-plan léger ; **aucun ambre** | sous le menton | aucun | coupe franche |
| **C1-04** | `[vers exact à fournir]` | L'enfant (personnage principal) observant la scène depuis l'encadrement de la porte, sans un mot | Plan moyen, regard hors champ vers le parent, visage haut | Pénombre, visage dégagé et lumineux | Case à bordure fine, espace vide volontaire sous le regard pour les paroles | sous le menton | créneau A si visage et médaille libres | fondu court si paroles lisibles |

**Pourquoi ce traitement sert mieux ce couplet :** le monochrome intégral et les mains avant le visage
donnent au sacrifice une présence muette ; la trame papier et la craie ancrent la scène dans le quotidien
matériel plutôt que dans une abstraction héroïque. Aucune couleur chaude n'apparaît encore : la lumière doit
mériter d'être gagnée.

---

## COUPLET 2 — Le poids transmis, la nuit qui comprend *(vers [ … → … ])*

| N° | Vers | Action / dramaturgie | Cadrage | Ambiance & lumière | Traitement visuel proposé (écart vs défaut) | Paroles | Pop | Transition |
|---|---|---|---|---|---|---|---|---|
| **C2-01** | `[vers exact à fournir]` | Le personnage, plus grand, marche sous une pluie fine en serrant contre lui ce que les parents lui ont laissé | Plan taille, profil, mouvement d'épaules | Nuit humide, reflets d'encre, décors brumeux | **Premier filet ambre** minuscule sur un réverbère, pas encore sur le personnage | sous le menton | aucun | coupe franche |
| **C2-02** | `[vers exact à fournir]` | Flash de mémoire en case insérée : le parent à l'œuvre, le geste répété, puis retour au présent | Case divisée 2 panneaux (souvenir / présent) | Même nuit, contraste plus dur | Découpage en 2 cases (écart de mise en page) avec trame différente pour le souvenir | paroles sur le panneau présent uniquement | aucun | coupe franche |
| **C2-03** | `[vers exact à fournir]` | Le personnage s'arrête, lève les yeux ; la fatigue se lit sur le visage, la détermination aussi | Gros plan, visage haut dégagé, regard caméra | Ombre portée nette, premier halo ambre sur la pommette | Ambre appliqué **uniquement** comme rim light, jamais sur le lettrage | sous le menton | créneau A **uniquement si** `bbox(pop) ∩ (visage ∪ médaille ∪ paroles) = 0` | coupe franche |
| **C2-04** | `[vers exact à fournir]` | Il serre le poing / pose la main sur l'enceinte ou le micro : le basculement vers le son | Plan serré main + objet, puis ouverture | Lueur ambre qui grandit dans le cadre | Trame qui se dissout progressivement vers l'aplat propre | sous le menton | créneau B si sans parole | coupe sur le premier battement |

**Pourquoi ce traitement sert mieux ce couplet :** c'est le couplet de la prise de conscience. L'ambre
n'apparaît d'abord que dans le décor, puis effleure le visage : la chaleur des parents devient une force
transmise, sans jamais basculer dans le spectaculaire. La case divisée rend le va-et-vient mémoire / présent
que les paroles portent probablement — à ajuster à leur sens exact une fois fournies.

---

## COUPLET 3 — « On fait le son » : l'aube et la voix *(vers [ … → … ])*

| N° | Vers | Action / dramaturgie | Cadrage | Ambiance & lumière | Traitement visuel proposé (écart vs défaut) | Paroles | Pop | Transition |
|---|---|---|---|---|---|---|---|---|
| **C3-01** | `[vers exact à fournir]` | Le personnage se tient debout, lumière qui monte derrière lui ; les parents en silhouette à distance, présents sans occuper le cadre | Plan large, personnage unique au premier plan, visage haut | Aube, ambre franc + blancs nets, ombres longues | Case sans bordure (écart de découpage) pour ouvrir l'espace au son | sous le menton | aucun pendant le vers | coupe franche |
| **C3-02** | `[vers exact à fournir]` | Ondes sonores dessinées à l'encre qui traversent la ville endormie, du quartier jusqu'à l'horizon | Travelling lent ≤ 4 % (zoom 5.5:7), détails vivants | Ambre + bleed lumineux, décors encore atténués | Traits d'encre concentriques façon manga, hors visage et hors texte | sous le menton | aucun | coupe franche |
| **C3-03** | `[vers exact à fournir]` | Gros plan du visage qui chante / hurle son refrain, expression libre, regard décidé | Gros plan, visage haut dégagé, hors médaille | Aube pleine, rim light ambre, contraste net | Aplat propre, trame totalement retirée ; intensité du trait d'encre | sous le menton | créneau A **uniquement si** visage, médaille et badge libres | coupe franche |
| **C3-04** | `[vers exact à fournir]` | Les deux mains — celles qui ont sacrifié et celle qui fait le son — se rejoignent dans un dernier plan lumineux | Insert serré, composition symétrique | Lumière d'aube, ambre dominant, blanc pur | Case sans bordure, dernier fondu vers la carte `MERCI · WTBW` | sous le menton | **créneau C** uniquement en fenêtre sans parole confirmée | fondu vers outro |

**Pourquoi ce traitement sert mieux ce couplet :** ici le titre se résout. Le passage du gris à l'ambre,
la disparition de la trame et l'ouverture des bords de case traduisent « on fait le son » comme une
libération maîtrisée, tout en gardant la rigueur manga/anime et la lisibilité absolue des paroles.

---

## Décision à prendre par l'artiste (v8.4 §4.4)

| Option | Effet | Prochaine action |
|---|---|---|
| **A. Manga / Anime confirmé (noir & blanc strict)** | Ce storyboard reste une proposition non retenue | Ancre Manga / Anime N&B 5.5:7 à générer puis valider |
| **B. Storyboard adopté pour tout le morceau** | « Encre & Ambre Progressif » devient la charte du clip | Nouvelle ancre 5.5:7 à valider dans ce traitement, puis salves |
| **C. Storyboard adopté pour un couplet précis** | Alternance **par couplet uniquement** (jamais par vers sans accord) | Charte et ancre déclarées pour chaque couplet ; mêmes contrôles |

**Rappel :** tant qu'aucune option n'est validée, **aucune image finale** n'est générée hors Manga / Anime,
aucun livrable n'est produit en 9:16 (banni à vie), et les 3 couplets restent à caler sur les vers réels.
