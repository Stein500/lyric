# PROMPT UNIVERSEL DE PRODUCTION LYRICS — v8.4
## « CRÉDIT TECHNIQUE INTERDIT · 5.5:7 NATIF À VIE · TEASER = CLIP · BADGE 3 TEMPS · POPS SANS CHEVAUCHEMENT · MANGA / ANIME + STORYBOARD »

**Document autonome.** Ce prompt définit une méthode de création pour n'importe quelle chanson ;
aucun ancien prompt, fichier de production ou résultat antérieur n'est nécessaire pour le comprendre.
Les chiffres sont des consignes ou des objectifs, **pas des mesures prétendument obtenues**.

---

## RÉSUMÉ DES LIVRABLES (v8.4)

| Livrable | Format | Obligatoire |
|---|---|---|
| **Clip 5.5:7** | 1100 × 1400, 30 i/s (11:14 exact) | **oui** (natif, rien de rogné, format unique) |
| **Teaser** | **1100 × 1400 = exactement la résolution du clip**, 10,00 s = 300 i | **oui** |
| **Covers** | verticale 1100 × 1400 (5.5:7) + carrée 1080 × 1080 | **oui** (≥ 2, 100 % IA) |
| **MP3 320 kb/s** | — | **non** (option `MP3_DELIVERY`) |
| GIF du refrain, making-of, version alternative, cover animée | — | **non** (options, §14) |

Scènes générées en **5.5:7 natif 1540 × 1960** (11:14 exact, ancre comprise), **style Manga / Anime**.
**Aucun crédit technique, nulle part. Le 9:16 est banni à vie.**

---

## 0 — CE QUI CHANGE

### 0.1 Depuis la v8.3 — cinq décisions de l'artiste (2026-12-31)

La v8.3 reste la base technique (crédit interdit, 5.5:7 natif, paroles ×2, halo solide, médaille ensō,
traduction à l'écran, réutilisation du dépôt GitHub). Cinq changements s'appliquent partout :

1. **9:16 BANNI À VIE** : plus aucun clip, teaser, GIF, carte ou recadrage en 9:16, aucune exception
   « pour TikTok ». Le **5.5:7 natif 1100 × 1400** devient le format unique du clip **et** du teaser
   (§4.2, §5, §11). Le teaser reprend **exactement** la résolution, la cadence et les zones sûres du clip.
2. **Badge à 3 temps** : `DSKY` → `WTBW` → `<TITRE EXACT DE LA CHANSON>`, un terme à la fois en rotation
   lente avec fondu croisé, **dans la médaille ensō** et avec le même peintre que les paroles (§10.1).
   Remplace définitivement l'alternance `<ARTISTE> ↔ WTBW` / `WTBW ↔ <TITRE>` de la v8.3 dès que
   `DSKY` est confirmé (sinon repli `WTBW` ↔ `<TITRE>`, jamais de nom inventé).
3. **Pops clochette / like / commenter : zéro chevauchement sur les paroles** (§6.3, §6.4, §10.3) :
   créneaux réservés hors bande de paroles, ordre d'empilement garanti, test de collision par frame,
   **aucun pop derrière les paroles**, décalage ou report si nécessaire, audit chiffré sur le MP4 rendu.
4. **Images toujours en style Manga / Anime** (§4.3) : scènes, ancre et covers. Seule exception :
   proposer une autre direction visuelle mieux adaptée aux paroles, **pensée pour les 3 couplets du
   morceau**, soumise sous forme de **Storyboard de proposition** avant toute image finale (§4.4).
5. **Conservés de la v8.3** : dépôt GitHub cherché en premier (§15), cercle de progression circulaire
   obligatoire (§10.2), règle absolue du crédit technique interdit (§3).

### 0.2 Depuis la v8.2 — le 5.5:7 remplace le 4:5

**Demande explicite de l'artiste (production « Rasengan Chidori », 2026-12-23) : le format natif
passe de 4:5 à 5.5:7.** Ce changement est intégré partout dans la présente version :

1. **Scènes** générées puis normalisées en **11:14 exact (5.5:7)**, résolution de travail
   **1540 × 1960** (§4.1) ; les prompts portent `vertical 11:14 portrait format (5.5:7)`.
2. **Format de livraison : 5.5:7 — 1100 × 1400** au lieu du 4:5 1080 × 1350 (§5). Le 4:5 n'est
   plus produit, ni en clip, ni en teaser.
3. **Cover verticale alignée sur le format natif : 1100 × 1400** (§9) ; la carrée reste 1080 × 1080.
4. **Zones sûres recalculées pour 1100 × 1400** (§6) : rien sous `y = 1300`, bande des paroles
   nominale `y = 520 → 1140`, toujours sous le menton (§6.2).
5. Le recadrage 9:16 de la v8.3 est **supprimé** : le 9:16 étant banni à vie, il n'y a plus de seconde
   géométrie à calculer ni à contrôler (§4.2, §5).

### 0.3 Depuis la v8.0 (production « Wanyiyi »)

1. **Traduction à l'écran** (§7.5) : chaque vers en langue étrangère porte sa traduction, dans le même halo.
2. **Progression circulaire** (§10.2) : un cercle tracé au pinceau remplace le filet droit, badge au centre.
3. **Paroles encore plus grosses** (§7.1) : la plus grande taille qui tient, de 176 à 48 px, largeur
   **re-mesurée sur les lettres réelles** et toujours ≤ 740 px.
4. **Texte placé sous le menton** (§6.2) : zones de visage relevées pour chaque scène, puis position calculée.
5. **Des contrôles qui peuvent échouer** (§12.3) : relecture OCR de chaque vers dans le clip rendu, images
   des crédits parlés et de l'intro, angle réel du cercle, son comparé au maître.
6. **Encodage en une seule passe** (§12.1) : ne pas recompresser un clip déjà compressé.

### 0.4 Depuis la v7.7

1. **Paroles ×2.** « des paroles **deux fois plus grosses** que la moyenne, stylées ». Base **132 px**
   au lieu de 66 px (`SIZE_GAIN = 2.0`), échelle `132 → 116 → 100 → 86 → 74 → 64 → 56 → 48 px`,
   **5 lignes maximum**, largeur mesurée ≤ 740 px, police **Caveat 700**.
2. **Halo solide.** Dilatation + flou large + seuil dur, appliqués sur la **boîte englobante des glyphes**.
3. **Encre décidée sur les extrémités du fond.** Luminance mesurée **sous les glyphes réels** aux
   percentiles 10 et 90 ; sélection par `min(s_P10, s_P90)`, consignée par vers.
4. **Badge animé, même habillage que les paroles** (§10.1).
5. **MP3 devenu option** (`MP3_DELIVERY`) ; **teaser conservé**, désormais à la résolution du clip (§11).
6. **La règle absolue ne bouge pas : un crédit technique ne sort JAMAIS** (écran, tags, octets, noms
   de fichiers). Elle prime sur toute envie de « rendre hommage ».

---

## 1 — DEUX QUESTIONS UNIQUEMENT AVANT DE GÉNÉRER

Vérifier d'abord les fichiers et indications déjà disponibles — **dans le dépôt GitHub du projet
(§15 : moteur, scripts, polices, prompts versionnés, productions antérieures), puis dans les
sources du morceau**. Poser en un seul message, **uniquement si l'information manque encore** :

1. **Combien d'images de scènes veux-tu générer pour le clip ?** (ancre comprise ; les covers ne
   comptent pas). Si l'artiste répond « 20 en deux salves », c'est **20 images, livrées en 2 salves
   de 10**, quelles que soient les limites techniques de l'outil : si l'outil plafonne à 10 images
   par tour, on s'arrête et on annonce « salve A livrée, salve B au prochain tour », on ne livre
   jamais 9 sur 10 en silence.
