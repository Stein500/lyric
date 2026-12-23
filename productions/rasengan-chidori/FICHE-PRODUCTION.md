# Fiche de production — Rasengan Chidori (Vent et Foudre)

```
TITRE EXACT              : Rasengan Chidori
SOUS-TITRE / ALBUM       : Vent et Foudre
ARTISTE À L'ÉCRAN        : non confirmé — badge animé WTBW ↔ titre, aucun nom inventé
LANGUES                  : français, langue béninoise
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif Rasengan*.ogg
PAROLES / HORODATAGES    : Rasengan*.lrc (cp1252), 58 vers, 2 vers-crédit masqués
CRÉDITS INTERDITS        : aucun à l'écran, dans les tags, les octets ou les noms de fichiers
FORMAT DES SCÈNES        : 4:5 natif — générées ~912×1136, normalisées 1536×1920 sans étirement
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE, ×2
POLICE / TAILLE          : Caveat 700 — base 132 px, échelle 132→116→100→86→74→64→56→48, 5 lignes max, largeur ≤ 740 px
IMAGES DE SCÈNES         : 20 (ancre comprise), en 2 salves de 10 — salve A faite, salve B au prochain tour
FORMATS DE LIVRAISON      : 9:16 (1080×1920) + 4:5 (1080×1350) — zones sûres du prompt v8.0 §6
MOTEUR                    : réutilisé de productions/wanyiyi (branche arena/c406c32a-lyric),
                            lui-même issu de la recette « Nés Pour Briller » :
                            halo solide opaque, encre P10/P90, badge animé même habillage
STYLE ET PALETTE         : anime cinématographique épique Bénin × tempête —
                            spirale de vent cyan, foudre violette et or, lagune de Porto-Novo, savane, baobab
PERSONNAGE / ANCRE       : homme béninois fictif ~30 ans, peau brune foncée, dégradé court, barbe nette,
                            tunique fermée indigo broderie blanche/or, écharpe tissée ;
                            femme (scène 09) : longues tresses perles d'or, tenue fermée indigo/or.
                            Visage haut (menton < ~35–40 %), torse bas calme, coin haut-gauche calme.
REFRAIN                  : [9,66–33,69], [60,36–81,95], [121,0–146,0] provisoires (d'après le LRC)
TEASER (1 seul, 10,00 s) : 9:16 — provisoire source [13,91–23,91], à confirmer après les images
COUVERTURES              : ≥ 2, 100 % IA texte compris — à générer après les scènes
MP3                      : option MP3_DELIVERY = false (défaut v8.0)
OPTIONS                  : REFRAIN_GIF / MAKING_OF / ALT_GRADE / MOTION_COVER = false
DOSSIER                  : productions/rasengan-chidori/
```

## État au 2026-12-23 (tour 1 — images d'abord)

- Moteur copié depuis le dépôt « Nés Pour Briller » via `productions/wanyiyi`
  (scripts + Caveat-700.ttf) : `scripts/moteur.py`, `rendre.py`, `construire_cartes.py`,
  `controler.py`, `scan_deliverables.py`, `normaliser_scenes.py`, etc.
- `verses_map.json` construit : 58 vers, les 2 vers de crédit parlé sont conservés
  avec `texte_affiche: null` et `masque: "credit_technique"` (filtre aussi au rendu).
- **Salve A livrée : scènes 01–10** (`scenes/salve-a/`), ancre comprise, normalisées 4:5 exact.
  Contrôle visuel sur planche-contact (`qa/CONTACT-salve-a.jpg`) : même personnage,
  même tenue, visages hauts, **aucun texte** dans les images.
- **Salve B livrée : scènes 11–20** (`scenes/salve-b/`), générées 928×1152 avec l'ancre en
  référence, normalisées 4:5 exact. Contrôle visuel : `qa/CONTACT-salve-b.jpg` et
  `qa/CONTACT-20-scenes.jpg` — même héros, visages hauts, **aucun texte**.
- **20/20 images terminées.** Reste : covers 100 % IA (texte compris), puis rendus.

## Adaptations du moteur faites (tour 2)

1. `moteur.py` : motif source `Rasengan*.ogg` ; badge `('WTBW', 'Rasengan Chidori')` ;
   cartes intro/outro au titre exact ; stickers WTBW recalés sur les silences du refrain.
2. `construire_cartes.py` réécrit pour ce morceau + `controler.py` : motif `Rasengan*.lrc`,
   54 plans calés sur les débuts de vers (aucune scène adjacente répétée), refrains provisoires,
   aucune traduction. Exécuté : `verses_map.json`, `plans.json`, `CARTE-VERS.md` régénérés.
3. `rendre.py` : teaser provisoire 13,91 + 10,00 s, à confirmer sur l'audio.
4. `visages.json` : boîtes **provisoires** 01–20, à vérifier sur frames avant rendu.
