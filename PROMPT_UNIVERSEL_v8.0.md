# PROMPT UNIVERSEL DE PRODUCTION LYRICS — v8.0
## « WTBW · CRÉDIT TECHNIQUE INTERDIT, 4:5 NATIF, PAROLES ×2, HALO SOLIDE, BADGE ANIMÉ »

**Document autonome.** Ce prompt définit une méthode de création pour n'importe quelle chanson ;
aucun ancien prompt, fichier de production ou résultat antérieur n'est nécessaire pour le comprendre.
Les chiffres sont des consignes ou des objectifs, **pas des mesures prétendument obtenues**.

> ### Ce qui remplace la v7.7 — cinq apports, tous nés de la production réelle
> 1. **Paroles ×2.** La demande explicite est « des paroles **deux fois plus grosses** que la
>    moyenne, stylées ». La base devient **132 px** au lieu de 66 px (`SIZE_GAIN = 2.0`), avec une
>    échelle `132 → 116 → 100 → 86 → 74 → 64 → 56 → 48 px`, **5 lignes maximum**, largeur mesurée
>    ≤ 740 px. La police est **Caveat 700** (gestuelle, manuscrite).
> 2. **Halo solide.** Le problème rencontré : les couleurs des paroles se fondaient dans celles
>    des décors. Le halo devient **quasi opaque** : dilatation + flou large + seuil dur. Le filtre
>    est appliqué sur la **boîte englobante des glyphes** (pas sur l'image entière) pour garder le
>    rendu rapide.
> 3. **Encre décidée sur les extrémités du fond.** On mesure la luminance **sous les glyphes
>    réels** aux **percentiles 10 et 90** (pas la moyenne). On choisit la paire encre/halo qui
>    maximise la **séparation** `max(contraste(encre,fond), contraste(halo,fond))` sur ces deux
>    extrémités. Comme le halo est l'opposé de l'encre, la séparation reste élevée même sur un fond
>    bicolore. La métrique est **consignée par vers**, même sous 4,5:1.
> 4. **Badge animé dans le même style.** Le badge WTBW en haut utilise la **même police gestuelle
>    et la même animation** que les paroles (rotation bornée, échelle, ondulation, fondu croisé),
>    pas un texte fixe.
> 5. **Règle absolue inchangée : un crédit technique ne sort JAMAIS** (écran, tags, octets, noms
>    de fichiers). Elle prime sur toute envie de « rendre hommage ».

---

## 0 — DEUX QUESTIONS UNIQUEMENT AVANT DE GÉNÉRER

Vérifier les fichiers et indications déjà disponibles. Poser en un seul message, **uniquement si
l'information manque** :

1. **Combien d'images de scènes veux-tu générer pour le clip ?** (ancre comprise ; les covers ne
   comptent pas). Si l'artiste répond « 20 en deux salves », c'est **20 images, livrées en 2 salves
   de 10**, quelles que soient les limites techniques de l'outil : si l'outil plafonne à 10 images
   par tour, on s'arrête et on annonce « salve A livrée, salve B au prochain tour », on ne livre
   jamais 9 sur 10 en silence.
2. **Quel style visuel veux-tu ?** (palette, univers, personnage, ou carte blanche).

Ne poser aucune autre question avant la génération. Ensuite, créer et avancer sans attendre
d'approbation supplémentaire.

**Choix fixés par défaut :** paroles défilantes animées et lisibles, **grosses (×2)** ; animations
variées ; filet de progression ; badge animé artiste ↔ WTBW ; vagues et étincelles ; transitions
dynamiques ; clochette visuelle courte sans bruitage ; stickers WTBW ; carte finale ; **clip complet
en 9:16 ET en 4:5** (§3bis) ; **un teaser de 10 s, en 9:16 uniquement** (§10) ; **au moins deux
covers**. Les images peuvent être réutilisées. **Le MP3 n'est plus un livrable obligatoire** :
c'est une option (drapeau `MP3_DELIVERY`, §11).

**Innovations optionnelles (§13) : tout est à `false` par défaut.** Elles ne s'activent que sur
demande explicite, produisent un livrable **supplémentaire** et ne remplacent jamais le livrable de
référence.

---

## 1 — HIÉRARCHIE DES DÉCISIONS

1. Demande explicite actuelle de l'artiste.
2. Sources et choix fournis pour ce morceau.
3. Choix par défaut de la section 0.
4. Le présent document.

