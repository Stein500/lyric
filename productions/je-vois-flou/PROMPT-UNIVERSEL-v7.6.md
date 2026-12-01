# PROMPT UNIVERSEL DE PRODUCTION LYRICS — v7.6
## « WTBW · VAGUES, ÉMOTION ET MOUVEMENT · CLIP, 1 TEASER, MP3 & COVERS »

**Document autonome.** Ce prompt définit une méthode de création pour n'importe quelle chanson ;
aucun ancien prompt, fichier de production ou résultat antérieur n'est nécessaire pour le comprendre.
Les chiffres sont des consignes ou des objectifs, **pas des mesures prétendument obtenues**.

> **CE QUI CHANGE EN v7.6** (demandes explicites de l'artiste, prioritaires sur tout le reste)
> 1. **Un seul teaser de 10 secondes** (300 frames), au lieu de deux de 15 s.
> 2. **Écriture chaotique** : les paroles ne sont plus en police droite mais en geste manuscrit,
>    avec rotation, échelle et décalage irréguliers par lettre.
> 3. **Ondulation et défilement** conservés, avec une animation *smooth* (aucune saccade).
> 4. **Lisibilité adaptative pigmentaire** : la couleur des paroles change selon la luminance
>    mesurée du fond, parce que les images générées gênent parfois la lecture.
> 5. **Innovation obligatoire** : le créateur doit apporter au moins une innovation de son choix
>    et **l'annoncer explicitement AVANT de générer**, en la consignant dans le dossier.
> 6. **Covers 100 % IA, texte compris** : les propositions de covers — y compris la cover carrée
>    du MP3 — doivent être générées par l'IA **dans leur totalité**, écritures incluses. L'IA se
>    charge de peindre le titre, l'artiste et « WTBW » dans l'image. Composer le lettrage par-dessus
>    une image générée ne compte **pas** comme une cover 100 % IA.

## 0 — DEUX QUESTIONS UNIQUEMENT AVANT DE GÉNÉRER

Vérifier les fichiers et indications déjà disponibles. Poser en un seul message, **uniquement si
l'information manque** :

1. **Combien d'images de scènes veux-tu générer pour le clip ?** (ancre comprise ; les covers ne
   comptent pas).
2. **Quel style visuel veux-tu ?** (palette, univers, personnage, ou carte blanche).

Ne poser aucune autre question avant la génération. Ensuite, créer et avancer sans attendre
d'approbation supplémentaire.

**Choix fixés par défaut :** paroles défilantes animées et lisibles ; animations variées ; filet de
progression ; badge artiste ↔ WTBW ; vagues et étincelles ; transitions dynamiques ; clochette
visuelle courte sans bruitage ; stickers WTBW ; carte finale ; clip complet ; **un teaser de 10 s** ;
MP3 ; **au moins deux covers**, dont une carrée pour le MP3. Les images peuvent être réutilisées.

## 1 — HIÉRARCHIE ET ÉTATS

1. Demande explicite actuelle de l'artiste.
2. Sources et choix fournis pour ce morceau.
3. Choix par défaut de la section 0.
4. Le présent document.

**Priorités :** exactitude des mots et du sens > contenu musical du maître > lisibilité et visage
dégagé > synchronisation > esthétique > ornements.

Distinguer **proposé / généré / validé / rendu / contrôlé / livré**. Ne jamais inventer un fichier,
une mesure, une validation, un push ou un SHA.

## 2 — INNOVATION ANNONCÉE (nouveau, obligatoire)

Avant toute génération d'image ou de vidéo :

- choisir **une innovation** liée à un problème réel du morceau (lisibilité, rythme, mouvement,
  continuité du personnage, calage) ;
- **l'écrire dans `INNOVATION.md`** avec : le problème constaté, le principe retenu, la manière dont
  elle sera mesurée ou vérifiée ;
- **l'annoncer à l'artiste avant de générer**, puis l'appliquer ;
- si l'innovation ne peut pas être appliquée, le dire et expliquer pourquoi.