2. **Quel style visuel veux-tu ?** (palette, univers, personnage, ou carte blanche). **Par défaut :
   Manga / Anime (§4.3).** Si l'artiste veut envisager une autre direction mieux adaptée aux paroles,
   la présenter en **storyboard sur les 3 couplets** (§4.4), jamais en images finales directes.

Ne poser aucune autre question avant la génération. Ensuite, créer et avancer sans attendre
d'approbation supplémentaire.

**Choix fixés par défaut :** paroles défilantes animées et lisibles, **grosses (×2)** ; animations
variées ; barre de progression circulaire (médaille ensō, badge au centre, §10.2) ; **badge animé à
3 temps `DSKY` → `WTBW` → `<TITRE EXACT>`** (§10.1) ; vagues et étincelles ; transitions dynamiques ;
clochette visuelle courte sans bruitage ; stickers WTBW et pops sans chevauchement ; carte finale ;
**un seul clip complet en 5.5:7 (1100 × 1400, 9:16 banni)** ; **un teaser de 10 s à la même
résolution 1100 × 1400** ; **au moins deux covers**. Les images peuvent être réutilisées.
**Le MP3 n'est pas un livrable obligatoire.**

---

## 2 — HIÉRARCHIE DES DÉCISIONS

1. Demande explicite actuelle de l'artiste.
2. Sources et choix fournis pour ce morceau.
3. Choix par défaut de la section 1.
4. Le présent document.

**Priorités :** exactitude des mots et du sens > contenu musical du maître > lisibilité et visage
dégagé > **visibilité des pops sans chevauchement des paroles** > synchronisation > esthétique >
ornements.

Distinguer **proposé / généré / validé / rendu / contrôlé / livré**. Ne jamais inventer un fichier,
une mesure, une validation, un push ou un SHA.

---

## 3 — RÈGLE ABSOLUE : AUCUN CRÉDIT TECHNIQUE À L'ÉCRAN

> **Un nom de beatmaker, de producteur, d'ingénieur du son, de studio, de plateforme ou de
> distributeur ne doit jamais apparaître dans un livrable.** Ni à l'écran, ni dans les métadonnées,
> ni dans un nom de fichier. Cette règle prime sur toute envie de « rendre hommage » ou de
> « créditer correctement ».

### 3.1 Les cinq endroits à contrôler

| Endroit | Ce qu'on vérifie | Comment |
|---|---|---|
| **Texte à l'écran** | aucun vers, badge, sticker, carte finale, générique | inspection des frames + liste des textes autorisés |
| **Métadonnées conteneur** | `encoder`, `handler_name`, `comment`, `title`, `artist`, `album` | `ffmpeg -i` et lecture brute |
| **Tags audio** | ID3 `TIT2`, `TPE1`, `TALB`, `TCOM`, `TSSE`, `COMM`, `APIC` | `mutagen` |
| **Octets bruts** | chaînes résiduelles du muxer, texte EXIF du JPEG | recherche binaire insensible à la casse |
| **Nom du fichier livré** | `clip-*`, `teaser-*`, `cover-*` | liste blanche de noms |

### 3.2 Le piège n° 1 : le premier « vers »

Beaucoup de LRC commencent par un crédit dit en intro (« <nom> beat wê », « <nom> on the beat »).
**Ce n'est pas une parole chantée : c'est un crédit.** On ne l'affiche donc jamais.

- On le conserve dans `verses_map.json` avec `disponible: true` mais `texte_affiche: null` et
  `masque: "credit_technique"` — la donnée reste exacte, l'écran reste propre.
- Le filtre est appliqué **au rendu**, pas seulement à l'écriture de la carte : un filtre dans la
  documentation que le rendu ignore ne protège de rien.
- Après rendu, on vérifie sur des frames du début **qu'aucun texte n'apparaît** pendant ce passage.

### 3.3 Le piège n° 2 : hériter du nom du maître

Le nom du fichier source peut contenir le crédit. On ne le recopie **nulle part** :

- pas dans le nom du MP3 livré ;
- pas dans un tag `TCOMM` ou `TIT2` ;
- pas dans la documentation de production (script qui retrouve la source par **motif**,
  `Wadjaya - Gbètéché Vivi*`, et non par son nom complet) ;
- pas dans un chemin de dossier livré.

### 3.4 Vérification obligatoire, chiffrée et publiée

Écrire un script qui, pour chaque livrable :

1. lit **tous les octets** et compte les occurrences (insensible à la casse) ;
2. lit les **métadonnées** conteneur et les **tags** ;
3. vérifie le **nom du fichier** ;
4. écrit un rapport JSON et **sort en code 1** si une occurrence existe.

Tester à l'envers **chaque** mot interdit, pas seulement le premier.