**Priorités :** exactitude des mots et du sens > contenu musical du maître > lisibilité et visage
dégagé > synchronisation > esthétique > ornements.

Distinguer **proposé / généré / validé / rendu / contrôlé / livré**. Ne jamais inventer un fichier,
une mesure, une validation, un push ou un SHA.

---

## 2 — RÈGLE ABSOLUE : AUCUN CRÉDIT TECHNIQUE À L'ÉCRAN

> **Un nom de beatmaker, de producteur, d'ingénieur du son, de studio, de plateforme ou de
> distributeur ne doit jamais apparaître dans un livrable.** Ni à l'écran, ni dans les métadonnées,
> ni dans un nom de fichier. Cette règle prime sur toute envie de « rendre hommage » ou de
> « créditer correctement ».

### 2.1 Les cinq endroits à contrôler

| Endroit | Ce qu'on vérifie | Comment |
|---|---|---|
| **Texte à l'écran** | aucun vers, badge, sticker, carte finale, générique | inspection des frames + liste des textes autorisés |
| **Métadonnées conteneur** | `encoder`, `handler_name`, `comment`, `title`, `artist`, `album` | `ffmpeg -i` et lecture brute |
| **Tags audio** | ID3 `TIT2`, `TPE1`, `TALB`, `TCOM`, `TSSE`, `COMM`, `APIC` | `mutagen` |
| **Octets bruts** | chaînes résiduelles du muxer, texte EXIF du JPEG | recherche binaire insensible à la casse |
| **Nom du fichier livré** | `clip-*`, `teaser-*`, `*.mp3`, `cover-*` | liste blanche de noms |

### 2.2 Le piège n° 1 : le premier « vers »

Beaucoup de LRC commencent par un crédit dit en intro (« <nom> beat wê », « <nom> on the beat »).
**Ce n'est pas une parole chantée : c'est un crédit.** On ne l'affiche donc jamais.

- On le conserve dans `verses_map.json` avec `disponible: true` mais `texte_affiche: null` et
  `masque: "credit_technique"` — la donnée reste exacte, l'écran reste propre.
- Le filtre est appliqué **au rendu**, pas seulement à l'écriture de la carte : un filtre dans la
  documentation que le rendu ignore ne protège de rien.
- Après rendu, on vérifie sur des frames du début **qu'aucun texte n'apparaît** pendant ce passage.

### 2.3 Le piège n° 2 : hériter du nom du maître

Le nom du fichier source peut contenir le crédit. On ne le recopie **nulle part** :

- pas dans le nom du MP3 livré ;
- pas dans un tag `TCOMM` ou `TIT2` ;
- pas dans la documentation de production (script qui retrouve la source par **motif**,
  `Wadjaya - Gbètéché Vivi*`, et non par son nom complet) ;
- pas dans un chemin de dossier livré.

### 2.4 Vérification obligatoire, chiffrée et publiée

Écrire un script qui, pour chaque livrable :

1. lit **tous les octets** et compte les occurrences (insensible à la casse) ;
2. lit les **métadonnées** conteneur et les **tags** ;
3. vérifie le **nom du fichier** ;
4. écrit un rapport JSON et **sort en code 1** si une occurrence existe.

