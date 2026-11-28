# PROMPT UNIVERSEL DE PRODUCTION LYRICS — v7.3
## « WTBW · VAGUES, ÉMOTION ET MOUVEMENT · CLIP, 2 TEASERS, MP3 & COVERS »

**Document autonome.** Ce prompt définit une méthode de création pour n'importe quelle chanson ; aucun ancien prompt, fichier de production ou résultat antérieur n'est nécessaire pour le comprendre. Les chiffres ci-dessous sont des consignes ou des objectifs, **pas des mesures prétendument obtenues**. Les exemples de titres, artistes et styles ne sont pas des paramètres imposés.

## 0 — DEUX QUESTIONS UNIQUEMENT AVANT DE GÉNÉRER

Vérifier les fichiers et indications déjà disponibles. Poser en un seul message **uniquement si l'information manque** :

1. **Combien d'images de scènes veux-tu générer pour le clip ?** Compter l'ancre dans ce nombre. Les propositions de covers, obligatoires, sont produites séparément et ne sont pas comptées parmi les scènes.
2. **Quel style visuel veux-tu ?** L'artiste peut préciser la palette, l'univers, le personnage ou laisser carte blanche ; proposer des exemples sans les imposer.

Ne poser aucune autre question avant la génération : ne pas redemander mode des paroles, couleur séparément, identité, fichiers, habillage, refrain, teasers, clochette, covers, signatures ou validation de l'ancre. Après réponse à ces deux points, créer et avancer sans attendre une approbation supplémentaire. Ne pas redemander ce qui est déjà fourni. Si un outil impose une interaction de sélection, respecter cette contrainte technique sans la présenter comme une question artistique supplémentaire.

**Choix déjà fixés par défaut :** paroles originales défilantes, animées et lisibles ; animations variées choisies par le créateur ; filet de progression stylé, badge artiste ↔ WTBW, vagues et étincelles, transitions dynamiques, clochette visuelle courte sans bruitage, stickers WTBW et carte finale ; clip complet, deux teasers contenant chacun le refrain, MP3 et au moins deux covers distinctes. Les images peuvent être réutilisées et adaptées au nombre choisi. Choisir les portions du refrain et les concepts de covers sans demander ; indiquer si leur identification ou leur calage est provisoire. La signature chantée développant WTBW s'affiche « WTBW », sans changer l'audio ; conserver le texte source séparément et signaler cette exception. Utiliser les autres informations fournies sans inventer nom, titre ou source.

Les fichiers sont nécessaires : si un audio ou des paroles indispensables sont absents ou inaccessibles, le signaler clairement et arrêter seulement la production concernée jusqu'à réception, sans inventer de contenu ni prétendre une livraison. S'il y a plusieurs sources possibles sans indication, signaler l'ambiguïté et ne pas choisir arbitrairement. Si un refrain ou un calage reste incertain, utiliser la meilleure estimation possible et l'annoncer ; ne pas affirmer qu'elle est validée ou parfaite.

## 1 — HIÉRARCHIE ET ÉTATS

1. Demande explicite actuelle de l'artiste.
2. Sources et choix fournis pour ce morceau : identité, nombre de scènes et style.
3. Choix par défaut fixés à la section 0 pour le reste.
4. Le présent document pour le reste.

**Priorités :** exactitude des mots et du sens > contenu musical du maître > lisibilité et visage dégagé > synchronisation > esthétique > ornements. En cas de conflit, l'élément le moins prioritaire cède. Consigner toute exception autorisée.

Distinguer **proposé / généré / validé par l'artiste / rendu / contrôlé / livré**. Ne jamais inventer un fichier, un résultat de mesure, une validation, un push ou un SHA. Un visuel choisi n'est pas automatiquement conforme.

## 2 — FICHE DE PRODUCTION

