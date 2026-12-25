# PROMPT UNIVERSEL DE PRODUCTION LYRICS — v8.5
## « CRÉDIT TECHNIQUE INTERDIT · 5:8 UNIQUE · CLIP + TEASER 5:8 · TEASER = REFRAIN ENTIER + SIGNATURE UNIQUE · UNE SEULE COVER · PAROLES ×2 · HALO SOLIDE · CERCLE DE PROGRESSION · TRADUCTION À L'ÉCRAN »

**Document autonome.** Ce prompt définit une méthode de création pour n'importe quelle chanson ;
aucun ancien prompt, fichier de production ou résultat antérieur n'est nécessaire pour le comprendre.
Les chiffres sont des consignes ou des objectifs, **pas des mesures prétendument obtenues**.

---

## RÉSUMÉ DES LIVRABLES (v8.5)

| Livrable | Format | Obligatoire |
|---|---|---|
| **Clip 5:8** | 1100 × 1760, 30 i/s | **oui** (format unique, règle artiste) |
| **Teaser** | 1100 × 1760, **durée = refrain entier** (30 i/s) | **oui**, 5:8, signature unique |
| **Cover** | verticale 5:8, 1100 × 1760 | **oui**, **une seule**, 100 % IA |
| **MP3 320 kb/s** | — | **non** (option `MP3_DELIVERY`) |
| GIF du refrain, making-of, version alternative, cover animée | — | **non** (options, §13) |

**Plus aucun 9:16 ni 4:5** : règle de l'artiste, valable pour toutes les productions à partir de la
v8.4. Scènes générées en **5:8 natif 1375 × 2200** (ancre comprise). Aucun crédit technique, nulle part.

---

## 0 — CE QUI CHANGE

### 0.1 Depuis la v8.0 (production « Wanyiyi »)

1. **Traduction à l'écran** (§7.5) : chaque vers en langue étrangère porte sa traduction, dans le même halo.
2. **Progression circulaire** (§10) : un cercle tracé au pinceau remplace le filet droit, badge au centre.
3. **Paroles encore plus grosses** (§7.1) : la plus grande taille qui tient, de 176 à 48 px, largeur
   **re-mesurée sur les lettres réelles** et toujours ≤ 740 px.
4. **Texte placé sous le menton** (§6.4) : zones de visage relevées pour chaque scène, puis position calculée.
5. **Des contrôles qui peuvent échouer** (§12.3) : relecture OCR de chaque vers dans le clip rendu, images
   des crédits parlés et de l'intro, angle réel du cercle, son comparé au maître.
6. **Encodage en une seule passe** (§12.1) : ne pas recompresser un clip déjà compressé.

### 0.2 Depuis la v7.7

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
5. **MP3 devenu option** (`MP3_DELIVERY`).
6. **La règle absolue ne bouge pas : un crédit technique ne sort JAMAIS** (écran, tags, octets, noms
   de fichiers). Elle prime sur toute envie de « rendre hommage ».

### 0.3 Depuis la v8.3 — **règle de l'artiste** (production « Metal Alchemist »)

Ces décisions **remplacent** les choix contraires des versions antérieures (notamment §0.2-5, §5, §9
et §11 de la v8.3) et sont **obligatoires** pour toute production future :

1. **Un seul format vidéo : le 5:8** (1100 × 1760). Le clip complet **et** le teaser sortent en 5:8,
   depuis des **scènes natives 5:8** (1375 × 2200). **Plus aucun 9:16, plus aucun 4:5** : pas de
   second format, pas de « référence plein écran » séparée, pas de recadrage.
2. **Une seule cover**, verticale 5:8, **100 % IA**. Fini les paires verticale + carrée : un
   livrable de cover, pas deux.
3. **Salves d'images** : une salve = un tour de génération, **10 images maximum par salve**. On
   annonce chaque salve (« salve A livrée, salve B au prochain tour ») et on ne livre jamais 9 sur 10
   en silence.