Le script doit être **testé à l'envers** : on lui donne un mot réellement présent dans les fichiers
(par exemple le nom de l'artiste) et on vérifie qu'il trouve quelque chose. Un détecteur qui ne
détecte rien ne prouve rien. On publie les deux résultats : le mot interdit (0 occurrence) et le
test de contrôle (n occurrences trouvées).

### 2.5 Si le mot apparaît quand même

On **régénère** le livrable concerné après correction de la source du problème (texte, tag, nom).
On ne « masque » pas une frame fautive, on ne rogne pas, on ne corrige pas une image à la main.
Et on le dit : « la version précédente contenait X, elle est remplacée par Y ».

---

## 3 — RÉGLAGES 4:5 NATIFS

### 3.1 Génération

- **Toutes les scènes sont générées en 4:5**, ratio 0,8, résolution de travail **1080 × 1350**
  (ou 928 × 1152 selon l'outil : le ratio doit être exactement 4:5).
- Jamais « portrait 9:16 » dans un prompt de scène : c'est ce qui fait sortir des images 1080×1920
  qu'on est obligé de recadrer deux fois.
- Les prompts contiennent explicitement : `vertical 4:5 portrait format`.
- L'ancre est générée dans le même format, sinon le contrôle de cohérence porte sur une autre
  géométrie que les scènes.

### 3.2 Passage au 9:16 sans déformation

Le clip final est **1080 × 1920**. Une image 4:5 agrandie à la largeur 1080 ne fait que 1350 px de
haut : insuffisant. Donc :

1. on **couvre** la hauteur : échelle `1920 / 1350 = 1,422` → image de **1536 × 1920** ;
2. on fait glisser une **fenêtre de 1080 de large** dans ces 1536 px : marge horizontale de
   **±228 px**, ce qui suffit largement pour une trajectoire douce ;
3. **aucun étirement** : l'échelle est uniforme. On recadre, on ne déforme pas.
4. On n'élargit jamais l'image par génération outpainting pendant le rendu : ce serait du contenu
   inventé, donc une fausse déclaration IA.

### 3.3 Zones utiles après recadrage

Le recadrage 4:5 → 9:16 **perd du haut et du bas**. Conséquences à anticiper :

- placer le **visage haut** dans le 4:5, sinon il tombe hors cadre ;
- réserver le bas du 4:5 au **torse** : c'est là que vivront les paroles ;
- vérifier les zones sûres **après** recadrage, pas avant.

---

## 3bis — FORMATS DE LIVRAISON : 9:16 ET 4:5

**Deux formats de clip, rendus depuis les mêmes scènes, tous deux livrés.**

| Format | Taille | Rôle |
|---|---|---|
| **9:16** | 1080 × 1920 | **référence**, plein écran plateforme (TikTok, Reels, Shorts) |
| **4:5** | 1080 × 1350 | **natif** : les scènes sont utilisées **entières**, **rien de rogné** |

- Le **4:5 est le format « tout visible »** : haut et bas restent dans une zone confortable,
  lisible sur un écran large. C'est aussi le format de la **Daily Deviation** (image forte, entière,
  titrée).
- Le 4:5 **ne rogne rien** : pas de recadrage, pas de panoramique ; au plus un **zoom lent ≤ 4 %**
  pour garder le mouvement.
- Le **3:4 n'est PAS un format de livraison** : compromis sans avantage distinct (ni plein écran,
  ni natif), peu standard. On ne le produit pas.
- Les **zones sûres sont recalculées pour chaque format** (badge, filet de progression, bande de
  paroles) : ce qui est sûr en 9:16 ne l'est pas en 4:5.
- **Chaque format est contrôlé séparément** : dimensions, nombre d'images, noir, gel, lisibilité,
  interdits. Les rapports sont publiés **par format**.
- Le **teaser est en 9:16 uniquement** (§10).

---

## 4 — FICHE DE PRODUCTION

```text
TITRE EXACT              : …
ARTISTE À L'ÉCRAN        : …
LANGUES                  : …
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif
PAROLES / HORODATAGES    : …
CRÉDITS INTERDITS        : liste des noms à ne jamais afficher (jamais recopiés dans les livrables)
FORMAT DES SCÈNES        : 4:5 — 1080×1350 (ou 928×1152)
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE, ×2
POLICE / TAILLE          : Caveat 700 — base 132 px (SIZE_GAIN 2.0), 5 lignes max
IMAGES DE SCÈNES         : nombre, salves (ex. 20 en 2 × 10)
INNOVATION               : … (annoncée dans INNOVATION.md AVANT génération)
ANIMATIONS DES PAROLES   : ondulation, dérive, fondu 12 %/10 %, halo solide
BADGE                    : WTBW animé (même police, même animation)
STYLE ET PALETTE         : …
PERSONNAGE / ANCRE       : …
REFRAIN                  : début et fin source ; identifié / provisoire
TEASER (1 seul, 10,00 s) : [début, fin] source ; concept ; statut
COUVERTURES              : nombre, concepts, statut — 100 % IA texte compris (vérifié)
DOSSIER                  : productions/<slug>/
```

Dans l'habillage, écrire uniquement **WTBW**, sans développer automatiquement le sigle.

---

## 5 — SOURCES, CALAGE ET CARTE DES VERS

- Utiliser le maître de l'artiste : **aucune voix, musique ou bruitage générés**. Conserver les
  originaux. Tout réencodage est un traitement à déclarer.