```text
TITRE EXACT              : …
ARTISTE À L'ÉCRAN        : …                 (orthographe et capitales confirmées)
LANGUES                  : …
AUDIO MAÎTRE             : …                 (source conservée)
PAROLES / HORODATAGES    : …                 (source conservée)
EXCEPTIONS D'AFFICHAGE   : signature développée affichée « WTBW » ; autres : …
MODE                     : PAROLES DÉFILANTES ANIMÉES
IMAGES DE SCÈNES         : nombre choisi (ancre incluse) : …
ANIMATIONS DES PAROLES   : sélection créative et lisible : …
STYLE ET PALETTE         : …
PERSONNAGE / ANCRE       : proposé / généré / validé si l’artiste le fait : …
FILET / BANDEAU          : …
STICKERS / CLOCHETTE     : …
REFRAIN                  : début et fin source ; identifié / provisoire : …
TEASER 1                 : [début, fin] source ; concept ; statut : …
TEASER 2                 : [début, fin] source ; concept ; statut : …
COUVERTURES              : nombre, concepts, choix et statut : …
DOSSIER                  : productions/<slug>/
```

Dans l'habillage, écrire uniquement **WTBW**, sans développer automatiquement le sigle, sauf demande explicite. Les paroles sources et toute exception d'affichage sont conservées séparément.

## 3 — SOURCES, CALAGE ET CARTE DES VERS

- Utiliser le maître de l'artiste : aucune voix, musique ou bruitage générés ou réinterprétés. Conserver les originaux. Une normalisation, un découpage ou un réencodage est un traitement à déclarer ; « contenu musical conservé » ne signifie pas identité binaire.
- Conserver accents, apostrophes, ponctuation et débuts horodatés fournis. Les fins ne sont pas forcément les débuts suivants : contrôler syllabes tenues et respirations par écoute ou analyse. Si une fin n'est pas connue, la noter `null` et qualifier le calage de provisoire. Ne pas fabriquer de timings mot à mot.
- Générer depuis les sources un contrat `verses_map.json` traçable : `i`, `debut_source`, `fin`, `texte_source`, `texte_affiche`, `image`, `disponible`, `reprise`, `statut_controle`. `disponible` est recalculé depuis les fichiers réels. Générer `CARTE-VERS.md` depuis ce contrat.
- Générer le nombre de scènes choisi par l’artiste, ancre comprise ; réutiliser et adapter les images aux vers, y compris plusieurs fois, pour couvrir toute la chanson sans dépasser ce nombre. Les variantes de cadrage et d’animation ne comptent pas comme de nouvelles images générées. Ne pas fusionner ou modifier les paroles ; garder leur lecture et leur calage clairs.
- À défaut de calage mot à mot, toute estimation est déclarée. La formule `min(fin − début, max(2,2 s, 0,30 s × nombre de mots))` n'est indicative que si la fin est connue ; elle ne remplace pas l'écoute et ne prouve pas l'existence d'une respiration.
- Le clip dure la durée **décodée mesurée** du morceau plus **5,00 s** de carte finale, sauf accord explicite différent. L'intro occupe uniquement le temps disponible avant la première parole ; elle ne déplace pas le premier vers.

## 4 — FORMAT ET ZONES SÛRES

Référence vidéo : **1080 × 1920**, 9:16, pixels carrés, 30 i/s. Préserver le rapport des sources. Si nécessaire, recadrer sans couper tête, parole ou élément essentiel ; sinon adapter le fond ou garder des marges et déclarer le compromis. Ne pas étirer les personnages. Vérifier les marges sur la vidéo rendue, mouvement compris.