Exemples recevables : couleur d'encre pilotée par la luminance mesurée ; chaos déterministe
reproductible ; densité du désordre qui suit l'énergie du vers ; mesure automatique de la largeur
pour ne jamais dépasser la marge ; détection des collisions de glyphes.

## 3 — FICHE DE PRODUCTION

```text
TITRE EXACT              : …
ARTISTE À L'ÉCRAN        : …
LANGUES                  : …
AUDIO MAÎTRE             : …        (source conservée, jamais généré)
PAROLES / HORODATAGES    : …
EXCEPTIONS D'AFFICHAGE   : signature développée affichée « WTBW »
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE
IMAGES DE SCÈNES         : …
INNOVATION               : …        (annoncée dans INNOVATION.md AVANT génération)
ANIMATIONS DES PAROLES   : …
STYLE ET PALETTE         : …
PERSONNAGE / ANCRE       : …
REFRAIN                  : début et fin source ; identifié / provisoire
TEASER (1 seul, 10,00 s) : [début, fin] source ; concept ; statut
COUVERTURES              : nombre, concepts, statut — 100 % IA texte compris (vérifié)
DOSSIER                  : productions/<slug>/
```

Dans l'habillage, écrire uniquement **WTBW**, sans développer automatiquement le sigle.

## 4 — SOURCES, CALAGE ET CARTE DES VERS

- Utiliser le maître de l'artiste : **aucune voix, musique ou bruitage générés**. Conserver les
  originaux. Tout réencodage est un traitement à déclarer.
- Conserver accents, apostrophes, ponctuation. Les fins ne sont pas forcément les débuts suivants :
  contrôler syllabes tenues et respirations. Fin inconnue ⇒ `null`, calage `provisoire`.
- Générer `verses_map.json` (`i`, `debut_source`, `fin`, `texte_source`, `texte_affiche`, `image`,
  `scene`, `disponible`, `reprise`, `statut_controle`) puis `CARTE-VERS.md` depuis ce contrat.
- `disponible` est **recalculé depuis les fichiers réels**, jamais supposé.
- Réutiliser et adapter les images aux vers, plusieurs fois si nécessaire, sans dépasser le nombre
  choisi. Les variantes de cadrage ne comptent pas comme de nouvelles images.
- Le clip dure la **durée décodée mesurée + 5,00 s** de carte finale, sauf accord différent.

## 5 — FORMAT ET ZONES SÛRES

**1080 × 1920**, 9:16, pixels carrés, 30 i/s. Ne pas étirer les personnages.

- Aucun texte ni élément essentiel dans `y < 144` ni sous `y = 1574`.
- Éviter `x ≥ 910` entre `y = 960` et `1690` (commandes TikTok).
- Paroles centrées, largeur **≤ 740 px**, bande `y = 620 → 1340`. Visage dégagé, idéalement
  `y < 560` ; aucun texte, effet ou sticker ne le couvre.
- Aucun drapeau, QR, coordonnées, lien ou logo. Tenues fermées, personnages fictifs.

## 6 — DIRECTION ARTISTIQUE, ANCRE ET SALVES

1. Générer **une ancre** (incluse dans le nombre choisi), contrôler personnage, style, technique,
   puis continuer sans attendre validation. Ne pas prétendre qu'elle est approuvée.
2. Générer les scènes en **salves de 8 images maximum** avec l'ancre en référence ; consigner
   demandées / réussies / échouées.
3. **Vérifier chaque scène** : cohérence du personnage, visage, anatomie, absence de personnage
   supplémentaire ou de texte parasite, zones sûres. **Régénérer en cas de défaut** ; ne jamais
   maquiller un texte parasite ni déclarer conforme une image dérivée.
4. Consigner les rejets dans un fichier de salve (`salve-*.json`) : demandées, réussies,
   défectueuses et la raison exacte.

## 7 — PAROLES DÉFILANTES, ÉCRITURE CHAOTIQUE ET LISIBILITÉ

Les paroles sont **toujours défilantes**, sur un calque séparé. Les images sont générées
**NO TEXT AT ALL** ; le texte vient du moteur, à l'exception de la signature WTBW convenue.