- Retrouver la source **par motif** (`<Artiste> - <Titre>*`) et ne jamais recopier son nom complet
  dans un livrable.
- Conserver accents, apostrophes, ponctuation. Les fins ne sont pas forcément les débuts suivants :
  contrôler syllabes tenues et respirations. Fin inconnue ⇒ `null`, calage `provisoire`.
- Générer `verses_map.json` (`i`, `debut_source`, `fin`, `texte_source`, `texte_affiche`, `masque`,
  `image`, `scene`, `disponible`, `reprise`, `statut_controle`) puis `CARTE-VERS.md`.
- `disponible` est **recalculé depuis les fichiers réels**, jamais supposé.
- Les trous du LRC (passages chantés sans ligne) sont **signalés**, pas comblés par invention.
- Le clip dure la **durée décodée mesurée + 5,00 s** de carte finale, sauf accord différent.

---

## 6 — FORMAT ET ZONES SÛRES

**1080 × 1920**, 9:16, pixels carrés, 30 i/s. Ne pas étirer les personnages.

- Aucun texte ni élément essentiel dans `y < 144` ni sous `y = 1574`.
- Éviter `x ≥ 910` entre `y = 960` et `1690` (commandes TikTok).
- Paroles centrées, largeur **mesurée ≤ 740 px**, dans une bande qui **ne traverse jamais le visage**.
  La bande nominale est `y = 620 → 1340`. **Sur des sources 4:5 recadrées, le visage descend
  souvent jusqu'à `y ≈ 560` et le texte doit alors être descendu** : c'est la priorité « visage
  dégagé » qui s'applique, et l'écart doit être **écrit dans la fiche**, pas subi en silence.
- Aucun drapeau, QR, coordonnées, lien ou logo. Tenues fermées, personnages fictifs.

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
- **Échelle d'auto-ajustement** : `132 → 116 → 100 → 86 → 74 → 64 → 56 → 48 px`.
- **Ligne** : la largeur maximale d'une ligne se calcule comme
  `largeur_ligne = (740 - 28 × taille/66) / 1,06` ; un vers qui ne tient pas en **5 lignes** passe
  à la taille inférieure.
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
3. **Seuil dur** (`> 12` → 255, sinon 0) pour obtenir un contour **solide**, pas un dégradé.
4. Poser le halo **sous** le remplissage.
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

---

## 8 — MOUVEMENT : VIVANT MAIS SANS VOILE

- L'image vit, **la parole reste nette** : aucun flou, assombrissement ou plaque sur les paroles.
- Préparer chaque image agrandie puis glisser une fenêtre ; alterner quatre trajectoires douces,
  amplitude ≤ 10 %, zoom lent ≤ 4 %, jamais de bord noir.
- Transitions courtes **entre fonds uniquement**, avant le calque des paroles.
- Grain et vignette facultatifs, jamais sur les mots. Relever les gels mesurés, sans prétendre
  « zéro gel » avant mesure. Un `freezedetect` à `-33 dB` sur une carte finale lente est un **faux
  positif** : contrôler à `-70 dB` et mesurer la différence entre deux frames consécutives avant
  de déclarer un gel.

---

## 8bis — COUVERTURES 100 % IA

**Toute cover est générée entièrement par l'IA, écritures comprises.** Cela vaut pour les covers
verticales **et** pour la cover carrée (qui sert de pochette **si le MP3 est livré**).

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

## 9 — INTRO, OUTRO, BADGE ANIMÉ ET HABILLAGE WTBW

- **Intro** : entre 0 et le premier vers seulement ; titre et artiste exacts, ouverture élégante.
  **Si l'audio commence par un crédit parlé, on n'écrit rien** : l'intro visuelle reste muette.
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
- **Filet** : progression proportionnelle, dans une zone sûre, sans toucher texte ni badge.
- **Clochette** : courte, vectorielle, sans bruitage ; jamais sur une syllabe ou un visage.

---

## 10 — UN SEUL TEASER DE 10 SECONDES

- **Une seule vidéo teaser, 10,00 s exactes = 300 frames**, **1080 × 1920 (9:16 uniquement)**,
  30 i/s. Le teaser vit sur les plateformes pleine écran : **pas de version 4:5**.
- Utiliser un **extrait réel du maître** qui reprend le refrain. Noter les bornes source et dire si
  elles sont incertaines.
