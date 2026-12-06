# FICHE DE PRODUCTION — « Wadjaya · Gbètché Vivi »

```text
TITRE EXACT              : Gbètché Vivi
ARTISTE À L'ÉCRAN        : Wadjaya
LANGUES                  : français + fon/goun (Wanyiyi, Nonvi, Dagbé, Dokpè, Gbafore, Tchité, Djidjan yi)
AUDIO MAÎTRE             : fichier fourni par l'artiste, retrouvé par motif dans la racine du dépôt
                           (Opus 48 kHz stéréo, 161,843 s mesurées) — jamais généré, jamais remplacé
                           CRÉDIT TECHNIQUE INTERDIT À L'ÉCRAN (voir §RÈGLE)
PAROLES / HORODATAGES    : fichier .lrc fourni (latin-1) + contrôle d'énergie mesuré
EXCEPTIONS D'AFFICHAGE   : « cSur » (mojibake du LRC) affiché « cœur » ;
                           signature développée affichée « WTBW » ;
                           « Dokpè » conservé tel quel (variante « Dokpé » non retenue)
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE
IMAGES DE SCÈNES         : 20 (ancre comprise), 4:5 portrait 1080×1350, recadrage 9:16 par fenêtre
                           glissante — livrées en 2 SALVES de 10 (salve A puis salve B)
INNOVATION               : « Plancher de contraste par glyphe » — annoncée dans INNOVATION.md AVANT génération
ANIMATIONS DES PAROLES   : chaos déterministe borné + onde sinusoïdale lente + dérive horizontale
STYLE ET PALETTE         : GOLDEN HOUR PORTO-NOVO, EN STYLE ANIMÉ (correction de l'artiste,
                           2026-12-06) — film d'animation peint : formes nettes, matière gouache,
                           contours souples, lumière rasante safran ; terre cuite, ocre, vert
                           palmier profond, indigo. Les 10 images photo sont CONSERVÉES mais
                           NON RETENUES (images/_style-photo-non-retenu/).
PERSONNAGE / ANCRE       : « Koffi », jeune homme béninois fictif, 20-25 ans, peau brune chaude,
                           dégradé court, fine moustache, chemise en lin crème sur tee blanc,
                           jean indigo — tenue fermée, visage toujours dégagé
REFRAIN                  : 16,31 s (refrain A) ; 71,30 s (refrain B) ; 120,27 s (refrain C)
                           statut : identifié par les paroles — calage provisoire (voir CARTE-VERS.md)
TEASER (1 seul, 10,00 s) : [71,30 → 81,30] source ; concept : refrain B, même moteur que le clip ;
                           statut : provisoire (coupe à 81,30 dans « Dokpè nou mahou » — signalée)
COUVERTURES              : 3 prévues — (1) verticale 9:16 « rue ocre », (2) verticale 9:16 « lagune »,
                           (3) carrée 1:1 pour le MP3 ; 100 % IA, lettrage compris (à vérifier à 1:1)
DOSSIER                  : productions/wadjaya-gbetche-vivi/
```

## Décisions de l'artiste (message du 2026-12-06)

1. **20 images** de scènes (ancre comprise).
2. **Golden hour Porto-Novo**.
3. **Style ANIMÉ** (film d'animation peint), palette golden hour conservée — correction du 2026-12-06.
4. **20 images livrées en deux salves de 10** — demande du 2026-12-06.
5. Format des images : **4:5 portrait (1080×1350)**.
   Le 9:16 est obtenu par fenêtre glissante (aucun étirement de personnage) : le 4:5 est agrandi
   à 1080 de large (→ 1080×1350), puis on fait glisser une fenêtre de 1080×1920 impossible…
   **non** : 4:5 est plus court que 9:16 en proportion, donc on agrandit pour couvrir la hauteur
   (1350→1920 ⇒ largeur 1536) et on fait glisser une fenêtre de 1080 de large : marge de
   déplacement horizontale de ±228 px, ce qui donne la vie sans jamais de bord noir.

## Ce qui est PROPOSÉ / GÉNÉRÉ / VALIDÉ / RENDU

| Élément | État réel |
|---|---|
| Choix d'images et de style | **validé** par l'artiste (20 / golden hour / entre deux formats) |
| Audio maître | **conservé** (aucune régénération, aucun réencodage du maître lui-même) |
| MP3 livré | dérivé du maître, réencodage AAC/MP3 à déclarer |
| Images de scènes | à générer, à contrôler une par une (aucune validation anticipée) |
| Covers | à générer, lettrage IA, contrôle 1:1 obligatoire |
| Clip / teaser | à rendre après les portes de mesure §7.0 |

## Règles techniques retenues

- 1080×1920, 9:16, pixels carrés, 30 i/s, H.264 `yuv420p`, BT.709, `+faststart`.
- Zones sûres : aucun élément essentiel en `y < 144` ni sous `y = 1574` ; `x ≥ 910` évité entre
  `y = 960` et `1690` ; paroles dans `y = 620 → 1340`, largeur mesurée ≤ 740 px.
- Clip : durée décodée mesurée **161,843 s** + **5,00 s** de carte finale = **166,843 s**.
- Images générées en **4:5 (1080×1350)**, **sans aucun texte** ; seul le moteur ajoute les mots du clip.
  Exception : covers (100 % IA, texte peint par le modèle).
- Aucune voix, musique ou bruitage généré ; la « clochette » est une forme vectorielle, sans son.

---

## RÈGLE ABSOLUE — crédit technique interdit à l'écran (demande de l'artiste, 2026-12-06)

**Le mot « Treblo » ne doit jamais apparaître dans un clip, un teaser, une cover, ni dans les
métadonnées d'un fichier livré.** Cette règle prime sur toute autre considération de crédit.

- **Écran :** aucun texte, sticker, badge, carte finale, filigrane ou générique ne peut le contenir.
  La carte finale n'affiche que `MERCI · WTBW` + titre + artiste.
- **Métadonnées :** les tags des livrables sont limités à titre, artiste, pochette. Pas de
  commentaire, pas de crédit de production, pas d'`encoder` personnalisé.
- **Noms de fichiers livrés :** `clip-gbetche-vivi-1080x1920.mp4`, `teaser-10s-1080x1920.mp4`,
  `wadjaya-gbetche-vivi.mp3`, `cover-0N-*.jpg`. Aucun ne contient le mot.
- **Documentation :** les scripts retrouvent les sources par motif (`Wadjaya - Gbètché Vivi*`),
  les fichiers de production ne recopient plus le nom complet.
- **Vérification outillée :** `scripts/06_verif_interdits.py` scanne les chaînes brutes des
  livrables ET leurs métadonnées, et sort en erreur si le mot apparaît (voir `verif-interdits.json`).

## RÉGLAGES 4:5 (demande de l'artiste)

- **Toutes les images de scènes sont générées en 4:5 portrait**, pas en 9:16 et pas en 16:9.
- Résolution de génération constatée : **928 × 1152** (ratio 4:5 exact). Mise à l'échelle de
  travail : 1080 × 1350 si un export 4:5 est demandé.
- **Le 9:16 final n'est pas une déformation** : on agrandit l'image 4:5 en *cover* vers 1080×1920
  puis on fait glisser une **fenêtre** (recadrage). Aucun étirement, aucun pixel inventé, aucun
  bord noir.
- Les covers verticales suivent le même principe : scènes 4:5, cover 9:16 par recadrage.
  La cover MP3 est l'exception imposée par le format : **1:1**.
- Les prompts de génération portent explicitement `vertical 4:5` et non « portrait 9:16 ».