- Aucun texte ni élément essentiel dans `y < 144` ni sous `y = 1574`.
- Éviter `x ≥ 910` entre `y = 960` et `1690` : commandes TikTok.
- Paroles centrées, largeur cible **≤ 740 px**, bande `y = 620 → 1340`. Visage dégagé, idéalement `y < 560` ; aucun texte, effet ou sticker ne le couvre.
- Pour une source 768 × 1376 : facteur largeur `768/1080 ≈ 0,7111` ; repères natifs : haut 102, visage 398, texte 441–953, limite basse 1119, droite 647, largeur de texte 526 px. Le passage en 9:16 exige un léger recadrage vertical, ancré en haut et contrôlé. Ne pas appliquer ces coordonnées aveuglément à d'autres dimensions.
- Aucun drapeau ou bannière nationale, QR, coordonnées, lien ou logo dans l'image ; aucun code de rétention. Un bandeau discret de messages demandé par l'artiste est autorisé. Tenues fermées, pas de nudité, visage visible, personnages fictifs sauf autorisation appropriée.

## 5 — DIRECTION ARTISTIQUE, ANCRE ET SALVES

Concevoir un univers en lien avec le sens et le rythme du morceau : composition forte, expression expressive, lumière lisible, continuité du personnage et des décors. La sophistication ne doit jamais sacrifier le texte. Exemples à proposer, non à imposer :

- **Seinen noir et blanc :** encre noire, blancs nets, gris atténués, expressions variées. Zéro couleur si le monochrome strict est choisi.
- **Encre et feuille d'or :** bleu nuit, ambre, or et crème, clair-obscur et texture picturale.
- **Battle urbain :** anime, formes graffiti abstraites, cyan et or, nuit puis aube.
- **Aube claire :** lumière douce et volumétrique, palette retenue cohérente.

Proposer une progression narrative et lumineuse, sans retour arbitraire en arrière ; une seule palette cohérente par version. Conserver coiffure, tenue et traits du personnage. Adapter les images au sens des vers plutôt que répéter un même cadrage.

1. Générer **une ancre**, incluse dans le nombre choisi ; contrôler personnage, style et technique puis poursuivre les salves sans attendre une validation. Ne pas prétendre qu’elle a été approuvée par l’artiste si ce n’est pas le cas.
2. Générer les scènes en salves de **8 images maximum**, avec l'ancre générée en référence ; consigner demandées, réussies et échouées. Respecter également les limites effectives des outils disponibles. Ne pas compter un échec comme livré.
3. Vérifier chaque scène : cohérence, visage et anatomie, absence de personnage supplémentaire ou de texte non demandé, zones sûres. Régénérer en cas de défaut ; ne pas maquiller un texte parasite.

## 6 — PAROLES DÉFILANTES ET ANIMATIONS CRÉATIVES

Les paroles sont **toujours défilantes**, sur un calque séparé ajouté après les fonds et leurs transitions. Les images sont générées **NO TEXT AT ALL** : aucun mot, lettre, chiffre, signature ou filigrane. Ajouter ensuite au montage le texte exact des paroles, à l'exception de la signature WTBW convenue, sans traduction sauf demande explicite. Garder accents, ponctuation et sens ; ne jamais dupliquer un vers ni recouvrir le visage.

Proposer dans la fiche puis utiliser une sélection variée, adaptée au rythme et au sens, sans demander de choix supplémentaire :
- **Ondulation douce** du groupe de mots ou des lignes, sans déformer les glyphes au point de gêner la lecture.
- **Vagues lumineuses** et tracés animés autour du texte, dans une bande dédiée hors visage et lettres ; pas de voile sur les paroles.
- **Apparition / disparition** progressive, glissement fluide ou révélation par mots, dans des temps compatibles avec le chant ; garder tout le vers lisible suffisamment longtemps.
- **Mise en valeur du mot actif**, changement de couleur ou halo discret, seulement avec calage réel ou estimation signalée.
- **Pulsation douce**, soulignement animé, éclat ponctuel ou léger rebond à l'accent musical, sans clignotement agressif ni mouvement permanent fatigant.

