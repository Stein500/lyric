# PROMPT UNIVERSEL DE PRODUCTION LYRICS — v8.3
## « CRÉDIT TECHNIQUE INTERDIT · 5.5:7 NATIF · CLIP 9:16 + 5.5:7 · PAROLES ×2 · HALO SOLIDE · CERCLE DE PROGRESSION · TRADUCTION À L'ÉCRAN »

**Document autonome.** Ce prompt définit une méthode de création pour n'importe quelle chanson ;
aucun ancien prompt, fichier de production ou résultat antérieur n'est nécessaire pour le comprendre.
Les chiffres sont des consignes ou des objectifs, **pas des mesures prétendument obtenues**.

---

## RÉSUMÉ DES LIVRABLES (v8.3)

| Livrable | Format | Obligatoire |
|---|---|---|
| **Clip 9:16** | 1080 × 1920, 30 i/s | **oui** (référence plein écran) |
| **Clip 5.5:7** | 1100 × 1400, 30 i/s (11:14 exact) | **oui** (natif, rien de rogné) |
| **Teaser** | 1080 × 1920, 10,00 s = 300 i | **oui**, 9:16 uniquement |
| **Covers** | verticale 1100 × 1400 (5.5:7) + carrée 1080 × 1080 | **oui** (≥ 2, 100 % IA) |
| **MP3 320 kb/s** | — | **non** (option `MP3_DELIVERY`) |
| GIF du refrain, making-of, version alternative, cover animée | — | **non** (options, §13) |

Scènes générées en **5.5:7 natif 1540 × 1960** (11:14 exact, ancre comprise). Aucun crédit technique, nulle part.

---

## 0 — CE QUI CHANGE

### 0.1 Depuis la v8.2 — dépôt GitHub d'abord, et cercle de progression obligatoire

Deux apports demandés par l'artiste après la production « Rasengan Chidori » (2026-12-23) :

1. **Chercher d'abord dans le dépôt GitHub** (§15, nouveau) : le moteur, les scripts, les polices,
   les prompts versionnés et les productions antérieures sont **dans le dépôt du projet**
   (`Stein500/lyric`, branches de production comprises). On y cherche toujours en premier,
   on copie et on adapte ; on ne repart de zéro que si l'existant n'existe vraiment pas.
2. **Barre de progression circulaire obligatoire par défaut** (§10) : la médaille ensō avec le
   badge au centre, validée par l'artiste en production (« je kiffe grave »), remplace
   définitivement le filet droit dans les choix par défaut (§1). Un filet droit ne se produit
   que sur demande explicite contraire.

### 0.2 Depuis la v8.1 — le 5.5:7 remplace le 4:5

**Demande explicite de l'artiste (production « Rasengan Chidori », 2026-12-23) : le format natif
passe de 4:5 à 5.5:7.** Ce changement est intégré partout dans la présente version :

1. **Scènes** générées puis normalisées en **11:14 exact (5.5:7)**, résolution de travail
   **1540 × 1960** (§4.1) ; les prompts portent `vertical 11:14 portrait format (5.5:7)`.
2. **Deuxième format de livraison : 5.5:7 — 1100 × 1400** au lieu du 4:5 1080 × 1350 (§5).
   Le 4:5 n'est plus produit, ni en clip, ni en teaser.
3. **Cover verticale alignée sur le format natif : 1100 × 1400** (§9) ; la carrée reste 1080 × 1080.
4. **Zones sûres recalculées pour 1100 × 1400** (§6.2) : rien sous `y = 1300`, bande des paroles
   nominale `y = 520 → 1140`, toujours sous le menton (§6.4).
5. **Recadrage 9:16 recalculé** depuis les scènes 1540 × 1960 : fenêtre de 1080 dans ~1509 px,
   marge horizontale **±214 px** (§4.2). Aucun étirement, comme toujours.

