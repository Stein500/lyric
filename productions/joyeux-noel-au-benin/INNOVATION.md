# INNOVATION — Joyeux Noël au Bénin (v7.6 §2)

**Statut : ANNONCÉE AVANT GÉNÉRATION — à appliquer dès la première salve.**

## Problème constaté
Le morceau alterne couplets sobres (37–53 s) et refrain festif (65–78 s) sur un fond
visuel qui passera du soleil de Cotonou (fonds clairs, luminance > 150) à des scènes
nocturnes dorées (fonds sombres, luminance < 92). Une écriture chaotique uniforme
pose un dilemme : trop sobre au refrain (perte d'énergie), trop marquée au couplet
(risque d'illlisibilité sur les accents : é, è, ô, Noël, Bénin, cœur, fête, célébré).
Le prompt v7.6 impose le chaos et l'encre adaptative, mais ne dit pas **comment**
l'énergie du vers pilote le désordre ni **comment** on prouve que le chaos reste
lisible.

## Principe retenu
**Chaos déterministe piloté par l'énergie audio mesurée (RMS local), borné par deux
garde-fous automatiques.**

1. **Énergie mesurée** : pour chaque vers, RMS du maître sur [début, fin estimée]
   via `astats` (ffmpeg). Normalisation min-max sur les 16 vers → `E ∈ [0,1]`.
2. **Amplitude du chaos** : rotation `±(3 + 4·E)°`, échelle `1 ± (0.03 + 0.03·E)`,
   décalage `±(2 + 3·E) px`. Graine déterministe `seed = 1000 + i` (même graine ⇒
   même rendu, reproductible clip ↔ teaser).
3. **Garde-fou collision** : boîtes englobantes de chaque glyphe (sans `expand=True`)
   ; si deux voisines se recouvrent, l'amplitude du vers est réduite de 20 % et
   re-testée (max 5 itérations). Objectif : 0 collision.
4. **Garde-fou largeur** : largeur réelle caractère par caractère, tracking compris,
   ≤ 740 px ; sinon taille réduite par paliers 66 → 60 → 54 → 48 → 46 px
   (cache indexé par (caractère, taille)). Ne jamais recoller deux lignes.
5. **Encre adaptative** (v7.6 §7.2, non-innovation mais vérifiée avec) : luminance
   mesurée **après** calcul de la position exacte (onde + dérive) sur la zone des
   glyphes ; < 92 ⇒ crème, > 150 ⇒ noire, sinon dorée ; contour opposé.

## Mesure / vérification
- Journal `journal-lisibilite.json` vers par vers : RMS, E, amplitude, taille retenue,
  largeur max mesurée, collisions (doit être 0), luminance mesurée, encre retenue.
- 3 frames témoins (fond sombre + fond clair) avant tout rendu long (§7.0) :
  vérifier l'inversion réelle d'encre, pas seulement le code.
- Planche de contrôle ≥ 480 px : relire orthographe et accents de chaque vers.
- Si l'innovation ne peut pas être appliquée (ex. RMS indisponible), le dire
  explicitement et revenir à une amplitude fixe déclarée.

## Portée
S'applique au clip complet **et** au teaser 10 s (même graine, même énergie du
refrain) pour garantir la continuité.

---

## V2 — régénération anime Noël béninois (annoncée avant génération)

**Décision artiste du 2026-12-06 :** les 20 scènes sont régénérées en anime Noël
béninois, très festif et riche en couleurs, et toutes passent au 4:5 portrait. La
continuité V2 repose sur trois plans : action festive et visage dans le haut, zone médiane
calme réservée aux paroles, puis Cotonou illuminé au fond (palmiers, lanternes, rouge,
or, vert émeraude, bleu nuit et violet). La scène 01 est l'ancre : elle fixe l'héroïne
béninoise fictive, ses tresses noires et sa tenue rouge et or.

Les 20 fonds restent sans texte, lettres, chiffres, logos, drapeaux, QR code ni signature.
Le visage est dégagé au tiers supérieur et la bande future de paroles y≈620→1340 reste
libre. Les paroles et le seul habillage `WTBW` seront appliqués uniquement au rendu.

## V2 — covers anime 100 % IA (annoncées avant génération)

Les covers verticale et carrée APIC prolongent cette palette. Leur texte est peint
directement par l'IA, jamais ajouté après : « JOYEUX NOËL AU BÉNIN », « LE CŒUR EN OR »
et « WTBW ». **« Treblo » est interdit dans tous les visuels de clip et teaser ;** il
reste uniquement la métadonnée audio de l'artiste dans le MP3.