Alterner les traitements entre couplets et refrains ; accentuer le refrain sans sacrifier la lisibilité. Les transitions et disparitions interviennent entre les vers ou après leur lecture, jamais au milieu d'une syllabe ; ne pas effacer un mot encore chanté. Éviter les superpositions, les caractères coupés, les sauts brusques et la déformation excessive. Respecter la largeur ≤ 740 px et la zone sûre. Le positionnement de chaque lettre peut bouger pour onduler, mais le texte entier et le visage restent toujours lisibles et dans leurs marges. Les approximations de synchronisation restent explicitement provisoires.

## 7 — MOUVEMENT : VIVANT MAIS SANS VOILE

- L'image vit, **la parole reste nette et dégagée**, pendant sa lecture et son chant : aucune disparition pendant la lecture ou le chant, aucun flou, assombrissement, plaque ou voile sur les paroles ; les entrées et sorties douces sont autorisées avant et après cette fenêtre. Seuls les fonds des cartes d'intro/outro peuvent être floutés ; utiliser un fond sans paroles pour ces cartes.
- Préparer chaque image agrandie une fois puis glisser une fenêtre ; alterner quatre trajectoires douces, sans double exposition, secousse ni bord noir. Éviter les changements d’échelle et les mouvements qui rendent les paroles illisibles. Amplitude indicative jusqu'à 10 %, réduite si une marge, une lettre ou un visage l'exige.
- Créer un mouvement **perceptible, premium et musical**, avec une progression dramatique : travellings variés, pulsations légères, vagues lumineuses, étincelles et transitions rythmiques. Placer les vagues dans une bande dédiée hors visage et hors paroles ; aucun effet ne vole la lecture. Une transition courte entre scènes peut se fondre sur les **fonds uniquement**, avant le calque des paroles ; le texte ne se dédouble ni ne se voile. Varier l'intensité au refrain sans flash agressif ni coupe qui brouille le timing.
- Grain et vignette sont facultatifs, déterministes et discrets ; ne jamais salir ou assombrir les mots. Animer réellement les cartes. Relever et inspecter les gels détectés, sans prétendre « zéro gel » avant mesure.

## 8 — INTRO, OUTRO ET HABILLAGE WTBW

**Intro :** entre 0 et le premier vers seulement. Adapter le rythme si ce temps est court : titre et artiste exacts, ouverture élégante, puis si le temps le permet `SALUT · WTBW` et `BIENVENUE SUR WTBW`. Les stickers demandés peuvent flotter doucement : `LIKE LA VIDÉO`, `CLIQUE SUR + POUR T'ABONNER`, `COMMENTE SI TU AIMES !`. Aucun lien ni code.

**Outro :** 5,00 s après le morceau, carte `MERCI · WTBW`, titre et artiste, stickers convenus, mouvement doux, sans code ni coordonnées.

**Badge :** hors cartes et CTA, alterner `<ARTISTE>` ↔ `WTBW` en haut sans couvrir le visage. Référence : 2,4 s par mot, fondu croisé de 0,4 s, opacité ≤ 0,72. Entrée et sortie douces, pas de clignotement rapide ; vérifier que les deux noms sont lisibles.

**Filet par défaut :** progression proportionnelle depuis le premier vers jusqu'à la fin du morceau, référence `x 170 → 910`, `y 1560`, uniquement s'il ne touche aucun texte ou sticker. Le déplacer dans une zone sûre ou le masquer localement en cas de conflit, et déclarer l'adaptation.

**Bandeau si demandé :** messages courts, discrets et lisibles, sans lien, code ni développement automatique de WTBW ; éviter paroles, visage, badge et commandes TikTok. Le bandeau n'est pas le défilement des paroles.

**Clochette par défaut :** courte, soignée et vectorielle, sans bruitage ajouté. La placer dans une respiration sans parole vérifiée ou, à défaut, pendant la carte finale après la fin de l’audio : elle ne couvre jamais une syllabe, un visage ou des paroles. Ne pas poser de plaque sur une parole pendant sa lecture. Maximum indicatif neuf fenêtres ; ne pas inventer de respiration.

## 9 — COUVERTURES : PLUSIEURS PROPOSITIONS