4. **Style : carte blanche possible.** Si l'artiste laisse le style libre, il est **choisi, puis
   consigné dans `production.json` avant la première génération** — et il reste constant sur toutes
   les scènes, la cover comprise.
5. **Leçons de production** (§12.3, §4) : le contrôle de la progression circulaire se fait par
   reconnaissance de forme (position réelle de la tête du cercle) ; les images de contrôle se
   vérifient sur **planches contact** (les extractions `-ss` à la seconde près sont faillibles au
   point limite) ; les boîtes de visages se mesurent sur **planche à grille 10 %** ; dès la
   génération, **placer les visages hors du quadrant haut-gauche** (la médaille ensō y vit) et
   **hors du tiers gauche** quand c'est possible.
6. **La règle absolue ne bouge toujours pas : un crédit technique ne sort JAMAIS.**

---

### 0.4 Depuis la v8.4 — **règle teaser** (règle de l'artiste)

1. **Le teaser reprend le refrain EN ENTIER.** Fini l'extrait figé de 10,00 s : les bornes du
   teaser sont **le bloc contigu de vers marqués `refrain`** dans la carte des vers, de la première
   à la dernière. Durée du teaser = durée de ce bloc ; nombre d'images = `ceil(durée × 30)`.
   Si le refrain fait 8 s, le teaser fait 8 s ; s'il fait 15 s, 15 s. **Aucun vers du refrain
   n'est roché** et le teaser ne déborde pas sur les couplets.
2. **Le teaser porte une SIGNATURE UNIQUE.** « Un extrait bien rendu » ne suffit pas : le teaser
   doit contenir **un élément fort qui n'existe dans aucun autre livrable** (ni le clip, ni la
   cover) — annoncé **avant** génération, visible à l'écran, vérifié sur frames, consigné dans la
   fiche (`signature_teaser`). Exemples : typographie cinétique calée sur les frappes du refrain ;
   transmutation inversée (l'or remonte en plomb quand le cercle tourne à l'envers) ; zoom qui se
   referme dans l'ensō de la médaille à la dernière seconde ; révélation du visuel final par la
   lumière du cercle. Le reste du teaser reste conforme au corps du prompt.
3. La règle absolue (§3) et le format unique 5:8 (§5) ne bougent pas.

---

## 1 — DEUX QUESTIONS UNIQUEMENT AVANT DE GÉNÉRER

Vérifier les fichiers et indications déjà disponibles. Poser en un seul message, **uniquement si
l'information manque** :

1. **Combien d'images de scènes veux-tu générer pour le clip ?** (ancre comprise ; la cover ne
   compte pas). Si l'artiste répond « 24 en trois salves », c'est **24 images, livrées en 3 salves
   de 10 + 10 + 4**, quelles que soient les limites techniques de l'outil : si l'outil plafonne à
   10 images par tour, on s'arrête et on annonce « salve X livrée, salve Y au prochain tour », on ne
   livre jamais une salve incomplète en silence.
2. **Quel style visuel veux-tu ?** (palette, univers, personnage, ou carte blanche — auquel cas on
   choisit et on **consigne** avant de générer).

Ne poser aucune autre question avant la génération. Ensuite, créer et avancer sans attendre
d'approbation supplémentaire.

**Choix fixés par défaut :** paroles défilantes animées et lisibles, **grosses (×2)** ; animations
variées ; progression circulaire ; badge animé ; vagues et étincelles ; transitions dynamiques ;
clochette visuelle courte sans bruitage ; stickers WTBW ; carte finale ; **clip complet en 5:8** ;
**un teaser qui reprend le refrain en entier, en 5:8, avec sa signature unique** ; **une seule cover 5:8**. Les images peuvent être réutilisées.
**Le MP3 n'est pas un livrable obligatoire.**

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
  `<Titre>*.ogg`, et non par son nom complet) ;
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

## 4 — RÉGLAGES 5:8 NATIFS