Tout le reste de la v8.1 est inchangé. En cas de conflit avec une ancienne mention du 4:5 hors
changelog (§0.3 et suivantes, qui décrivent l'historique), **c'est le 5.5:7 qui s'applique**.

### 0.3 Depuis la v8.0 (production « Wanyiyi »)

1. **Traduction à l'écran** (§7.5) : chaque vers en langue étrangère porte sa traduction, dans le même halo.
2. **Progression circulaire** (§10) : un cercle tracé au pinceau remplace le filet droit, badge au centre.
3. **Paroles encore plus grosses** (§7.1) : la plus grande taille qui tient, de 176 à 48 px, largeur
   **re-mesurée sur les lettres réelles** et toujours ≤ 740 px.
4. **Texte placé sous le menton** (§6.4) : zones de visage relevées pour chaque scène, puis position calculée.
5. **Des contrôles qui peuvent échouer** (§12.3) : relecture OCR de chaque vers dans le clip rendu, images
   des crédits parlés et de l'intro, angle réel du cercle, son comparé au maître.
6. **Encodage en une seule passe** (§12.1) : ne pas recompresser un clip déjà compressé.

### 0.4 Depuis la v7.7

Six apports, tous nés de la production réelle :

1. **Paroles ×2.** Demande explicite : « des paroles **deux fois plus grosses** que la moyenne,
   stylées ». Base **132 px** au lieu de 66 px (`SIZE_GAIN = 2.0`), échelle
   `132 → 116 → 100 → 86 → 74 → 64 → 56 → 48 px`, **5 lignes maximum**, largeur mesurée ≤ 740 px,
   police **Caveat 700**.
2. **Halo solide.** Les couleurs des paroles se fondaient dans celles des décors. Le halo devient
   **quasi opaque** : dilatation + flou large + seuil dur, appliqué sur la **boîte englobante des
   glyphes** pour garder le rendu rapide.
3. **Encre décidée sur les extrémités du fond.** Luminance mesurée **sous les glyphes réels** aux
   **percentiles 10 et 90** (pas la moyenne). On choisit la paire encre/halo qui maximise la
   **séparation** `max(contraste(encre,fond), contraste(halo,fond))` sur ces deux extrémités. La
   métrique est **consignée par vers**, même sous 4,5:1.
4. **Badge animé, même habillage que les paroles.** Le badge WTBW utilise la **même police, la même
   écriture chaotique bornée, la même encre adaptative et le même halo solide** que les paroles —
   pas un texte fixe en encre.
5. **Deux formats de clip : 9:16 ET 4:5** (§3bis). Le 4:5 est le format natif, **rien de rogné**.
   Le **3:4 n'est pas un format de livraison**.
6. **MP3 devenu option** (`MP3_DELIVERY`) ; **teaser conservé, 9:16 uniquement**.

> **La règle absolue ne bouge pas : un crédit technique ne sort JAMAIS** (écran, tags, octets, noms
> de fichiers). Elle prime sur toute envie de « rendre hommage ».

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
2. **Quel style visuel veux-tu ?** (palette, univers, personnage, ou carte blanche).

Ne poser aucune autre question avant la génération. Ensuite, créer et avancer sans attendre
d'approbation supplémentaire.

**Choix fixés par défaut :** paroles défilantes animées et lisibles, **grosses (×2)** ; animations
variées ; barre de progression circulaire (médaille ensō, badge au centre, §10) ; badge animé ; vagues et étincelles ; transitions dynamiques ;
clochette visuelle courte sans bruitage ; stickers WTBW ; carte finale ; **clip complet en 9:16 ET
en 5.5:7** ; **un teaser de 10 s en 9:16** ; **au moins deux covers**. Les images peuvent être
réutilisées. **Le MP3 n'est pas un livrable obligatoire.**

---

## 2 — HIÉRARCHIE DES DÉCISIONS

1. Demande explicite actuelle de l'artiste.
2. Sources et choix fournis pour ce morceau.
3. Choix par défaut de la section 1.
4. Le présent document.

**Priorités :** exactitude des mots et du sens > contenu musical du maître > lisibilité et visage
dégagé > synchronisation > esthétique > ornements.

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

## 4 — RÉGLAGES 5.5:7 NATIFS (11:14)

### 4.1 Génération

- **Toutes les scènes sont générées en 5.5:7**, ratio **11:14 ≈ 0,7857**, résolution de travail
  **1540 × 1960** (ou 924 × 1176 / 1100 × 1400 selon l'outil : le ratio doit être exactement 11:14).
  Si l'outil sort un ratio proche (ex. ~0,80), on recadre au centre en 11:14 exact avant tout rendu,
  jamais on n'étire.
- Jamais « portrait 9:16 » dans un prompt de scène : c'est ce qui fait sortir des images 1080×1920
  qu'on est obligé de recadrer deux fois.
- Les prompts contiennent explicitement : `vertical 11:14 portrait format (5.5:7)`.
- L'ancre est générée dans le même format, sinon le contrôle de cohérence porte sur une autre
  géométrie que les scènes.

### 4.2 Le clip 9:16 : recadrage sans déformation

Le clip 9:16 est **1080 × 1920**. Une image 5.5:7 ramenée à la largeur 1080 ne fait que
~1375 px de haut : insuffisant. Donc :

1. on **couvre** la hauteur : échelle `1920 / 1960 = 0,980` → image d'environ **1509 × 1920** ;
2. on fait glisser une **fenêtre de 1080 de large** dans ces ~1509 px : marge horizontale de
   **±214 px**, ce qui suffit largement pour une trajectoire douce ;
3. **aucun étirement** : l'échelle est uniforme. On recadre, on ne déforme pas ;
4. on n'élargit jamais l'image par génération outpainting pendant le rendu : ce serait du contenu
   inventé, donc une fausse déclaration IA.

### 4.3 Ce que le recadrage change vraiment

- Le 9:16 **conserve toute la hauteur** et **rogne la gauche et la droite** (±214 px). Le haut et
  le bas ne sont **pas** rognés.
- Le **5.5:7 ne rogne rien** : c'est l'image générée, telle quelle.
- Conséquences pour le 9:16 : placer le **visage haut** dans le 5.5:7 (sinon il tombe hors champ
  visuel), réserver le bas du 5.5:7 au **torse** (c'est là que vivront les paroles).
- Vérifier les zones sûres **après** recadrage, pas avant — et **pour chaque format**.

---

## 5 — FORMATS DE LIVRAISON : 9:16 ET 5.5:7

**Deux formats de clip, rendus depuis les mêmes scènes, tous deux livrés.**

| Format | Taille | Rôle |
|---|---|---|
| **9:16** | 1080 × 1920 | **référence**, plein écran plateforme (TikTok, Reels, Shorts) |
| **5.5:7** | 1100 × 1400 (11:14) | **natif** : scènes **entières**, **rien de rogné** |

- Le **5.5:7 (11:14) est le format « tout visible »** : haut et bas restent dans une zone confortable,
  lisible sur un écran large. C'est aussi le format de la **Daily Deviation** (image forte, entière,
  titrée). C'est lui, et non le 4:5, qui est le format natif depuis la v8.2 (§0.2).
- Le 5.5:7 **ne rogne rien** : pas de recadrage, pas de panoramique ; au plus un **zoom lent ≤ 4 %**
  pour garder le mouvement.
- Le **4:5 et le 3:4 ne sont PAS des formats de livraison** : le 4:5 était le natif jusqu'à la v8.1,
  remplacé par le 5.5:7 à la demande de l'artiste ; le 3:4 reste un compromis sans avantage distinct.
  On ne les produit plus.
- Les **zones sûres sont recalculées pour chaque format** (§6) : ce qui est sûr en 9:16 ne l'est pas
  en 5.5:7.
- **Chaque format est contrôlé séparément** (§12) : dimensions, nombre d'images, noir, gel,
  lisibilité, interdits. Les rapports sont publiés **par format**.
- Le **teaser est en 9:16 uniquement** (§11).

---

## 6 — ZONES SÛRES, PAR FORMAT

Pixels carrés, 30 i/s. **Ne jamais étirer les personnages.**

### 6.1 Clip 9:16 — 1080 × 1920

- Aucun texte ni élément essentiel dans `y < 144` ni sous `y = 1574`.
- Éviter `x ≥ 910` entre `y = 960` et `1690` (commandes TikTok).
- Paroles centrées, largeur **mesurée ≤ 740 px**, dans une bande qui **ne traverse jamais le visage**.
  Bande nominale `y = 620 → 1340`. **Sur des sources 5.5:7 recadrées, le visage descend souvent
  jusqu'à `y ≈ 560` et le texte doit alors être descendu** : c'est la priorité « visage dégagé » qui
  s'applique, et l'écart doit être **écrit dans la fiche**.

### 6.2 Clip 5.5:7 — 1100 × 1400 (11:14 exact)

- Aucun texte ni élément essentiel dans `y < 100` ni sous `y = 1300`.
- Éviter `x ≥ 930` dans la moitié centrale (`y = 700 → 1200`) si la plateforme superpose des
  commandes.
- Paroles centrées, largeur mesurée ≤ **740 px**, bande nominale `y = 520 → 1140`, jamais sur le
  visage (position réelle sous le menton, §6.4).
- **Consigner dans la fiche** les bornes réellement utilisées pour ce format.

### 6.3 Commun aux deux formats

- Aucun drapeau, QR, coordonnées, lien ou logo. Tenues fermées, personnages fictifs.
- Le badge et le cercle de progression ne doivent **jamais** passer sous l'interface de la
  plateforme : les rentrer dans la zone sûre, **au format près**.

### 6.4 Placement sous le visage

- Relever pour chaque scène la **boîte des visages** (fraction de l'image 5.5:7), la vérifier sur une planche,
  puis suivre cette boîte pendant le mouvement de caméra.
- Placer le bloc **sous le menton le plus bas** visible pendant le vers, transitions comprises, avec au moins
  40 px d'écart. Si ça ne tient pas dans la zone sûre, réduire la taille, jamais couvrir le visage.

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
- **Avancement naturel** : la largeur d'un vers se mesure sur les glyphes réels **rotatés**,
  mais l'espacement entre glyphes reste l'avance naturelle de la police — **jamais un trou au
  milieu d'un mot**.
- **Taille ×2** : `SIZE_GAIN = 2.0`, base `66 × 2 = 132 px`.
- **Échelle d'auto-ajustement** : `176 → 160 → 146 → 132 → 116 → 100 → 86 → 74 → 64 → 56 → 48 px`, on garde
  la plus grande taille qui tient. Un vers court peut donc dépasser la base de 132 px.
- **Ligne** : couper à 724 px, puis **mesurer les lettres réelles tournées** : 740 px au plus, sinon taille
  inférieure. (La formule prudente `(740 - 28 × taille/66) / 1,06` de la v8.0 laissait 60 px inutilisés.)
  Un vers qui ne tient pas en **5 lignes** passe à la taille inférieure.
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
  Choisir la paire qui maximise `min(s_P10, s_P90)`. Comme le halo est l'opposé de l'encre, la
  séparation reste élevée même sur un fond bicolore ; un fond uni sombre ou clair n'est qu'un cas
  particulier.
- **Piège de composition** : le remplissage doit être posé **par-dessus** le halo (alpha-over).
  Une addition `halo*a + fill*mask` donne un centre délavé, souvent blanc : le texte devient
  illisible sur fond clair et on croit que c'est un problème d'encre alors que c'est un problème
  d'assemblage.
- Consigner, par vers : luminance mesurée (moyenne, P10, P25, P90), encre, halo, contraste
  encre↔halo, **séparation P10/P90**, contraste glyphe↔fond au percentile 25. Annoncer ce dernier
  **même quand il est inférieur à 4,5:1**.

### 7.3 Halo solide — le correctif « les paroles se fondent dans le décor »

Un halo flou de 4 px ne sépare pas un texte crème d'un décor crème. Le halo doit être **opaque et
épais** :

1. **Dilatation** du masque de glyphes (`MaxFilter`, diamètre ≈ 15 px) ;
2. **Flou large** (`GaussianBlur`, rayon ≈ `max(14, 0,24 × taille)`) ;
3. **Seuil dur** (`> 12` → 255, sinon 0) pour obtenir un contour **solide**, pas un dégradé ;
4. Poser le halo **sous** le remplissage ;
5. **Performance** : appliquer les trois opérations sur la **boîte englobante des glyphes**
   (plus une marge `rayon + 20`), puis recoller. Traiter 1080×1920 par image rend le clip
   inutilement long sans changer le résultat.

Vérification : sur une frame témoin, le halo doit former un anneau **continu** autour des glyphes,
y compris entre deux lettres proches.

### 7.4 Animation, sans saccade

- Ondulation verticale sinusoïdale lente, dérive horizontale douce, apparition et disparition
  progressives (12 % d'entrée, 10 % de sortie).
- Aucune transition au milieu d'une syllabe ; ne jamais effacer un mot encore chanté.
- Pas de saut, pas de clignotement, pas de déformation des glyphes.

### 7.5 Traduction à l'écran

- Tout vers contenant une langue étrangère que l'on sait traduire porte sa **traduction française dessous**,
  plus petite (environ 65 % de la taille), dans le **même halo**.
- Une couleur réservée à la traduction : or sur halo sombre, vermillon sur halo clair ; contraste mesuré ≥ 4,5:1.
- **Ne jamais inventer un sens** : un mot dont le sens n'est pas confirmé reste tel que chanté et il est signalé.
- Corriger l'orthographe du LRC (encodage cassé, mots collés) et **lister les corrections**.

---

## 8 — MOUVEMENT : VIVANT MAIS SANS VOILE

- L'image vit, **la parole reste nette** : aucun flou, assombrissement ou plaque sur les paroles.
- **9:16** : préparer chaque image agrandie (1536 × 1920) puis glisser une fenêtre de 1080 px ;
  alterner quatre trajectoires douces, amplitude ≤ 10 %.
- **5.5:7** : image entière, **zoom lent ≤ 4 %** (donc un recadrage de 4 % au plus), pas de
  panoramique.
- **Jamais de bord noir**, jamais d'étirement.
- Transitions courtes **entre fonds uniquement**, avant le calque des paroles.
- Grain et vignette facultatifs, jamais sur les mots. Relever les gels mesurés, sans prétendre
  « zéro gel » avant mesure. Un `freezedetect` à `-33 dB` sur une carte finale lente est un **faux
  positif** : contrôler à `-70 dB` et mesurer la différence entre deux frames consécutives avant
  de déclarer un gel.

---

## 9 — COUVERTURES 100 % IA

**Toute cover est générée entièrement par l'IA, écritures comprises.** Cela vaut pour la cover
verticale **et** pour la cover carrée (qui sert de pochette **si le MP3 est livré**).

- Le prompt **demande explicitement le texte** : titre exact, artiste exact et « WTBW », avec
  l'orthographe, les accents et la casse voulus. On écrit les lettres une par une dans le prompt.
- Le texte doit être **lisible, correctement orthographié et bien placé**. Un accent manquant rend
  la cover **non conforme**.
- Vérifier **à 1:1**, zoom sur le lettrage : orthographe du titre et de l'artiste, aucune lettre
  parasite, aucun filigrane non demandé. Le visage reste dégagé.
- **Régénération obligatoire** si le texte est faux. On ne « répare » pas en collant un texte propre
  par-dessus : ce serait une cover mixte.
- **Aucun crédit technique dans une cover** : ni beatmaker, ni producteur, ni plateforme.

---

## 10 — INTRO, OUTRO, BADGE ANIMÉ ET HABILLAGE WTBW

- **Intro** : entre 0 et le premier vers seulement ; titre et artiste exacts, ouverture élégante.
  **Si l'audio commence par un crédit parlé, on n'écrit rien** : l'intro visuelle reste muette,
  **badge compris**, jusqu'au premier vers. La règle se déduit de la carte des vers, dans le code.
- **Outro** : 5,00 s après le morceau ; carte `MERCI · WTBW`, titre et artiste. **Rien d'autre.**
- **Badge animé** (haut de l'écran) :
  - **Même police gestuelle que les paroles** (Caveat 700) et **même écriture chaotique bornée** :
    rotation ± 3°, échelle 0,96 → 1,04, décalage vertical de quelques pixels.
  - **Même animation** que les paroles : ondulation verticale lente, dérive horizontale douce,
    apparition/disparition progressives. **Pas de texte fixe.**
  - **Alternance** : `<ARTISTE>` ↔ `WTBW`, un seul texte visible à la fois, **fondu croisé** (pas de
    superposition). Si l'artiste n'est **pas confirmé**, alterner `WTBW` ↔ `<TITRE>` ; jamais de
    nom inventé.
  - **Même habillage que les paroles, pas un texte brut.** Le badge passe par le **même peintre**
    que les paroles : encre choisie **sur la luminance mesurée sous ses propres glyphes** (P10/P90,
    §7.2), halo **opposé et solide épais** (§7.3), remplissage posé **par-dessus** (alpha-over).
    Un badge en encre fixe (toujours crème, halo fin) est **non conforme** : il ne ressemble pas aux
    paroles.
  - Opacité ≤ 0,78, jamais sur le visage ni sur les paroles.
- **Barre de progression circulaire — obligatoire par défaut** (médaille ensō, validée par l'artiste
  en production ; §0.1 et §15). Le filet droit des versions antérieures n'est plus qu'un repli sur
  demande explicite contraire (§2), jamais un défaut.
  - **Forme** : un cercle tracé d'un coup de pinceau (ensō) — bord légèrement irrégulier, aucun
    trait géométrique parfait — avec une **piste fine** en permanence et un **arc colorié** dont la
    longueur suit la progression réelle `t / durée audio` (durée **décodée**, pas celle du LRC) :
    vide au début, fermé à la fin du morceau, plein pendant l'outro.
  - **Tête de lecture** : un petit cœur posé sur le tracé, dont la taille suit l'enveloppe et les
    coups réels de l'audio (il bat avec la musique), avec son propre halo solide derrière.
  - **Centre** : le **badge animé** ci-dessus, dans un disque de **halo solide opaque** — le même
    peintre que les paroles (§7.2/§7.3) : encre choisie sur la luminance mesurée sous la médaille
    (P10/P90), remplissage par-dessus. Un titre long tient sur **deux lignes** dans la médaille
    pour rester lisible ; jamais un texte écrasé en une ligne minuscule.
  - **Couleur du trait** : un dégradé chaud le long du cercle, décliné selon la paire encre/halo
    choisie pour le plan (jamais une couleur fixe imposée sur un fond incompatible).
  - **Tailles de référence du moteur** : 9:16 — centre (192, 292), rayon 112 ; 5.5:7 — centre
    (175, 226), rayon 100. À recalculer proportionnellement si un format change, et à consigner
    dans la fiche.
  - **Zone et visage** : la médaille entière reste dans la **zone sûre du format** (§6) et ne mord
    jamais sur un visage — la caméra se décale si une boîte de visage (§6.4) touche la médaille.
  - **Contrôle** : l'**angle réel colorié** est mesuré sur les frames rendues et comparé à l'angle
    attendu à plusieurs instants (§12.3) ; l'écart est consigné par format.
- **Clochette** : courte, vectorielle, sans bruitage ; jamais sur une syllabe ou un visage.

---

## 11 — TEASER : UN SEUL, 10,00 SECONDES, 9:16

- **Une seule vidéo teaser, 10,00 s exactes = 300 frames**, **1080 × 1920**, 30 i/s. Le teaser vit
  sur les plateformes pleine écran : **pas de version 5.5:7**.
- Utiliser un **extrait réel du maître** qui reprend le refrain. Noter les bornes source et dire si
  elles sont incertaines.
- Si 10,00 s strictes coupent une syllabe, choisir le meilleur compromis et **le signaler**.
- Même moteur de paroles, même badge, **même interdiction de crédit** que le clip.

---

## 12 — ENCODAGE, MP3 (OPTION) ET CONTRÔLES

### 12.1 Vidéo — les deux formats

H.264 `libx264`, `yuv420p`, pixels carrés, 30 i/s, BT.709, `+faststart`, `moov` avant `mdat`.

- **9:16** : 1080 × 1920, images = `ceil((durée audio + 5,00) × 30)`.
- **5.5:7** : 1100 × 1400, même nombre d'images et même audio.
- **Une seule compression** : essayer le réglage sur 12 s, comparer à 100 % à l'œil, puis rendre directement
  avec. Repère : `preset slow`, `tune animation`, `crf 27`, audio 256 kb/s.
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

### 12.3 Contrôles réels — **par format**

- Durée, dimensions, frames, cadence, codecs, pour **chacun des deux clips**.
- **Teaser : 300 frames.**
- `blackdetect=d=0.05:pix_th=0.10`, puis la même mesure avec `pic_th=0.98`. (`pix_th=0.98` signale presque
  toute la vidéo : faux positif.)
- `freezedetect` : au seuil par défaut **et** à `-70 dB` ; mesurer la différence entre frames
  consécutives avant de conclure.
- `ebur128` : LUFS, LRA, crête vraie pour chaque clip, le teaser et (si livré) le MP3.
- Planche de tous les plans ; crops 1:1 des covers ; vérifier l'orthographe de **chaque vers**.
- Vérifier la **largeur maximale mesurée** des paroles, pas seulement à l'œil.
- Vérifier le **halo** : sur une frame témoin, l'anneau est continu et la séparation mesurée est
  consignée par vers.
- **Relire le clip rendu, pas la maquette** : OCR d'une image par vers, comparée au texte attendu ; une image
  toutes les 0,4 s dans l'intro et dans chaque crédit parlé, où **aucun texte** n'est toléré.
- **Son** : corrélation avec le maître et décalage en millisecondes, pour chaque vidéo.
- **Progression** : angle réellement colorié, mesuré sur des images du clip.
- **Un contrôle qui ne peut pas échouer ne compte pas** : chaque script sort en code 1 en cas d'écart.
- **Scanner les interdits** de la §3 sur chaque livrable et publier le rapport.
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
3. **Clips (9:16 + 5.5:7), teaser (9:16) et covers** : fichiers, différences, choix provisoire.
   Le **MP3 seulement si l'option `MP3_DELIVERY` est activée**.
4. **Innovation** : laquelle a été annoncée, comment elle a été vérifiée, et **ce qui a échoué**.
5. **Covers** : confirmer pour chacune que le lettrage est généré dans l'image, ou le dire.
6. **Crédits interdits** : rapport du scanner (nombre d'occurrences par fichier) **et** résultat du
   test à l'envers qui prouve que le scanner fonctionne.
7. **Déclaration IA** : visuels oui/non, provenance audio, traitements réellement effectués.
8. **Contrôles réels** : durées, images, audio, noir, gel, faststart, typographie, zones sûres ;
   distinguer **non mesuré / défaut / conforme**.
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
  pour les réseaux (pas de son). C'est l'équivalent d'une « deviation animée » : un extrait qui se
  répète, lisible sans audio.
- **Pourquoi :** le refrain est la partie la plus reconnaissable ; une boucle muette sert de carte de
  visite quand il n'y a pas de son (fil, messagerie, galerie).
- **Réglages :** 540 × 960, 20 i/s, 80 images, palette limitée (256 couleurs), léger
  (`< 8 Mo`), **aucun crédit technique**, même moteur de paroles que le clip, halo solide conservé.
- **Bornes :** les mêmes que le teaser (extrait réel du refrain). Si 4,00 s coupent une syllabe,
  choisir le meilleur compromis et **le signaler**.
- **Vérification :** 80 images exactement, boucle sans saccade (première ≈ dernière), lisibilité
  contrôlée sur 3 images, scanner des interdits appliqué au fichier GIF.
- **Défauts à éviter :** GIF trop lourd ; couleurs dégradées qui font baver le texte ; boucle qui
  saute à la jointure ; paroles recadrées en 16:9.

### 14.2 Autres options proposées (drapeaux séparés)

- **`MP3_DELIVERY` — MP3 320 kb/s** (anciennement obligatoire) : le produit et le tagge
  (`TIT2`, `TALB`, `APIC`, rien d'autre). Désactivé par défaut.
- **`MAKING_OF` — planche de fabrication** : une image verticale 1080 × 1500 assemblant l'ancre, les
  20 scènes en miniature et le détail des réglages (police, taille, halo). Utile pour publier le
  « comment c'est fait ». Aucune parole sur cette planche, aucun crédit technique.
- **`ALT_GRADE` — version alternative** : un second rendu du clip avec un étalonnage différent
  (ex. « croquis », niveaux de gris, vignette forte), livré à part. Le clip principal reste
  inchangé et reste le livrable de référence.
- **`MOTION_COVER` — couverture animée** : une boucle de 5,00 s de la cover (lumière qui traverse,
  particules) pour les plateformes qui l'acceptent ; la cover fixe reste livrée elle aussi.

**Règle commune aux options :** une option activée produit un **livrable supplémentaire**, jamais un
remplacement ; elle est **consignée** dans la fiche (drapeau, fichiers, empreintes) et soumise aux
**mêmes contrôles** que le corps de la production (interdits, dimensions, lisibilité). Une option
refusée ne doit laisser **aucune trace** dans les livrables.

---

## 15 — RÉUTILISER L'EXISTANT : CHERCHER D'ABORD DANS LE DÉPÔT GITHUB

**Avant de créer quoi que ce soit, chercher dans le dépôt GitHub du projet ce qui a déjà été fait
et validé.** Le moteur de paroles, les scripts de rendu/contrôle, les polices, les prompts
versionnés et les productions antérieures y sont, et ils sont la référence — pas la mémoire de
l'agent, pas un moteur réinventé à chaque chanson.

### 15.1 Où chercher

- **Dépôt de référence** : `github.com/Stein500/lyric` (`Stein500/lyric`).
- **Racine du dépôt** : les sources des morceaux (audio + LRC/txt) et les **prompts universels
  versionnés** (`PROMPT_UNIVERSEL_v*.md`) — toujours prendre la version la plus récente.
- **Branches de production** (`arena/*-lyric`, `prod/*`, etc.) : chacune peut contenir un dossier
  `productions/<slug>/` complet — scripts du moteur (`moteur.py`, `rendre.py`,
  `construire_cartes.py`, `controler.py`, scanner des interdits), polices (`assets/fonts/`,
  Caveat 700), `verses_map.json`, `plans.json`, `visages.json`, `scene_plan.json`, rapports de
  contrôle (`qa/`), fiches et livraisons qui ont fait leurs preuves.
- Exemple types (à revérifier à chaque session, les branches évoluent) : le moteur « Nés Pour
  Briller » et ses descendants vivent dans les productions des branches `arena/*-lyric`
  (ex. `productions/wanyiyi` sur `arena/c406c32a-lyric` : halo solide opaque, encre P10/P90,
  badge et progression circulaire) ;
  les prompts v8.x y sont archivés à côté des productions qui les ont appliqués.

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
- noms du badge, cartes d'intro/outro au **titre exact** de la nouvelle chanson ;
- `construire_cartes.py` réécrit pour ce morceau (vers, refrains, plans) et exécuté ;
- bornes du teaser, boîtes de visages de **ses** scènes, formats de la version courante du prompt
  (ex. 5.5:7 depuis la v8.2, §5) ;
- compilation des scripts (`py_compile`) et **frames témoins** avant tout rendu long (§7.0).

### 15.4 Si rien n'existe

Si la recherche (§15.2) ne trouve ni moteur ni production réutilisable, le dire explicitement
dans la fiche, puis seulement repartir de zéro — en versionnant les nouveaux scripts dès le
premier tour (§13 : un script non versionné disparaît avec le bac à sable).

---

## ANNEXE — FICHE DE PRODUCTION (modèle)

```text
TITRE EXACT              : …
ARTISTE À L'ÉCRAN        : …
LANGUES                  : …
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif
PAROLES / HORODATAGES    : …
CRÉDITS INTERDITS        : liste des noms à ne jamais afficher (jamais recopiés dans les livrables)
FORMAT DES SCÈNES        : 5.5:7 — 1540×1960 (11:14 exact ; ou 924×1176 selon l'outil)
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE, ×2
POLICE / TAILLE          : Caveat 700 — base 132 px (SIZE_GAIN 2.0), 5 lignes max
IMAGES DE SCÈNES         : nombre, salves (ex. 20 en 2 × 10)
FORMATS DE LIVRAISON      : 9:16 (1080×1920) + 5.5:7 (1100×1400) — zones sûres : …
MOTEUR RÉUTILISÉ         : dépôt/branche source GitHub (§15) + adaptations faites avant rendu
PROGRESSION              : circulaire obligatoire (médaille ensō, §10) ; filet droit seulement sur demande explicite
INNOVATION               : … (annoncée dans INNOVATION.md AVANT génération)
ANIMATIONS DES PAROLES   : ondulation, dérive, fondu 12 %/10 %, halo solide
BADGE                    : WTBW animé — même police, même encre adaptative, même halo solide
STYLE ET PALETTE         : …
PERSONNAGE / ANCRE       : …
REFRAIN                  : début et fin source ; identifié / provisoire
TEASER (1 seul, 10,00 s) : 9:16 — [début, fin] source ; concept ; statut
COUVERTURES              : nombre, concepts, statut — 100 % IA texte compris (vérifié)
MP3                      : option MP3_DELIVERY = true/false ; frames ID3 ; empreinte
OPTIONS                  : REFRAIN_GIF / MAKING_OF / ALT_GRADE / MOTION_COVER = true/false
DOSSIER                  : productions/<slug>/
```

Dans l'habillage, écrire uniquement **WTBW**, sans développer automatiquement le sigle.