Toujours proposer **au moins deux covers distinctes** à comparer, par exemple des cadrages ou concepts visuels différents qui respectent la même identité du morceau. Chaque proposition est une image séparée, pas une mosaïque ni une frame du clip. Si l'artiste demande plus d'options, adapter le nombre aux outils disponibles ; ne pas attribuer de validation à sa place.

Personnage, palette et style cohérents avec l'ancre générée ; visage dégagé. Pour chaque cover, le générateur ne peint aucun mot (`NO TEXT AT ALL`) ; ajouter au moteur le **titre exact**, l'**artiste exact** et `WTBW`. Aucun lien, QR, drapeau ou logo. Vérifier à 1:1, pas de texte sur le visage, texte entièrement dans `x 90 → 990` pour le format vertical.

Préparer les propositions verticales **1080 × 1920 JPEG haute qualité**, 4:4:4 si disponible. Préparer aussi une **cover carrée 1080 × 1080** pour le MP3, recadrée ou recomposée sans déformation ni coupe du titre ou du visage ; la contrôler et l'intégrer au fichier audio. En l’absence d’un choix explicite, retenir provisoirement la proposition la plus lisible et joindre toutes les options ; ne pas prétendre que l’artiste l’a validée.

## 10 — DEUX TEASERS OBLIGATOIRES : LE REFRAIN

Livrer **deux vidéos séparées**, en plus du clip complet : chacune **15,00 s**, 1080 × 1920, 30 i/s, **450 frames**, et chacune utilise un extrait réel du maître qui reprend le **refrain**. Identifier le refrain à partir des paroles et de l'écoute, noter les bornes sources et préciser lorsqu’elles sont incertaines, sans demander de confirmation. Ne pas substituer un couplet ou une signature seule au refrain.

Proposer deux concepts clairement différents (rythme, plans ou mise en scène) ; utiliser deux occurrences ou deux portions du refrain si possible. Si une seule occurrence exploitable existe, les deux teasers peuvent utiliser le même passage avec deux traitements visuels distincts. Ne jamais inventer une seconde occurrence.

Choisir des bornes naturelles sans couper mot ou syllabe. Si 15 s strictes rendent cela impossible, chercher un autre passage incluant le refrain ou un silence naturel ; à défaut, choisir le meilleur compromis disponible et le signaler plutôt que prétendre la coupe parfaite. Pas de voix, musique, effet ou bruitage généré. Réencodage AAC à déclarer ; vérifier séparément calage, lisibilité, marges, audio et durée des deux teasers.

## 11 — MP3, ENCODAGE ET CONTRÔLES

### Audio
Mesurer d'abord le maître réel avec l'outil utilisé : durée décodée, LUFS intégré, crête vraie, LRA et silences. Produire un **MP3 séparé** depuis le maître, sans changer le contenu musical ; conserver le fichier original. Si une normalisation est retenue, `loudnorm` deux passes linéaires lorsque applicable, cible indicative `I=-14:TP=-1.5:LRA=11` ; déclarer le traitement et signaler si le mode linéaire ou la cible n'est pas atteint. Export indicatif : 48 kHz, stéréo, MP3 CBR 320 kb/s, `-vn`. Métadonnées : ne jamais recopier aveuglément les tags du maître. Supprimer les métadonnées de plateforme non souhaitées (notamment Suno) sur la copie livrée (`-map_metadata -1`, puis création de tags ID3 propres), sans modifier l’original. Ajouter seulement ses données confirmées : titre, artiste, artiste d’album, série/label si confirmé, paroles source nettoyées des marqueurs techniques et pochette carrée retenue en APIC ; relire tous les tags et éviter toute attribution inventée. Retirer un tag ne prouve pas l’origine du son : ne jamais fournir une déclaration IA ou une provenance fausse.