### 4.1 Génération

- **Toutes les scènes sont générées en 5:8**, ratio 0,625, résolution de travail **1375 × 2200**
  (ou tout couple dont le ratio est exactement 5:8, selon les ratios proposés par l'outil).
- Jamais « portrait 9:16 » dans un prompt de scène : c'est ce qui fait sortir des images qu'on
  devrait rogner. Les prompts contiennent explicitement `vertical 5:8 portrait composition`.
- L'ancre est générée dans le même format, sinon le contrôle de cohérence porte sur une autre
  géométrie que les scènes.
- **Normalisation** : chaque scène passe par un recadrage centré 5:8 exact puis resize Lanczos
  vers 1375 × 2200 (léger unsharp). **Aucun étirement, jamais.**
- **Placement des visages dès le prompt** : visages dans les **deux tiers centraux/droit**, jamais
  dans le quadrant haut-gauche (la médaille ensō y vit), le plus souvent possible à droite.

### 4.2 Le clip 5:8 : image native, fenêtre glissante

Le clip 5:8 est **1100 × 1760**. Une scène 1375 × 2200 couvre déjà la hauteur :

1. échelle `1760 / 2200 = 0,8` → image de **1100 × 1760** affichée au zoom 1,00 ; la marge horizontale
   naturelle de la source (275 px en largeur après mise à l'échelle) donne la fenêtre de travel ;
2. le mouvement est un **zoom lent ≤ 4 %** plus une dérive horizontale bornée : **aucun étirement**,
   on recadre, on ne déforme pas ;
3. on n'élargit jamais l'image par génération outpainting pendant le rendu : ce serait du contenu
   inventé, donc une fausse déclaration IA.

### 4.3 Ce que le 5:8 change vraiment

- Un seul format = **une seule géométrie de zones sûres** (§6), un seul rendu, un seul contrôle.
- Le 5:8 conserve **toute la hauteur** de la scène native ; la marge horizontale sert au mouvement.
- Placer le **visage haut** dans la scène (sinon il tombe sous la bande des paroles), réserver le
  bas de la scène au **torse** (c'est là que vivront les paroles).
- Vérifier les zones sûres **après** normalisation, sur planche, **par scène**.

---

## 5 — FORMAT DE LIVRAISON : 5:8 UNIQUEMENT

**Un seul format de clip, rendu depuis les scènes natives 5:8.** (Règle de l'artiste, §0.3.)

| Format | Taille | Rôle |
|---|---|---|
| **5:8** | 1100 × 1760 | **unique** : clip complet, teaser et cover sortent tous en 5:8 |

- Le **9:16 n'est plus un format de livraison**, ni le 4:5, ni le 3:4 : aucun compromis « plein
  écran plateforme » séparé. Si une plateforme recadre, elle recadre le 5:8 livré.
- **Zones sûres calculées une fois** (§6) et valables pour le clip, le teaser et la cover.
- **Le contrôle** (§12) porte sur les mêmes dimensions pour les trois livrables : 1100 × 1760.

---

## 6 — ZONES SÛRES, FORMAT 5:8 (1100 × 1760)

Pixels carrés, 30 i/s. **Ne jamais étirer les personnages.**

- Aucun texte ni élément essentiel dans `y < 110` ni sous `y = 1660`.
- **Quadrant haut-gauche réservé à la médaille ensō** (badge + progression circulaire, centre
  ≈ `x = 176, y = 230`, rayon ≈ 100 px + halo) : **aucun visage** ne doit mordre cette zone,
  à l'écran comme dans la scène source — sinon la caméra n'a plus de marge d'évitement.
- Paroles centrées, largeur **mesurée ≤ 740 px**, dans une bande qui **ne traverse jamais le
  visage** : le bloc est placé **sous le menton le plus bas** du vers, jamais au-dessus.
- Aucun drapeau, QR, coordonnées, lien ou logo. Tenues fermées, personnages fictifs.
- Le badge et la progression ne doivent **jamais** passer sous l'interface de la plateforme.

### 6.4 Placement sous le visage

- Relever pour chaque scène la **boîte des visages** (fraction de l'image 5:8), la **mesurer sur une
  planche à grille 10 %** (les détecteurs automatiques échouent sur les styles anime modernes :
  mesure manuelle sur planche validée), puis suivre cette boîte pendant le mouvement de caméra.
- Placer le bloc **sous le menton le plus bas** visible pendant le vers, transitions comprises, avec au moins
  40 px d'écart. Si ça ne tient pas dans la zone sûre, réduire la taille, jamais couvrir le visage.
- Le moteur doit **prévenir** quand la médaille touche une boîte de visage (`medaille_touche_visage`)
  et le rapport de rendu doit être vide. Sinon : **corriger l'image source** (régénérer avec le
  sujet déplacé), pas l'ordre des calques.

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
   (plus une marge `rayon + 20`), puis recoller. Traiter 1100 × 1760 par image rend le clip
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
- **Piège d'encodage** : lire le LRC dans son encodage réel (Windows-1252 fréquent) ; un LRC lu en
  UTF-8 produit des vers mojibake qui ne se voient qu'à l'écran.

---

## 8 — MOUVEMENT : VIVANT MAIS SANS VOILE

- L'image vit, **la parole reste nette** : aucun flou, assombrissement ou plaque sur les paroles.
- **5:8** : image native 1375 × 2200, **zoom lent ≤ 4 %** et dérive horizontale bornée ; pas de
  panoramique large.
- **Jamais de bord noir**, jamais d'étirement.
- Transitions courtes **entre fonds uniquement**, avant le calque des paroles.
- Grain et vignette facultatifs, jamais sur les mots. Relever les gels mesurés, sans prétendre
  « zéro gel » avant mesure. Un `freezedetect` à `-33 dB` sur une carte finale lente est un **faux
  positif** : contrôler à `-70 dB` et mesurer la différence entre deux frames consécutives avant
  de déclarer un gel.

---

## 9 — COUVERTURE UNIQUE 100 % IA

**La cover est unique et générée entièrement par l'IA** (règle de l'artiste, §0.3) : **une seule
image, verticale 5:8, 1100 × 1760**. Pas de paire verticale + carrée, pas de variante de secours
livrée « au cas où ».

- Deux variantes autorisées, **consignée dans la fiche** :
  - **Cover à lettrage** : le prompt **demande explicitement le texte** — titre exact, artiste exact
    et « WTBW », orthographe, accents et casse voulus, lettres décrites une par une. Le lettrage doit
    être **lisible, correctement orthographié et bien placé** ; un accent manquant rend la cover
    **non conforme**. Vérifier **à 1:1**, zoom sur le lettrage. **Régénération obligatoire** si le
    texte est faux — on ne « répare » jamais en collant un texte propre par-dessus (cover mixte).
  - **Cover sans texte du tout** : quand l'artiste à l'écran n'est **pas confirmé**, ou quand le
    lettrage IA n'est pas fiable (accents, encodage), la cover peut être **entièrement sans texte** ;
    c'est aussi une protection de la règle §3. La fiche mentionne alors `cover: sans texte`.
- Le style de la cover est **le style du clip** (même univers, même personnage, même palette).
- **Aucun crédit technique dans une cover** : ni beatmaker, ni producteur, ni plateforme.

---

## 10 — INTRO, OUTRO, BADGE ANIMÉ ET HABILLAGE WTBW

- **Intro** : entre 0 et le premier vers seulement ; titre et artiste exacts, ouverture élégante.
  **Si l'audio commence par un crédit parlé, on n'écrit rien** : l'intro visuelle reste muette,
  **badge compris**, jusqu'au premier vers. La règle se déduit de la carte des vers, dans le code.
- **Outro** : 5,00 s après le morceau ; carte `MERCI · WTBW`, titre et artiste. **Rien d'autre.**
- **Badge animé** (haut gauche de l'écran) :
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
- **Progression circulaire** : cercle tracé d'un coup de pinceau (ensō), vide au début, fermé à la fin du
  morceau, badge au centre, cœur qui bat sur le volume réel en tête de tracé, même halo que les paroles.
  Zone sûre, jamais sur un visage. Un filet droit reste possible si l'artiste le demande.
  **Contrôle** : la position de la tête du cercle est mesurée sur des frames extraites du rendu
  (reconnaissance de forme du cœur rouge) et comparée à `t / durée_morceau` ; tolérance ± 0,015.
- **Clochette** : courte, vectorielle, sans bruitage ; jamais sur une syllabe ou un visage.

---

## 11 — TEASER : UN SEUL, LE REFRAIN EN ENTIER, 5:8, SIGNATURE UNIQUE

- **Une seule vidéo teaser, 1100 × 1760, 30 i/s — le même format que le clip** (règle de
  l'artiste, §0.3). **Pas d'autre format de teaser.**
- **Le teaser reprend le refrain EN ENTIER** (règle de l'artiste, §0.4) : bornes = le bloc contigu
  de vers marqués `refrain` dans la carte des vers, de la première à la dernière ; nombre
  d'images = `ceil(durée du refrain × 30)`. **Aucune seconde fixe imposée** : la durée imposée
  est celle du refrain. Si le bloc `refrain` n'est pas contigu, prendre le bloc le plus long et
  **le signaler**.
- **SIGNATURE UNIQUE obligatoire** (§0.4) : un élément fort présent **uniquement** dans le teaser,
  annoncé avant génération, vérifié sur frames, consigné (`signature_teaser`). Le teaser n'est
  **jamais** un simple extrait du clip.
- Utiliser l'**extrait réel du maître** sur ces bornes exactes. Si l'audio commence ou finit au
  milieu d'un mot, décaler d'au plus une demi-mesure et **le signaler**.
- Même moteur de paroles, même badge, **même interdiction de crédit** que le clip.
- **Contrôle de la synchro paroles sur planche contact** (1 tuile par 15 frames, tuiles 5:8) :
  c'est la référence fiable — les extractions frame par frame `-ss` sont faillibles au point limite.
- **Contrôle de la signature** : frames dédiées montrant l'élément unique ; vérifier qu'il
  n'apparaît **ni dans le clip, ni dans la cover**.

---

## 12 — ENCODAGE, MP3 (OPTION) ET CONTRÔLES

### 12.1 Vidéo — le format unique

H.264 `libx264`, `yuv420p`, pixels carrés, 30 i/s, BT.709, `+faststart`, `moov` avant `mdat`.

- **5:8** : 1100 × 1760 ; clip = `ceil((durée audio + 5,00) × 30)` images ; teaser = `ceil((fin_refrain − début_refrain) × 30)` images (le refrain entier).
- **Une seule compression** : essayer le réglage sur 12 s, comparer à 100 % à l'œil, puis rendre directement
  avec. Repère : `preset slow`, `tune animation`, `crf 27` (clip) / `crf 23` (teaser), audio 256 kb/s.
- **Aucune métadonnée** : `-map_metadata -1`, `-map_chapters -1`, `handler_name` vidé, filtre des
  SEI retiré, `-fflags +bitexact`.
- Vérifier, remuxer en `-c copy -movflags +faststart` si nécessaire.

### 12.2 Audio / MP3 — **option, drapeau `MP3_DELIVERY` (défaut : `false`)**

Le MP3 **n'est pas un livrable obligatoire**. S'il est activé :

- Mesurer le maître réel : durée décodée, LUFS intégré, crête vraie, LRA, silences.
- Produire un **MP3 séparé** depuis le maître, sans changer le contenu musical.
- Export indicatif : 48 kHz, stéréo, MP3 CBR 320 kb/s, `-vn`.
- **Ne jamais recopier les tags du maître** : `-map_metadata -1`, puis `tags.delete()`, puis créer
  des tags ID3 propres. **Seuls** : titre, artiste, album, pochette APIC (la cover unique, recadrée
  carrée **pour le tag seulement**).
- **Aucun `TSSE`/`encoder` personnalisé, aucun `TCOM`, aucun `COMM`** : c'est par là que les crédits
  techniques entrent dans un fichier livré.
- Relire tous les tags après écriture et consigner la liste exacte.

### 12.3 Contrôles réels

- Durée, dimensions, frames, cadence, codecs, **pour le clip et le teaser** — le teaser compte les **frames du refrain entier**, jamais une durée fixe ; vérifier que le premier et le dernier vers du refrain sont **entiers** à l'écran (planche contact).
- `blackdetect=d=0.05:pix_th=0.10`, puis la même mesure avec `pic_th=0.98`. (`pix_th=0.98` signale presque
  toute la vidéo : faux positif.) **La planche contact peut montrer une tuile noire par artefact
  d'extraction au point limite : trancher sur blackdetect plein-scan + luminance des frames, pas sur
  la planche seule.**
- `freezedetect` : au seuil par défaut **et** à `-70 dB` ; mesurer la différence entre frames
  consécutives avant de conclure.
- `ebur128` : LUFS, LRA, crête vraie pour le clip, le teaser et (si livré) le MP3.
- Planche de **tous les plans** ; planche des **24+ scènes** en miniatures ; vérifier l'orthographe de
  **chaque vers**.
- Vérifier la **largeur maximale mesurée** des paroles, pas seulement à l'œil.
- Vérifier le **halo** : sur une frame témoin, l'anneau est continu et la séparation mesurée est
  consignée par vers.
- **Relire le clip rendu, pas la maquette** : OCR d'une image par vers, comparée au texte attendu ; une image
  toutes les 0,4 s dans l'intro et dans chaque crédit parlé, où **aucun texte** n'est toléré.
- **Son** : corrélation avec le maître et décalage en millisecondes, pour chaque vidéo ; **sondage
  borné** — jamais de fenêtre au-delà de la fin du fichier (corrélations NaN = faux échec).
- **Progression** : angle réellement colorié, mesuré sur des images du clip (§10).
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
  croire son état local.** Si le remote contient déjà un commit équivalent (workspace restauré sur
  le commit de base), comparer `git diff origin/<branche> HEAD` : si la diff ne contient que les
  changements attendus, pousser en `--force-with-lease` ; sinon réconcilier d'abord.
- Un fichier de travail ignoré (`.wav`, cache) disparaît aussi : prévoir sa reconstruction dans les
  scripts.
- Les scripts de build doivent être **versionnés**, sinon ils disparaissent avec le bac à sable.
- Si un gros fichier entre par erreur : `git reset --soft HEAD~1` puis re-commiter **sans** lui.
- Les fichiers > 50 Mo doivent être **signalés** dans la livraison.
- L'upload d'assets de Release peut être bloqué : repli sur le lien `raw` figé sur le SHA, en
  disant que le téléchargement HTTP n'a pas été testé.

À la livraison, dans cet ordre :

1. **Titre et artiste exacts.**
2. **Captions** et au plus **13 hashtags**.
3. **Clip 5:8, teaser 5:8 et cover unique** : fichiers, différences, choix provisoire.
   Le **MP3 seulement si l'option `MP3_DELIVERY` est activée**.
4. **Innovation** : laquelle a été annoncée, comment elle a été vérifiée, et **ce qui a échoué**.
5. **Cover** : confirmer que le lettrage est généré dans l'image, ou dire `sans texte`.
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
- **Réglages :** 550 × 880 (5:8), 20 i/s, 80 images, palette limitée (256 couleurs), léger
  (`< 8 Mo`), **aucun crédit technique**, même moteur de paroles que le clip, halo solide conservé.
- **Bornes :** le refrain entier (même bloc que le teaser). Si le GIF dépasse 8 Mo, tronquer au
  centre du refrain et **le signaler**.
- **Vérification :** 80 images exactement, boucle sans saccade (première ≈ dernière), lisibilité
  contrôlée sur 3 images, scanner des interdits appliqué au fichier GIF.
- **Défauts à éviter :** GIF trop lourd ; couleurs dégradées qui font baver le texte ; boucle qui
  saute à la jointure ; paroles recadrées.

### 14.2 Autres options proposées (drapeaux séparés)

- **`MP3_DELIVERY` — MP3 320 kb/s** (anciennement obligatoire) : le produit et le tagge
  (`TIT2`, `TALB`, `APIC`, rien d'autre). Désactivé par défaut.
- **`MAKING_OF` — planche de fabrication** : une image verticale 1100 × 1500 assemblant l'ancre, les
  scènes en miniature et le détail des réglages (police, taille, halo). Utile pour publier le
  « comment c'est fait ». Aucune parole sur cette planche, aucun crédit technique.
- **`ALT_GRADE` — version alternative** : un second rendu du clip avec un étalonnage différent
  (ex. « croquis », niveaux de gris, vignette forte), livré à part. Le clip principal reste
  inchangé et reste le livrable de référence.
- **`MOTION_COVER` — couverture animée** : une boucle de 5,00 s de la cover (lumière qui traverse,
  particules) pour les plateformes qui l'acceptent ; la cover fixe reste livrée elle aussi.
  **Toujours 5:8.**

**Règle commune aux options :** une option activée produit un **livrable supplémentaire**, jamais un
remplacement ; elle est **consignée** dans la fiche (drapeau, fichiers, empreintes) et soumise aux
**mêmes contrôles** que le corps de la production (interdits, dimensions, lisibilité). Une option
refusée ne doit laisser **aucune trace** dans les livrables.

---

## ANNEXE — FICHE DE PRODUCTION (modèle)

```text
TITRE EXACT              : …
ARTISTE À L'ÉCRAN        : … (si non confirmé : badge WTBW <-> TITRE, jamais de nom inventé)
LANGUES                  : …
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif
PAROLES / HORODATAGES    : … (encodage du LRC : …)
CRÉDITS INTERDITS        : liste des noms à ne jamais afficher (jamais recopiés dans les livrables)
FORMAT DES SCÈNES        : 5:8 — 1375×2200 natif
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE, ×2
POLICE / TAILLE          : Caveat 700 — base 132 px (SIZE_GAIN 2.0), 5 lignes max
IMAGES DE SCÈNES         : nombre, salves (ex. 24 en 10 + 10 + 4)
FORMAT DE LIVRAISON       : 5:8 (1100×1760) UNIQUEMENT — zones sûres : haut y<110, bas y>1660, quadrant haut-gauche médaille
STYLE                    : choisi (carte blanche autorisée) et consigné AVANT génération ; constant sur toutes les scènes
INNOVATION               : … (annoncée dans INNOVATION.md AVANT génération)
ANIMATIONS DES PAROLES   : ondulation, dérive, fondu 12 %/10 %, halo solide
BADGE                    : WTBW animé — même police, même encre adaptative, même halo solide
PERSONNAGE / ANCRE       : …
REFRAIN                  : début et fin source ; identifié / provisoire
TEASER (1 seul, refrain entier) : 5:8 — [début, fin du bloc refrain] ; SIGNATURE teaser : … ; statut
COVER (1 seule, 5:8)     : à lettrage / sans texte ; concept ; statut — 100 % IA
MP3                      : option MP3_DELIVERY = true/false ; frames ID3 ; empreinte
OPTIONS                  : REFRAIN_GIF / MAKING_OF / ALT_GRADE / MOTION_COVER = true/false
DOSSIER                  : productions/<slug>/
```

Dans l'habillage, écrire uniquement **WTBW**, sans développer automatiquement le sigle.