Le script doit être **testé à l'envers** : on lui donne un mot réellement présent dans les fichiers
(par exemple le nom de l'artiste) et on vérifie qu'il trouve quelque chose. Un détecteur qui ne
détecte rien ne prouve rien. On publie les deux résultats : le mot interdit (0 occurrence) et le
test de contrôle (n occurrences trouvées).

### 3.5 Si le mot apparaît quand même

On **régénère** le livrable concerné après correction de la source du problème (texte, tag, nom).
On ne « masque » pas une frame fautive, on ne rogne pas, on ne corrige pas une image à la main.
Et on le dit : « la version précédente contenait X, elle est remplacée par Y ».

---

## 4 — RÉGLAGES 5.5:7 NATIFS (11:14) ET STYLE

### 4.1 Génération des scènes

- **Toutes les scènes sont générées en 5.5:7**, ratio **11:14 ≈ 0,7857**, résolution de travail
  **1540 × 1960** (ou 924 × 1176 / 1100 × 1400 selon l'outil : le ratio doit être exactement 11:14).
  Si l'outil sort un ratio proche (ex. ~0,80), on recadre au centre en 11:14 exact avant tout rendu,
  jamais on n'étire.
- **Jamais « 9:16 » ni « portrait plein écran » dans un prompt de scène : 9:16 banni à vie.**
- Les prompts contiennent explicitement : `vertical 11:14 portrait format (5.5:7)`.
- L'ancre est générée dans le même format et le même style, sinon le contrôle de cohérence porte sur
  une autre géométrie que les scènes.
- Les **scènes** portent `NO TEXT AT ALL` (le texte vient du moteur, §7) ; seules les **covers** demanda
  explicitement leur lettrage à l'IA (§9).

### 4.2 Un seul format de rendu : 5.5:7, rien de rogné

- Le **5.5:7 (11:14) est le format « tout visible »** : la scène générée est rendue **telle quelle**,
  sans recadrage, sans panoramique ; au plus un **zoom lent ≤ 4 %** pour garder le mouvement (§8).
- **Le 9:16 est banni définitivement** : aucun second clip, aucun teaser 9:16, aucun GIF 9:16, aucune
  fenêtre de recadrage, aucune référence « plein écran plateforme ». Le **4:5 et le 3:4 ne sont pas
  davantage produits**.
- **Conséquence :** une seule géométrie à cadrer, à contrôler et à livrer pour le clip **et** le
  teaser (§6, §11, §12). Consigner dans la fiche que le 9:16 est exclu.

### 4.3 Style Manga / Anime par défaut (obligatoire)

**Toutes les images de production — scènes, ancre, teaser, covers, cartes — sont en style Manga / Anime.**
Aucune image photoréaliste, cinématique réelle, 3D, pop-art, aquarelle ou autre esthétique n'est générée
pour le clip sans validation préalable selon §4.4.

- Cel-shading manga / anime au trait d'encre net, aplats propres, ombres portées franches, trames ou
  halftones discrets, expressions faciales variées selon la dramaturgie du vers, personnage, coupe de
  cheveux, tenue et proportions cohérents d'un plan à l'autre ; tenues fermées, visage visible.
- Palette unique validée pour le morceau (monochrome encre noire / blancs nets / gris d'encre par défaut,
  ou palette colorée consignée dans la fiche) ; arc lumineux progressif ombre/nuit → aube, sans retour
  arbitraire en arrière.
- Suffixe des prompts de **scène** :
  `vertical 11:14 portrait format (5.5:7), manga anime cel-shaded, clean ink linework, consistent character design, no photorealism, no 3D render, NO TEXT AT ALL, no logo, no watermark`
  (complété de `strict black and white` ou de la palette validée). Pour les **covers** (§9), remplacer
  `NO TEXT AT ALL` par la demande explicite du titre, de l'artiste et de `WTBW` en Manga / Anime.

### 4.4 Exception : Storyboard de proposition (pensé pour les 3 couplets)

Lorsqu'une autre direction visuelle semble mieux servir **le sens des paroles**, notamment sur les
**3 couplets** du morceau (Couplet 1 / Couplet 2 / Couplet 3), **ne pas générer d'images finales dans
ce style** : soumettre d'abord un **Storyboard de proposition**. Le storyboard est un outil de décision,
pas un changement de style déjà appliqué ; la production reste Manga / Anime jusqu'à validation explicite.

**Format obligatoire :**
- `productions/<slug>/STORYBOARD-PROPOSITION.md`, en-tête `STATUT : PROPOSÉ — NON VALIDÉ`, titre exact,
  artiste à l'écran, palette envisagée, mode de paroles, mention « aucune image finale générée » et
  répartition des 3 couplets (`vers [début → fin]`).
- **3 bandes** (une par couplet), chacune avec **3 à 5 cases numérotées**.
- Chaque case : `N°`, `couplet`, `vers exact` (ou `[vers exact à fournir]` — jamais inventé),
  `action / dramaturgie`, `cadrage`, `ambiance & lumière`, `traitement visuel proposé` **et en quoi il
  diffère du Manga / Anime par défaut**, `placement des paroles` (sous le menton, §6.2), `créneau pop
  éventuel` (A / B / C, §6.3), `transition`.
- Après chaque bande : **« Pourquoi ce traitement sert mieux ce couplet »**, adossé au sens réel des
  paroles. Si le morceau n'a pas 3 couplets distincts, suivre ses 3 temps réels et le déclarer.

**Décision de l'artiste (consignée dans la fiche) :** `Manga / Anime confirmé` (storyboard non retenu) ;
`Storyboard adopté pour tout le morceau` (nouvelle ancre à valider) ; ou `Storyboard adopté pour un
couplet précis` (alternance **par couplet uniquement**, jamais par vers sans accord, mêmes contrôles).

---

## 5 — FORMAT DE LIVRAISON UNIQUE : 5.5:7 (1100 × 1400)

| Format | Taille | Rôle |
|---|---|---|
| **5.5:7** | 1100 × 1400 (11:14 exact) | **unique** : scènes **entières**, **rien de rogné**, clip **et** teaser |

- Le 5.5:7 est le format natif et le seul format de clip depuis la v8.4 ; il sert aussi pour le teaser
  (§11) et la cover verticale (§9). La cover carrée 1080 × 1080 reste livrée en complément.
- **9:16, 4:5 et 3:4 ne sont PAS des formats de livraison** : le 9:16 est banni à vie (décision
  explicite), le 4:5 a été remplacé par le 5.5:7 en v8.2, le 3:4 reste sans avantage distinct.
- Zones sûres recalculées pour 1100 × 1400 (§6) ; contrôles publiés pour le clip et le teaser (§12).

---

## 6 — ZONES SÛRES 1100 × 1400 ET CRÉNEAUX POPS

Pixels carrés, 30 i/s. **Ne jamais étirer les personnages.**

### 6.1 Cadre

- Aucun texte ni élément essentiel dans `y < 100` ni sous `y = 1300`.
- Éviter `x ≥ 930` dans la moitié centrale (`y = 700 → 1200`) si la plateforme superpose des commandes.
- Paroles centrées, largeur **mesurée ≤ 740 px**, bande nominale `y = 520 → 1140`, jamais sur le
  visage (position réelle sous le menton, §6.2). Bande horizontale d'écriture : `x 180 → 920`.
- Aucun drapeau, QR, coordonnées, lien ou logo. Tenues fermées, personnages fictifs.
- Le badge et la médaille de progression ne doivent **jamais** passer sous l'interface de la plateforme.

### 6.2 Placement sous le visage

- Relever pour chaque scène la **boîte des visages** (fraction de l'image 5.5:7), la vérifier sur une
  planche, puis suivre cette boîte pendant le mouvement de caméra.
- Placer le bloc **sous le menton le plus bas** visible pendant le vers, transitions comprises, avec au
  moins 40 px d'écart. Si ça ne tient pas dans la zone sûre, réduire la taille, jamais couvrir le visage.
- Consigner dans la fiche les bornes réellement utilisées (`y` du bloc paroles, boîte du visage, centre
  et rayon de la médaille).

### 6.3 Créneaux réservés aux pops (clochette, like, commenter, partager)

Un **pop** = tout élément CTA temporaire (icône vectorielle + pastille + texte) : clochette
d'abonnement, cœur « like », bulle « commente », flèche « partage ». La bande des paroles réellement
occupée (`x 180 → 920`, position calculée sous le menton dans `y 520 → 1140`) leur est **interdite** en
présence de paroles. Trois créneaux seulement sont autorisés en 1100 × 1400 :

| Créneau | Rectangle « cœur » (hors halo/marge) | Condition d'usage |
|---|---|---|
| **A — haut** | `x 140 → 920`, `y 120 → 480` | Uniquement si le visage et la médaille n'y sont pas ; sinon **interdit** |
| **B — bas** | `x 180 → 920`, `y 1150 → 1290` | Sous les paroles, au-dessus de `y = 1300` ; pastille horizontale compacte |
| **C — central plein** | tuile `560 × 560` centrée `x = 550`, `y 400 → 960` | **Uniquement** dans une fenêtre réellement sans parole (0,35 s de marge de part et d'autre) ; jamais de plaque voilant un texte |

Un pop ne peut jamais s'étendre dans `y < 100`, `y > 1300`, `x ≥ 930` entre `y = 700` et `1200`, ni
sur le visage ni sur la médaille. Les marges de lisibilité (ombre, halo, contour, +12 px de sécurité)
sont comptées **dans** l'empreinte du pop pour le test de collision.

### 6.4 Règle anti-chevauchement (obligatoire, à contrôler sur fichier rendu)

1. **Ordre d'empilement :** `fond → décor animé → paroles → pops → médaille / badge`. Les pops sont
   toujours **au-dessus** des paroles : il est formellement interdit de les déposer « derrière » les
   paroles, de les masquer avec un calque ou de compter sur une opacité pour les faire passer. Cet ordre
   ne dispense pas du test de collision : un pop ne doit jamais recouvrir un mot.
2. **Test géométrique par frame :** `bbox(pop) + 12 px` confronté à `bbox(paroles réelles) + 12 px`
   (glyphes réels, rotation, halo solide compris), `bbox(visage)`, `bbox(médaille)` et zones sûres §6.1.
   **Intersection = 0 exigée.**
3. **Test temporel :** l'intervalle d'activité d'un pop, fondus inclus (`[t_début − 0,35 ; t_fin + 0,35]`),
   ne doit pas croiser un intervalle d'affichage d'un vers **dans le même créneau**. En cas de doute sur
   la fin d'un vers ou d'une syllabe tenue, le pop est reporté.
4. **Algorithme de placement :** essayer A, puis B, puis C (si fenêtre sans parole confirmée). Premier
   créneau sans collision = retenu. Si aucun ne convient : **ne pas dessiner le pop sur cette frame**,
   le reporter au créneau libre ou à la prochaine respiration. Ne jamais réduire la taille sous le seuil
   de lisibilité pour le faire rentrer, ne jamais superposer deux pops.
5. **Contrôle final :** mesurer sur le MP4 livré le nombre de frames avec
   `chevauchement(pop, paroles) > 0`, objectif **0**, et publier la méthode réelle. Si > 0, corriger et
   re-rendre — jamais déclarer « visible » sur une intention.

---

## 7 — PAROLES DÉFILANTES, ÉCRITURE CHAOTIQUE ET LISIBILITÉ

Les paroles sont **toujours défilantes**, sur un calque séparé. Les images sont générées
**NO TEXT AT ALL** ; le texte vient du moteur, à l'exception de la signature WTBW convenue.

### 7.0 Portes de mesure (avant tout rendu long)

1. **Largeur** : calculer la largeur réelle de **tous** les vers, tracking compris. Un seul vers
   au-delà de 740 px ⇒ corriger avant de rendre.
2. **Collision** : vérifier qu'aucun glyphe voisin ne se chevauche. « Je vois » qui se lit « JEVOE »
   est un défaut, pas un style.
3. **Encre** : rendre 3 frames témoins sur fond sombre, fond clair et fond à cheval, et vérifier
   que la couleur change **réellement**.

### 7.1 Écriture chaotique, police gestuelle

- Police gestuelle (manuscrite) — jamais une police droite. **Référence : Caveat 700.**
- Rotation, échelle et décalage **pseudo-aléatoires mais déterministes** (même graine ⇒ même rendu).
- Désordre **borné** : deux glyphes voisins ne se recouvrent pas ; le mot reste identifiable.
- Le désordre suit l'énergie : plus marqué au refrain.
- **Avancement naturel** : la largeur d'un vers se mesure sur les glyphes réels **rotatés**, mais
  l'espacement entre glyphes reste l'avance naturelle de la police — **jamais un trou au milieu d'un mot**.
- **Taille ×2** : `SIZE_GAIN = 2.0`, base `66 × 2 = 132 px`.
- **Échelle d'auto-ajustement** : `176 → 160 → 146 → 132 → 116 → 100 → 86 → 74 → 64 → 56 → 48 px`, on garde
  la plus grande taille qui tient. Un vers court peut donc dépasser la base de 132 px.
- **Ligne** : couper à 724 px, puis **mesurer les lettres réelles tournées** : 740 px au plus, sinon taille
  inférieure. Un vers qui ne tient pas en **5 lignes** passe à la taille inférieure.
- **Pièges connus** : rotation sans `expand=True` ; cache de glyphes indexé par
  **(caractère, taille, police)** — un cache indexé par caractère seul fait réutiliser un sprite de
  la mauvaise taille ou de la mauvaise police, et le défaut est visible seulement sur certains vers.

### 7.2 Lisibilité adaptative — la version qui fonctionne

- Mesurer la luminance **sous les glyphes réels** (position exacte, onde comprise), pas sous le vers.
- **Une seule encre par vers.** Une encre par glyphe produit un texte bicolore illisible : c'est un
  défaut, pas une innovation. On peut mesurer par glyphe, mais on **décide** par vers.
- **Encre candidate** : crème `(255,243,218)`, noir `(10,8,13)`, doré `(255,197,66)`.
- **Halo** : l'opposé de l'encre — sombre `(4,4,8)` ou clair `(255,250,229)`.
- **Choix sur les extrémités, pas sur la moyenne.** Sur les percentiles 10 et 90 du fond mesuré
  sous le masque, calculer la **séparation** `s = max(contraste(encre,fond), contraste(halo,fond))`.
  Choisir la paire qui maximise `min(s_P10, s_P90)`.
- **Piège de composition** : le remplissage doit être posé **par-dessus** le halo (alpha-over).
  Une addition `halo*a + fill*mask` donne un centre délavé, souvent blanc.
- Consigner, par vers : luminance mesurée (moyenne, P10, P25, P90), encre, halo, contraste
  encre↔halo, **séparation P10/P90**, contraste glyphe↔fond au percentile 25. Annoncer ce dernier
  **même quand il est inférieur à 4,5:1**.

### 7.3 Halo solide — le correctif « les paroles se fondent dans le décor »

1. **Dilatation** du masque de glyphes (`MaxFilter`, diamètre ≈ 15 px) ;
2. **Flou large** (`GaussianBlur`, rayon ≈ `max(14, 0,24 × taille)`) ;
3. **Seuil dur** (`> 12` → 255, sinon 0) pour obtenir un contour **solide**, pas un dégradé ;
4. Poser le halo **sous** le remplissage ;
5. **Performance** : appliquer les trois opérations sur la **boîte englobante des glyphes**
   (marge `rayon + 20`), puis recoller.

Vérification : sur une frame témoin, le halo forme un anneau **continu** autour des glyphes, y compris
entre deux lettres proches.

### 7.4 Animation, sans saccade

- Ondulation verticale sinusoïdale lente, dérive horizontale douce, apparition et disparition
  progressives (12 % d'entrée, 10 % de sortie).
- Aucune transition au milieu d'une syllabe ; ne jamais effacer un mot encore chanté.
- Pas de saut, pas de clignotement, pas de déformation des glyphes.

### 7.5 Traduction à l'écran

- Tout vers contenant une langue étrangère que l'on sait traduire porte sa **traduction française dessous**,
  plus petite (environ 65 % de la taille), dans le **même halo**.
- Une couleur réservée à la traduction : or sur halo sombre, vermillon sur halo clair ; contraste mesuré ≥ 4,5:1.
- **La pilule de traduction entre dans les boîtes à éviter du test §6.4 : aucun pop ne peut la recouvrir.**
- **Ne jamais inventer un sens** : un mot dont le sens n'est pas confirmé reste tel que chanté et il est signalé.
- Corriger l'orthographe du LRC (encodage cassé, mots collés) et **lister les corrections**.

---

## 8 — MOUVEMENT : VIVANT MAIS SANS VOILE

- L'image vit, **la parole reste nette et les pops restent visibles** : aucun flou, assombrissement ou
  plaque sur les paroles (seuls les fonds des cartes peuvent l'être).
- **5.5:7 unique** : image entière, **zoom lent ≤ 4 %**, pas de panoramique, jamais de bord noir,
  jamais d'étirement. Quatre trajectoires douces possibles dans cette limite, alternées d'un plan à l'autre.
- Transitions courtes **entre fonds uniquement**, avant le calque des paroles.
- Grain et vignette facultatifs, jamais sur les mots ni sur les pops. Relever les gels mesurés, sans
  prétendre « zéro gel » avant mesure. Un `freezedetect` à `-33 dB` sur une carte finale lente est un
  **faux positif** : contrôler à `-70 dB` et mesurer la différence entre deux frames consécutives avant
  de déclarer un gel.

---

## 9 — COUVERTURES 100 % IA

**Toute cover est générée entièrement par l'IA, écritures comprises**, en **Manga / Anime** (§4.3).
Cela vaut pour la cover verticale **1100 × 1400 (5.5:7)** et pour la cover carrée **1080 × 1080**
(qui sert de pochette **si le MP3 est livré**).

- Le prompt **demande explicitement le texte** : titre exact, artiste exact et « WTBW », avec
  l'orthographe, les accents et la casse voulus. On écrit les lettres une par une dans le prompt.
- Le texte doit être **lisible, correctement orthographié et bien placé** ; un accent manquant rend la
  cover **non conforme**. Visage dégagé.
- Vérifier **à 1:1**, zoom sur le lettrage : orthographe du titre et de l'artiste, aucune lettre
  parasite, aucun filigrane non demandé.
- **Régénération obligatoire** si le texte est faux. On ne « répare » pas en collant un texte propre
  par-dessus : ce serait une cover mixte.
- **Aucun crédit technique dans une cover** : ni beatmaker, ni producteur, ni plateforme.

---

## 10 — INTRO, OUTRO, BADGE 3 TEMPS, PROGRESSION CIRCULAIRE ET POPS

- **Intro** : entre 0 et le premier vers seulement ; titre et artiste exacts, ouverture élégante.
  **Si l'audio commence par un crédit parlé, on n'écrit rien** : l'intro visuelle reste muette,
  **badge compris**, jusqu'au premier vers. La règle se déduit de la carte des vers, dans le code.
- **Outro** : 5,00 s après le morceau ; carte `MERCI · WTBW`, titre et artiste. **Rien d'autre.**

### 10.1 Badge animé à 3 temps (v8.4)

- **Rotation :** `DSKY` → `WTBW` → `<TITRE EXACT DE LA CHANSON>`, **un seul terme visible à la fois**,
  **2,4 s par terme**, **fondu croisé de 0,4 s** à chaque bascule → cycle complet **7,2 s**
  (`t_mod = t % 7,2` : `[0 ; 2,4[` artiste ; `[2,4 ; 4,8[` `WTBW` ; `[4,8 ; 7,2[` titre).
  Le titre fait partie intégrante du badge, à égalité avec le nom d'artiste ; **jamais d'abréviation
  inventée**, jamais de variante du nom non validée, `WTBW` jamais développé.
  **Repli :** si `ARTISTE À L'ÉCRAN` n'est **pas confirmé**, alterner `WTBW` ↔ `<TITRE>` (2 temps),
  comme en v8.3 — jamais de nom inventé.
- **Même peintre que les paroles** : police **Caveat 700**, écriture chaotique bornée (rotation ± 3°,
  échelle 0,96 → 1,04, décalage vertical de quelques pixels), ondulation verticale lente, dérive
  horizontale douce, apparition/disparition progressives. **Pas de texte fixe**, pas d'encre fixe.
- **Même habillage** : encre choisie sur la luminance mesurée sous ses propres glyphes (P10/P90, §7.2),
  **halo opposé et solide épais** (§7.3), remplissage posé **par-dessus** (alpha-over). Opacité ≤ 0,78.
- **Centre et lisibilité** : le badge occupe le centre de la médaille ensō (§10.2) ; un titre long tient
  sur **deux lignes** dans la médaille, avec auto-réduction, jamais un texte écrasé en une ligne
  minuscule. Vérifier sur le rendu la lisibilité des **3 termes**, y compris au milieu des fondus, et
  l'absence d'empiètement sur visage, paroles et pops.

### 10.2 Barre de progression circulaire — obligatoire par défaut

Médaille ensō avec le badge au centre, validée par l'artiste en production (§0.1, §15). Le filet droit
n'est plus qu'un repli sur demande explicite contraire (§2), jamais un défaut.

- **Forme** : un cercle tracé d'un coup de pinceau (ensō) — bord légèrement irrégulier, aucun trait
  géométrique parfait — avec une **piste fine** en permanence et un **arc colorié** dont la longueur
  suit la progression réelle `t / durée audio` (durée **décodée**, pas celle du LRC) : vide au début,
  fermé à la fin du morceau, plein pendant l'outro.
- **Tête de lecture** : un petit cœur posé sur le tracé, dont la taille suit l'enveloppe et les coups
  réels de l'audio (il bat avec la musique), avec son propre halo solide derrière.
- **Centre** : le **badge animé à 3 temps** (§10.1) dans un disque de **halo solide opaque**, même
  peintre que les paroles (P10/P90, §7.2/§7.3).
- **Couleur du trait** : dégradé chaud le long du cercle, décliné selon la paire encre/halo choisie
  pour le plan (jamais une couleur fixe imposée sur un fond incompatible).
- **Tailles de référence du moteur** : centre `(175, 226)`, rayon `100` en 5.5:7. À recalculer
  proportionnellement si un format change, et à consigner dans la fiche.
- **Zone et visage** : la médaille entière reste dans la zone sûre §6 et ne mord jamais sur un visage —
  la caméra se décale si une boîte de visage (§6.2) touche la médaille.
- **Contrôle** : l'**angle réel colorié** est mesuré sur les frames rendues et comparé à l'angle
  attendu à plusieurs instants (§12.3) ; l'écart est consigné.

### 10.3 Pops CTA — clochette, like, commenter, partager (anti-chevauchement v8.4)

- **Clochette :** courte, vectorielle, sans bruitage ; uniquement dans une fenêtre **effectivement sans
  parole** après vérification des fins réelles et syllabes tenues (créneau C autorisé, ou A/B si libres).
  Jamais sur une syllabe, un visage, la médaille ou des paroles ; **jamais de plaque qui neutralise un
  texte peint ni de calque qui le voile**. Maximum indicatif 9 fenêtres ; si aucune fenêtre sûre n'est
  confirmée, ne pas en inventer.
- **Like / commenter / partager :** autorisés sur les cartes d'intro/outro et dans les fenêtres sans
  parole ; en cours de vers, uniquement si le test §6.4 passe en créneau A ou B (`bbox(pop) ∩
  bbox(paroles) = 0` sur chaque frame, fondus et marges inclus). Sinon : **report**, jamais
  superposition ni opacité réduite qui rendrait l'icône invisible derrière les paroles.
- **Conception :** icônes vectorielles supersamplées, contrastées, taille minimale lisible sur
  téléphone (icône ≥ 48 px, texte ≥ 24 px à 1100 × 1400), halo léger, pas d'emoji système, pas de
  cursive, pas de lien ni de code. Le texte `PARTAGE` peut être mis en avant quand l'artiste le demande.
- **Vérification :** contrôler les pops sur le MP4 final (frames extraites à chaque apparition), jamais
  sur le seul script : c'est la visibilité réelle qui compte.

---

## 11 — TEASER : UN SEUL, 10,00 SECONDES, À LA RÉSOLUTION DU CLIP

- **Une seule vidéo teaser, 10,00 s exactes = 300 frames, 1100 × 1400 (5.5:7), 30 i/s** :
  **exactement la même résolution, la même cadence, les mêmes zones sûres et le même moteur que le
  clip** (décision v8.4, §0.1). **Pas de teaser 9:16, pas de version 5.5:7 alternative : il n'y a
  qu'un format.**
- Utiliser un **extrait réel du maître** qui reprend le refrain. Noter les bornes source et dire si
  elles sont incertaines.
- Si 10,00 s strictes coupent une syllabe, choisir le meilleur compromis et **le signaler**.
- Même moteur de paroles, même badge à 3 temps, mêmes pops sans chevauchement, même interdiction de
  crédit que le clip. Ne pas générer de voix, musique ou bruitage : le signal vient du maître.

---

## 12 — ENCODAGE, MP3 (OPTION) ET CONTRÔLES

### 12.1 Vidéo — un seul format

H.264 `libx264`, `yuv420p`, pixels carrés, 30 i/s, BT.709, `+faststart`, `moov` avant `mdat`.

- **5.5:7** : 1100 × 1400, images = `ceil((durée audio + 5,00) × 30)` ; teaser = 300 images.
- **Une seule compression** : essayer le réglage sur 12 s, comparer à 100 % à l'œil, puis rendre
  directement avec. Repère : `preset slow`, `tune animation`, `crf 27`, audio 256 kb/s.
- Vérifier, remuxer en `-c copy -movflags +faststart` si nécessaire.

### 12.2 Audio / MP3 — **option, drapeau `MP3_DELIVERY` (défaut : `false`)**

Le MP3 **n'est plus un livrable obligatoire**. S'il est activé :

- Mesurer le maître réel : durée décodée, LUFS intégré, crête vraie, LRA, silences.
- Produire un **MP3 séparé** depuis le maître, sans changer le contenu musical.
- Export indicatif : 48 kHz, stéréo, MP3 CBR 320 kb/s, `-vn`.
- **Ne jamais recopier les tags du maître** : `-map_metadata -1`, puis `tags.delete()`, puis créer
  des tags ID3 propres. **Seuls** : titre, artiste, album, pochette carrée APIC.
- **Aucun `TSSE`/`encoder` personnalisé, aucun `TCOM`, aucun `COMM`** : c'est par là que les crédits
  techniques entrent dans un fichier livré.
- Relire tous les tags après écriture et consigner la liste exacte.

### 12.3 Contrôles réels — clip, teaser, covers

- Durée, dimensions (**1100 × 1400** pour le clip et le teaser), frames, cadence, codecs ; **teaser :
  300 frames**. Confirmer l'absence de tout livrable 9:16.
- `blackdetect=d=0.05:pix_th=0.10`, puis la même mesure avec `pic_th=0.98` (`pix_th=0.98` signale
  presque toute la vidéo : faux positif).
- `freezedetect` : au seuil par défaut **et** à `-70 dB` ; mesurer la différence entre frames
  consécutives avant de conclure.
- `ebur128` : LUFS, LRA, crête vraie pour le clip, le teaser et (si livré) le MP3.
- Planche de tous les plans ; crops 1:1 des covers ; vérifier l'orthographe de **chaque vers**.
- Vérifier la **largeur maximale mesurée** des paroles, pas seulement à l'œil.
- Vérifier le **halo** : sur une frame témoin, l'anneau est continu et la séparation mesurée est
  consignée par vers.
- **Relire le clip rendu, pas la maquette** : OCR d'une image par vers, comparée au texte attendu ;
  une image toutes les 0,4 s dans l'intro et dans chaque crédit parlé, où **aucun texte** n'est toléré.
- **Son** : corrélation avec le maître et décalage en millisecondes, pour chaque vidéo.
- **Progression** : angle réellement colorié, mesuré sur des images du clip.
- **Audit pops / paroles (v8.4) :** frames mesurées avec pop actif, frames avec
  `chevauchement(pop, paroles) > 0` (**objectif 0**), créneaux A/B/C utilisés et pops reportés ;
  inspection visuelle des frames extraites du MP4.
- **Audit badge 3 temps (v8.4) :** présence et lisibilité de `DSKY`, `WTBW` et `<TITRE EXACT>` sur
  frames extraites, y compris pendant les fondus, sans empiètement sur visage, paroles, médaille ni pops.
- **Audit style (v8.4) :** confirmer Manga / Anime sur tous les plans, ou storyboard validé pour les
  couplets concernés.
- **Un contrôle qui ne peut pas échouer ne compte pas** : chaque script sort en code 1 en cas d'écart.
- **Scanner les interdits** de la §3 sur chaque livrable et publier le rapport + le test à l'envers.
- Consigner ce qui n'a pas été vérifié (notamment si l'audio n'a pas été écouté).

---

## 13 — LIVRAISON, GIT ET TERMUX

Travailler uniquement sur la branche de session. **Commit et push après chaque étape.** Ne jamais
inventer un push ou un SHA. Avant de donner des liens, vérifier `git ls-remote` et l'existence et
la taille des fichiers via l'API GitHub. **Figer les liens sur le SHA publié**, jamais sur une branche.

**Leçons de production à retenir :**
- L'environnement peut être **réinitialisé entre deux messages** : ce qui n'est pas poussé est perdu,
  et même un dépôt local peut revenir en arrière. **Vérifier `git ls-remote` et re-fetch avant de
  croire son état local.** Un fichier de travail ignoré (`.wav`, cache) disparaît aussi : prévoir
  sa reconstruction dans les scripts.
- Les scripts de build doivent être **versionnés**, sinon ils disparaissent avec le bac à sable.
- Si un gros fichier entre par erreur : `git reset --soft HEAD~1` puis re-commiter **sans** lui.
- Les fichiers > 50 Mo doivent être **signalés** dans la livraison.
- L'upload d'assets de Release peut être bloqué : repli sur le lien `raw` figé sur le SHA, en
  disant que le téléchargement HTTP n'a pas été testé.

À la livraison, dans cet ordre :

1. **Titre et artiste exacts.**
2. **Captions** et au plus **13 hashtags**.
3. **Clip 5.5:7, teaser 5.5:7 et covers** : fichiers, différences, choix provisoire.
   Le **MP3 seulement si l'option `MP3_DELIVERY` est activée**.
4. **Innovation** : laquelle a été annoncée, comment elle a été vérifiée, et **ce qui a échoué**.
5. **Covers** : confirmer pour chacune que le lettrage est généré dans l'image, ou le dire.
6. **Crédits interdits** : rapport du scanner (nombre d'occurrences par fichier) **et** résultat du
   test à l'envers qui prouve que le scanner fonctionne.
7. **Déclaration IA** : visuels oui/non, provenance audio, traitements réellement effectués.
8. **Contrôles réels** : durées, format 5.5:7, images, audio, noir, gel, faststart, typographie,
   badge 3 temps, audit pops/paroles, zones sûres ; distinguer **non mesuré / défaut / conforme**.
9. **Commandes Termux** : une fonction `dl` avec reprise (`curl -C -`), un fichier par ligne,
   téléchargement dans `/storage/emulated/0/Download/<dossier>/` après `termux-setup-storage`,
   URL figée sur le commit publié, empreintes attendues imprimées. Signaler les échecs ; ne pas
   fabriquer d'URL.
10. **Le prompt universel autonome final et complet**, et les scripts de reproduction.

Installation initiale si nécessaire : `pkg install -y curl && termux-setup-storage`.

Les options sont des **propositions à comparer**, pas des validations anticipées. Une étape
inachevée doit être présentée comme telle.

---

## 14 — INNOVATIONS OPTIONNELLES (au choix de l'artiste, jamais imposées)

Chaque innovation ci-dessous est **facultative**. Un drapeau explicite (`true`/`false`) dans
`production.json` décide ; **par défaut tout est à `false`**. Tant qu'il est à `false`, rien n'est
généré ni livré, et la production reste conforme au corps du prompt.

### 14.1 « GIF du refrain » — **option, drapeau `REFRAIN_GIF`**

- **Quoi :** une **boucle animée de 4,00 s** du refrain, avec les paroles, au format **GIF** prêt
  pour les réseaux (pas de son).
- **Pourquoi :** le refrain est la partie la plus reconnaissable ; une boucle muette sert de carte de
  visite quand il n'y a pas de son (fil, messagerie, galerie).
- **Réglages :** **616 × 784 (11:14 exact, 5.5:7 — jamais 9:16)**, 20 i/s, 80 images, palette limitée
  (256 couleurs), léger (`< 8 Mo`), **aucun crédit technique**, même moteur de paroles que le clip,
  halo solide conservé.
- **Bornes :** les mêmes que le teaser (extrait réel du refrain). Si 4,00 s coupent une syllabe,
  choisir le meilleur compromis et **le signaler**.
- **Vérification :** 80 images exactement, boucle sans saccade (première ≈ dernière), lisibilité
  contrôlée sur 3 images, scanner des interdits appliqué au fichier GIF.
- **Défauts à éviter :** GIF trop lourd ; couleurs dégradées qui font baver le texte ; boucle qui
  saute à la jointure ; paroles recadrées.

### 14.2 Autres options proposées (drapeaux séparés)

- **`MP3_DELIVERY` — MP3 320 kb/s** (anciennement obligatoire) : le produit et le tagge
  (`TIT2`, `TALB`, `APIC`, rien d'autre). Désactivé par défaut.
- **`MAKING_OF` — planche de fabrication** : une image **1100 × 1400 (5.5:7)** assemblant l'ancre,
  les scènes en miniature et le détail des réglages (police, taille, halo). Utile pour publier le
  « comment c'est fait ». Aucune parole sur cette planche, aucun crédit technique.
- **`ALT_GRADE` — version alternative** : un second rendu du clip avec un étalonnage différent
  (ex. « croquis », niveaux de gris, vignette forte), livré à part, au même format 5.5:7. Le clip
  principal reste inchangé et reste le livrable de référence.
- **`MOTION_COVER` — couverture animée** : une boucle de 5,00 s de la cover (lumière qui traverse,
  particules) pour les plateformes qui l'acceptent ; la cover fixe reste livrée elle aussi.

**Règle commune aux options :** une option activée produit un **livrable supplémentaire**, jamais un
remplacement ; elle est **consignée** dans la fiche (drapeau, fichiers, empreintes) et soumise aux
**mêmes contrôles** que le corps de la production (interdits, dimensions, lisibilité). Une option
refusée ne doit laisser **aucune trace** dans les livrables. Aucune option ne produit de 9:16.

---

## 15 — RÉUTILISER L'EXISTANT : CHERCHER D'ABORD DANS LE DÉPÔT GITHUB

**Avant de créer quoi que ce soit, chercher dans le dépôt GitHub du projet ce qui a déjà été fait
et validé.** Le moteur de paroles, les scripts de rendu/contrôle, les polices, les prompts
versionnés et les productions antérieures y sont, et ils sont la référence — pas la mémoire de
l'agent, pas un moteur réinventé à chaque chanson.

### 15.1 Où chercher

- **Dépôt de référence** : `github.com/Stein500/lyric` (`Stein500/lyric`).
- **Racine du dépôt** : les sources des morceaux (audio + LRC/txt) et les **prompts universels
  versionnés** (`PROMPT_UNIVERSEL_v*.md`) — toujours prendre la version la plus récente (**v8.4**).
- **Branches de production** (`arena/*-lyric`, `prod/*`, etc.) : chacune peut contenir un dossier
  `productions/<slug>/` complet — scripts du moteur (`moteur.py`, `rendre.py`,
  `construire_cartes.py`, `controler.py`, scanner des interdits), polices (`assets/fonts/`,
  Caveat 700), `verses_map.json`, `plans.json`, `visages.json`, `scene_plan.json`, rapports de
  contrôle (`qa/`), fiches et livraisons qui ont fait leurs preuves.
- Exemple types (à revérifier à chaque session, les branches évoluent) : le moteur « Nés Pour
  Briller » et ses descendants vivent dans les productions des branches `arena/*-lyric`
  (ex. `productions/wanyiyi` sur `arena/c406c32a-lyric` : halo solide opaque, encre P10/P90,
  badge et progression circulaire) ; les prompts v8.x y sont archivés à côté des productions qui
  les ont appliqués.

### 15.2 Comment chercher (sans se tromper de branche)

1. **Lister d'abord** : `git ls-remote origin` pour les refs, puis l'arbre d'une branche via
   l'API GitHub (`gh api repos/Stein500/lyric/git/trees/<ref>?recursive=1`) ou un fetch ciblé.
   Ne jamais deviner le nom d'un dossier ou d'un fichier.
2. **Rester sur la branche de session** : on ne switch pas, on ne crée pas d'autre branche.
   On **copie** les fichiers choisis (fetch de la branche source, `git show`, ou
   `gh api .../contents/<chemin>?ref=<branche>` en raw) dans le dossier de la nouvelle production.
3. **Vérifier avant d'annoncer** : existence et taille des fichiers via l'API GitHub
   (`gh api repos/Stein500/lyric/contents/<chemin>?ref=<sha>`) avant de donner un lien (§13).

### 15.3 Copier, puis adapter — jamais rendre en l'état

Un moteur copié d'une autre chanson contient ses textes, ses bornes et ses plans. Avant tout rendu :

- motif de la source audio/LRC du **nouveau** morceau (recherchée par motif, §3.3) ;
- noms du badge à 3 temps (`DSKY` → `WTBW` → `<TITRE EXACT>`), cartes d'intro/outro au titre exact ;
- `construire_cartes.py` réécrit pour ce morceau (vers, refrains, plans) et exécuté ;
- bornes du teaser **1100 × 1400**, boîtes de visages de **ses** scènes, créneaux pops A/B/C (§6.3),
  format **5.5:7 unique** (9:16 exclu) et style Manga / Anime (§4.3) ;
- compilation des scripts (`py_compile`) et **frames témoins** avant tout rendu long (§7.0).

### 15.4 Si rien n'existe

Si la recherche (§15.2) ne trouve ni moteur ni production réutilisable, le dire explicitement
dans la fiche, puis seulement repartir de zéro — en versionnant les nouveaux scripts dès le
premier tour (§13 : un script non versionné disparaît avec le bac à sable).

---

## ANNEXE — FICHE DE PRODUCTION (modèle)

```text
TITRE EXACT              : …
ARTISTE À L'ÉCRAN        : …                    (confirmé ⇒ badge 3 temps ; sinon WTBW ↔ TITRE)
LANGUES                  : …
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif
PAROLES / HORODATAGES    : …
CRÉDITS INTERDITS        : liste des noms à ne jamais afficher (jamais recopiés dans les livrables)
FORMAT DES SCÈNES        : 5.5:7 — 1540×1960 (11:14 exact ; ou 924×1176 selon l'outil)
STYLE                    : MANGA / ANIME par défaut ; storyboard 3 couplets : aucun / proposé / validé
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE, ×2
POLICE / TAILLE          : Caveat 700 — base 132 px (SIZE_GAIN 2.0), 5 lignes max
IMAGES DE SCÈNES         : nombre, salves (ex. 20 en 2 × 10)
FORMAT DE LIVRAISON      : 5.5:7 (1100×1400) UNIQUE — 9:16 BANNI À VIE ; zones sûres : …
POPS                     : clochette / like / commenter / partager ; créneaux A/B/C ; collision = 0
MOTEUR RÉUTILISÉ         : dépôt/branche source GitHub (§15) + adaptations faites avant rendu
PROGRESSION              : circulaire obligatoire (médaille ensō, §10.2) ; filet droit seulement sur demande explicite
INNOVATION               : … (annoncée dans INNOVATION.md AVANT génération)
ANIMATIONS DES PAROLES   : ondulation, dérive, fondu 12 %/10 %, halo solide
BADGE 3 TEMPS            : DSKY → WTBW → <TITRE EXACT> ; 2,4 s/terme, fondu 0,4 s ; même peintre
PERSONNAGE / ANCRE       : …
REFRAIN                  : début et fin source ; identifié / provisoire
TEASER (1 seul, 10,00 s) : **1100×1400 = résolution du clip** — [début, fin] source ; statut
COUVERTURES              : nombre, concepts, statut — 100 % IA texte compris (vérifié)
MP3                      : option MP3_DELIVERY = true/false ; frames ID3 ; empreinte
OPTIONS                  : REFRAIN_GIF / MAKING_OF / ALT_GRADE / MOTION_COVER = true/false
DOSSIER                  : productions/<slug>/
```

Dans l'habillage, écrire uniquement **WTBW**, sans développer automatiquement le sigle.