Pour le clip : audio maître encodé en AAC 256 kb/s / 48 kHz et silence pour l'outro, sans son ajouté. Pour chaque teaser, extrait du maître et réencodage déclarés ; son LUFS peut différer du clip. Ne pas appeler un audio traité « intact » au sens binaire.

### Vidéo
H.264 `libx264`, `yuv420p`, pixels carrés, 1080 × 1920 à 30 i/s, BT.709, qualité adaptée à la lisibilité et à la fluidité. Éviter les réencodages inutiles. Utiliser `+faststart` et vérifier que `moov` précède `mdat` ; si nécessaire, remuxer en `-c copy -movflags +faststart` puis vérifier.

### Contrôles réels pour chaque livrable concerné
- Durée, dimensions, nombre de frames, cadence, pixels carrés, codecs et paramètres audio ; teasers de 450 frames chacun.
- `blackdetect=d=0.05:pix_th=0.10` et `pix_th=0.98` : rapporter les intervalles et les inspecter. Le second seuil est sévère pour une image sombre ; ce n'est pas automatiquement une frame noire.
- `freezedetect=n=-33dB:d=2.5` : nombre et intervalles détectés, inspection des vers et cartes, correction si nécessaire. Ne jamais annoncer zéro sans mesure.
- `ebur128` : LUFS intégré, LRA et crête vraie mesurés pour le clip, les deux teasers et le MP3 ; vérifier le faststart des vidéos.
- Planche de tous les plans, tuiles ≥ 480 px de large ; crops 1:1 avec grille au besoin ; images extraites de chaque MP4 ; orthographe et accents de **chaque vers**, marges, visage, mouvement et absence de surimpressions. Vérifier séparément les deux teasers, chaque cover et les tags MP3.
- Écouter l'audio et vérifier le calage ; consigner ce qui n'a pas été vérifié. Toute limite ou exigence non satisfaite est nommée ; un rendu incomplet n'est pas qualifié de pleinement conforme.

## 12 — LIVRAISON, GIT ET TERMUX

Travailler uniquement sur la branche de session. Sauvegarder par étapes si l'artiste le demande. Quand l’artiste demande des commandes de téléchargement, publier les livrables sur la branche de session, si possible. Ne jamais inventer un push ou un SHA. Avant de donner des liens distants, vérifier la branche publiée avec `git ls-remote`, et l’existence et la taille des fichiers via l’API GitHub. Les fichiers > 50 Mo ne vont pas dans un commit ordinaire sans le signaler ; au-delà des limites GitHub, choisir une release ou un stockage approprié. Figer les liens sur le SHA publié, pas sur une branche mouvante.

À la livraison, dans cet ordre :
1. **Titre et artiste exacts.**
2. **Captions** et au plus **13 hashtags**.
3. **Clip 9:16, deux teasers de refrain, MP3 et propositions de covers** : présenter les fichiers, les différences entre les teasers et covers, et le choix éventuel de l'artiste ou le choix provisoire du créateur. Fournir aussi la cover carrée intégrée au MP3.
4. **Déclaration IA** : visuels oui/non, provenance audio et traitements effectivement réalisés.
5. **Contrôles et limites réels** : durées, images, audio, noir, gel, faststart, typo, zones sûres ; distinguer non mesuré, défaut et conforme.
6. **Commandes Termux vérifiées** : télécharger directement dans `/storage/emulated/0/Download/<dossier>/` après `termux-setup-storage`, sans conserver une copie dans le home. Utiliser `curl -fL --retry 3 -o …` avec une URL figée sur le commit publié ; signaler les échecs et ne pas fabriquer d’URL si les fichiers ne sont pas publiés. Un scan média peut être proposé après téléchargement réussi.
7. **Toujours fournir le prompt universel autonome final et complet**, et les scripts nécessaires à la reproduction si disponibles.

Installation initiale si nécessaire : `pkg install -y curl && termux-setup-storage`.

Les options sont des **propositions à comparer**, pas des validations anticipées. Une étape inachevée doit être présentée comme telle.