### 7.0 Portes de mesure (à vérifier AVANT de lancer un rendu long)
Ces trois contrôles prennent 30 secondes et évitent de perdre 20 minutes de rendu :
1. **Largeur** : calculer la largeur réelle de chaque ligne, tracking compris, pour **tous** les
   vers. Si un seul dépasse 740 px, corriger la taille avant de rendre.
2. **Collision** : vérifier que deux glyphes voisins ne se recouvrent pas. Un rendu où « Je vois »
   se lit « JEVOE » est un défaut, pas un style.
3. **Encre** : rendre 3 frames témoins sur un fond sombre et un fond clair, et vérifier que
   l'inversion de couleur se déclenche réellement — pas seulement que le code la prévoit.

### 7.1 Écriture chaotique (nouveau)
- Police gestuelle (marqueur, manuscrite) — jamais une police droite.
- Chaque glyphe reçoit une **rotation, une échelle et un décalage** pseudo-aléatoires mais
  **déterministes** (même graine ⇒ même rendu, donc reproductible).
- Le désordre est **borné** : deux glyphes voisins ne doivent jamais se recouvrir, et le mot doit
  rester identifiable. Un chaos qui rend « Je vois » illisible n'est pas du style, c'est un défaut.
- Le désordre suit l'énergie : plus marqué au refrain, plus sobre au couplet.
- Tracking de sécurité obligatoire ; vérifier la largeur réelle **caractère par caractère**.
- **Auto-ajustement** : si un vers ne tient pas en deux lignes à la taille de base, réduire la taille
  par paliers (66 → 46 px) jusqu'à ce qu'il tienne. Ne jamais recoller deux lignes pour « faire
  entrer » le texte : c'est ainsi qu'on dépasse la marge sans s'en rendre compte.
- **Pièges connus** : la rotation d'un glyphe se fait **sans** `expand=True` (sinon la boîte grandit
  et déborde) ; le cache de glyphes doit être indexé par (caractère, taille), pas seulement par
  caractère, sinon les vers de tailles différentes partagent la mauvaise image.

### 7.2 Lisibilité adaptative pigmentaire (nouveau)
- **Mesurer la luminance réelle du fond** sur la zone exacte qu'occuperont les glyphes.
- Choisir l'encre en conséquence : fond sombre ⇒ encre crème ; fond clair ⇒ encre noire ;
  fond moyen ⇒ encre dorée. Contour de contraste opposé dans tous les cas.