- Si 10,00 s strictes coupent une syllabe, choisir le meilleur compromis et **le signaler**.
- Même moteur de paroles que le clip, et **même interdiction de crédit**.

---

## 11 — MP3 (OPTION), ENCODAGE ET CONTRÔLES

### Audio — **option, drapeau `MP3_DELIVERY` (défaut : `false`)**

Le MP3 **n'est plus un livrable obligatoire**. S'il est activé :

- Mesurer le maître réel : durée décodée, LUFS intégré, crête vraie, LRA, silences.
- Produire un **MP3 séparé** depuis le maître, sans changer le contenu musical.
- Export indicatif : 48 kHz, stéréo, MP3 CBR 320 kb/s, `-vn`.
- **Ne jamais recopier les tags du maître** : `-map_metadata -1`, puis `tags.delete()`, puis créer
  des tags ID3 propres. **Seuls** : titre, artiste, album, pochette carrée APIC.
- **Aucun `TSSE`/`encoder` personnalisé, aucun `TCOM`, aucun `COMM`** : c'est par là que les crédits
  techniques entrent dans un fichier livré.
- Relire tous les tags après écriture et consigner la liste exacte.

### Vidéo
H.264 `libx264`, `yuv420p`, pixels carrés, 1080 × 1920, 30 i/s, BT.709, `+faststart`, `moov` avant
`mdat`. Vérifier, remuxer en `-c copy -movflags +faststart` si nécessaire.

### Contrôles réels
- Durée, dimensions, frames, cadence, codecs. **Teaser : 300 frames.**
- `blackdetect=d=0.05:pix_th=0.10` **et** `pix_th=0.98` : rapporter et inspecter.
- `freezedetect` : au seuil par défaut **et** à `-70 dB` ; mesurer la différence entre frames
  consécutives avant de conclure.
- `ebur128` : LUFS, LRA, crête vraie pour le clip, le teaser et le MP3.
- Planche de tous les plans ; crops 1:1 des covers ; vérifier l'orthographe de **chaque vers**.
- Vérifier la **largeur maximale mesurée** des paroles, pas seulement à l'œil.
- Vérifier le **halo** : sur une frame témoin, l'anneau est continu et la séparation mesurée est
  consignée par vers.
- **Scanner les interdits** de la §2 sur chaque livrable et publier le rapport.
- Consigner ce qui n'a pas été vérifié (notamment si l'audio n'a pas été écouté).

---

## 12 — LIVRAISON, GIT ET TERMUX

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
3. **Clips (9:16 + 4:5), teaser (9:16) et covers** : fichiers, différences, choix provisoire.
   Le **MP3 seulement si l'option `MP3_DELIVERY` est activée**.
4. **Innovation** : laquelle a été annoncée, comment elle a été vérifiée, et **ce qui a échoué**.
5. **Covers** : confirmer pour chacune que le lettrage est généré dans l'image, ou le dire.
6. **Crédits interdits** : rapport du scanner (nombre d'occurrences par fichier) **et** résultat du
   test à l'envers qui prouve que le scanner fonctionne.
7. **Déclaration IA** : visuels oui/non, provenance audio, traitements réellement effectués.
8. **Contrôles réels** : durées, images, audio, noir, gel, faststart, typographie, zones sûres ;
   distinguer **non mesuré / défaut / conforme**.
9. **Commandes Termux vérifiées**, une ligne par fichier, séparateur `;`, téléchargement direct dans
   `/storage/emulated/0/Download/<dossier>/` après `termux-setup-storage`, avec URL figée sur le
   commit publié. Signaler les échecs ; ne pas fabriquer d'URL.
10. **Le prompt universel autonome final et complet**, et les scripts de reproduction.

Installation initiale si nécessaire : `pkg install -y curl && termux-setup-storage`.

Les options sont des **propositions à comparer**, pas des validations anticipées. Une étape
inachevée doit être présentée comme telle.

---

## 13 — INNOVATIONS OPTIONNELLES (au choix de l'artiste, jamais imposées)

Chaque innovation ci-dessous est **facultative**. Un drapeau explicite (`true`/`false`) dans
`production.json` décide ; **par défaut tout est à `false`**. Tant qu'il est à `false`, rien n'est
généré ni livré, et la production reste conforme au corps du prompt.

### 13.1 « GIF du refrain » — **option, drapeau `REFRAIN_GIF`**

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

### 13.2 Autres options proposées (drapeaux séparés)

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