- Ce n'est **pas** un voile ni une plaque sur les paroles : c'est la couleur des glyphes qui s'adapte.
- Consigner la luminance mesurée et l'encre retenue, vers par vers, dans un journal vérifiable.
- **Ordre obligatoire** : mesurer **après** avoir calculé la position exacte des glyphes (même
  formule d'onde, même décalage), sinon on mesure une zone que le texte n'occupe pas et
  l'inversion ne se déclenche jamais. C'est l'erreur la plus facile à commettre ici.
- **Seuil utile** : fond < 92 ⇒ encre crème ; fond > 150 ⇒ encre noire ; entre les deux ⇒ dorée.

### 7.3 Animation, sans saccade
- Ondulation verticale sinusoïdale lente ; dérive horizontale douce ; apparition et disparition
  progressives.
- Aucune transition au milieu d'une syllabe ; ne jamais effacer un mot encore chanté.
- Douceur obligatoire : pas de saut, pas de clignotement, pas de déformation des glyphes.

## 8 — MOUVEMENT : VIVANT MAIS SANS VOILE

- L'image vit, **la parole reste nette** : aucun flou, assombrissement ou plaque sur les paroles
  pendant leur lecture.
- Préparer chaque image agrandie puis glisser une fenêtre ; alterner quatre trajectoires douces,
  amplitude ≤ 10 %, jamais de bord noir.
- Transitions courtes **entre fonds uniquement**, avant le calque des paroles.
- Grain et vignette facultatifs, jamais sur les mots. Relever les gels mesurés, sans prétendre
  « zéro gel » avant mesure.

## 8bis — COUVERTURES 100 % IA (règle absolue)

**Toute cover est générée entièrement par l'IA, écritures comprises.** Cela vaut pour les covers
verticales **et** pour la cover carrée intégrée au MP3. Le lettrage fait partie de l'image générée,
il n'est jamais ajouté après coup par un moteur de texte.

**Ce qui est exigé :**
- Le prompt de génération **demande explicitement le texte** : titre exact, artiste exact et
  « WTBW », avec l'orthographe, les accents et la casse voulus.
- Le texte doit être **lisible, correctement orthographié et bien placé** dans l'image produite.
  Un mot déformé, une lettre inventée ou un accent manquant rend la cover **non conforme**.
- Vérifier chaque cover **à 1:1**, zoom sur le lettrage : orthographe exacte du titre et de
  l'artiste, aucune lettre parasite, aucun mot inventé, aucun filigrane non demandé.
- Le visage reste dégagé, le texte ne le traverse pas.

**Régénération obligatoire :** si le texte généré est faux, incomplet ou illisible, **régénérer
l'image**. Ne pas « réparer » en collant un texte propre par-dessus : ce serait une cover mixte,
donc non conforme à cette règle. Ne pas non plus rogner ou masquer la partie fautive.

**Si l'outil de génération refuse ou échoue à écrire le texte** après plusieurs tentatives :
le dire clairement, présenter la cover comme **non conforme** et ne jamais la déclarer 100 % IA.
Une cover dont le lettrage a dû être ajouté après coup doit être **signalée comme telle** dans la
fiche de livraison, sans quoi la déclaration IA est fausse.

**Exception à ne pas confondre :** les paroles du clip restent, elles, ajoutées par le moteur de
texte sur des fonds générés **sans aucun mot** (§7). La règle 100 % IA porte sur les **covers**,
pas sur les paroles défilantes.

## 9 — INTRO, OUTRO ET HABILLAGE WTBW

- **Intro** : entre 0 et le premier vers seulement ; titre et artiste exacts, ouverture élégante.
- **Outro** : 5,00 s après le morceau ; carte `MERCI · WTBW`, titre et artiste.
- **Badge** : alterner `<ARTISTE>` ↔ `WTBW` en haut, sans couvrir le visage, opacité ≤ 0,72.
- **Filet** : progression proportionnelle, dans une zone sûre, sans toucher texte ni sticker.
- **Clochette** : courte, vectorielle, sans bruitage ; jamais sur une syllabe ou un visage.

## 10 — UN SEUL TEASER DE 10 SECONDES

- **Une seule vidéo teaser, 10,00 s exactes = 300 frames**, 1080 × 1920, 30 i/s.
- Utiliser un **extrait réel du maître** qui reprend le **refrain**. Identifier le refrain depuis les
  paroles et l'écoute ; noter les bornes source et dire si elles sont incertaines.
- Choisir des bornes naturelles. Si 10,00 s strictes coupent une syllabe, choisir le meilleur
  compromis et **le signaler** plutôt que prétendre la coupe parfaite.
- Animation *smooth*, écriture chaotique, même innovation de lisibilité que le clip.
- Aucune voix, musique, effet ou bruitage généré. Réencodage AAC à déclarer.

## 11 — MP3, ENCODAGE ET CONTRÔLES

### Audio
- Mesurer le maître réel : durée décodée, LUFS intégré, crête vraie, LRA, silences.
- Produire un **MP3 séparé** depuis le maître, sans changer le contenu musical.
- Export indicatif : 48 kHz, stéréo, MP3 CBR 320 kb/s, `-vn`.
- **Ne jamais recopier aveuglément les tags du maître** ; supprimer les métadonnées de plateforme
  non souhaitées sur la copie livrée (`-map_metadata -1`), puis créer des tags ID3 propres.
- Ajouter seulement ses données confirmées : titre, artiste, pochette carrée **APIC**. Relire tous
  les tags. Retirer un tag ne prouve pas l'origine du son : ne jamais fournir une déclaration fausse.

### Vidéo
H.264 `libx264`, `yuv420p`, pixels carrés, 1080 × 1920, 30 i/s, BT.709, `+faststart`, `moov` avant
`mdat` (vérifier, remuxer en `-c copy -movflags +faststart` si nécessaire).

### Contrôles réels
- Durée, dimensions, frames, cadence, codecs. **Teaser : 300 frames.**
- `blackdetect=d=0.05:pix_th=0.10` **et** `pix_th=0.98` : rapporter et inspecter.
- `freezedetect=n=-33dB:d=2.5` : nombre et intervalles, inspection, correction.
- `ebur128` : LUFS, LRA, crête vraie pour le clip, le teaser et le MP3.
- Planche de tous les plans (tuiles ≥ 480 px) ; crops 1:1 pour les covers ; vérifier l'orthographe
  et les accents de **chaque vers**, les marges, le visage, l'absence de surimpression.
- Vérifier la **largeur maximale mesurée** des paroles, pas seulement à l'œil.
- Écouter l'audio et vérifier le calage ; consigner ce qui n'a pas été vérifié.

## 12 — LIVRAISON, GIT ET TERMUX

Travailler uniquement sur la branche de session. **Commit et push après chaque étape** quand
l'artiste le demande. Ne jamais inventer un push ou un SHA. Avant de donner des liens, vérifier
`git ls-remote` et l'existence et la taille des fichiers via l'API GitHub. **Figer les liens sur le
SHA publié**, jamais sur une branche mouvante. Les fichiers > 50 Mo ne vont pas dans un commit
ordinaire sans le signaler ; au-delà des limites GitHub, utiliser une release ou un stockage adapté.

**Leçons de production à retenir :**
- L'environnement de travail peut être **réinitialisé entre deux messages**. Ce qui n'est pas poussé
  est perdu. Pousser après chaque étape, pas à la fin.
- Les scripts de build doivent être **versionnés**, sinon ils disparaissent avec le bac à sable.
- Si un gros fichier entre par erreur dans un commit, `git reset --soft HEAD~1` puis re-commiter
  **sans** ce fichier ; un `pre-receive hook declined` signifie qu'un blob > 100 Mo est dans
  l'historique, même s'il n'est plus dans le dernier commit.
- L'upload d'assets de Release peut être bloqué par l'environnement (`uploads.github.com` hors
  liste d'hôtes). Dans ce cas, le repli est le lien `raw` figé sur le SHA — vérifier alors
  l'existence et la taille via l'API, et **dire** que le téléchargement HTTP n'a pas été testé.

À la livraison, dans cet ordre :

1. **Titre et artiste exacts.**
2. **Captions** et au plus **13 hashtags**.
3. **Clip 9:16, le teaser de 10 s, le MP3 et les covers** : présenter les fichiers, les différences
   entre les covers, et le choix éventuel de l'artiste ou le choix provisoire du créateur.
   Fournir aussi la **cover carrée intégrée au MP3**.
4. **Innovation** : rappeler laquelle a été annoncée et comment elle a été vérifiée.
4bis. **Covers** : confirmer pour **chaque** cover, y compris la carrée du MP3, que le lettrage
   est **généré par l'IA dans l'image** — ou déclarer explicitement qu'il a été ajouté après coup.
5. **Déclaration IA** : visuels oui/non, provenance audio, traitements réellement effectués.
6. **Contrôles et limites réels** : durées, images, audio, noir, gel, faststart, typographie, zones
   sûres ; distinguer **non mesuré / défaut / conforme**.
7. **Commandes Termux vérifiées**, une ligne par fichier, séparateur `;`, téléchargement direct dans
   `/storage/emulated/0/Download/<dossier>/` après `termux-setup-storage`, `curl -fL --retry 3 -o …`
   avec URL figée sur le commit publié. Signaler les échecs ; ne pas fabriquer d'URL.
8. **Toujours fournir ce prompt universel autonome final et complet**, et les scripts de
   reproduction disponibles.

Installation initiale si nécessaire : `pkg install -y curl && termux-setup-storage`.

Les options sont des **propositions à comparer**, pas des validations anticipées. Une étape
inachevée doit être présentée comme telle.
