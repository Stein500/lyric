# FICHE DE PRODUCTION — v7.7 §4

```text
TITRE EXACT              : TU ES TROP BELLE
ARTISTE À L'ÉCRAN        : DSKY
LANGUES                  : FR (paroles) + EN (refrain « I'm scared of you ») — mode hybride B
                           conservé du morceau (VO peinte + pilule de traduction FR)
AUDIO MAÎTRE             : source conservée, jamais générée, désignée par motif `Tu es trop belle*`
                           (205,08 s décodées) — jamais retouchée, aucun traitement de contenu
PAROLES / HORODATAGES    : `Tu es trop belle.txt` (50 lignes horodatées, source de vérité)
CRÉDITS INTERDITS        : TechStein · Wolof TechStein · beat wê · Wolof TechStein beat wê
                           · toute expansion du sigle WTBW — 5 lignes « tag » du LRC masquées
                           `credit_technique` (jamais affichées : §2.2)
FORMAT DES SCÈNES        : 4:5 natif — OBTENU 928×1152 (le format « outil » nommé par §3.1),
                           ratio 0,8055, sur les 10 scènes s-01..s-10 ; pas de recadrage de
                           génération nécessaire (le prompt « vertical 4:5 portrait format » a été
                           respecté par l'outil)
MODE                     : PAROLES DÉFILANTES ANIMÉES, ÉCRITURE CHAOTIQUE (+ pilule FR karaoké
                           sur les refrains EN — voir INNOVATION.md)
IMAGES DE SCÈNES         : 10, en 1 salve de 10 (covers non comptées) — s-01..s-10 GÉNÉRÉES et
                           inspectées ; s-02 À RÉGÉNÉRER (murs avec glyphes pseudo-lettres,
                           non conforme §7 NO TEXT AT ALL — pas de retouche manuelle, §2.5)
INNOVATION               : pilule de traduction karaoké — INNOVATION.md, annoncée AVANT génération
ANIMATIONS DES PAROLES   : onde sinusoïdale verticale lente + dérive horizontale douce, fondus
                           12 % entrée / 10 % sortie, désordre pseudo-aléatoire déterministe borné
                           (§7.1), énergie croissante au refrain, auto-ajustement 66→46 px
STYLE ET PALETTE         : SEINEN N&B (tramage halftone, contrastes durs, pluie fine) — choix
                           verrouillé du morceau ; encre adaptative crème/noir/or (§7.2)
PERSONNAGE / ANCRE       : même protagoniste fictif de la série (jeune homme, cheveux sombres
                           ébouriffés, veste noire technique col monté, tenue fermée) — ancre s-01,
                           cohérence par image de référence artistique de la série
REFRAIN                  : « I'm scared of you » ×2 — fenêtres source ≈ [13,25→26,38],
                           [79,71→93,09], [161,54→174,82] s — identifié
TEASER (1 seul, 10,00 s) : extrait maître [161,54 → 171,54] s (refrain final : double hook
                           « I'm scared of you » + début de « T'es trop belle… ») — concept « hook
                           + pilule + écriture chaotique » ; statut : à produire ; la coupe
                           stricte à 171,54 s coupe une syllabe tenue de la ligne suivante —
                           meilleur compromis (début calé pile sur le hook), signalé à la livraison
COUVERTURES              : 2 — verticale 9:16 + carrée 1:1 (pochette MP3), texte 100 % IA demandé
                           lettre par lettre dans le prompt, vérifié 1:1 ; statut : à produire
DOSSIER                  : productions/tu-es-trop-belle/
```

## Écarts de zones consignés (§6)

- Bande de paroles abaissée à **y 640 → 1340** (au lieu de 620) : sources 4:5 recadrées, visage
  descendant vers y ≈ 560 — priorité « visage dégagé » (§6, écrit ici comme demandé).
- Bande de visage protégée : aucun glyphe sous y = 640 ni au-dessus de y = 1340.
- Zone TikTok x ≥ 910 / y 960→1690 évitée par tous les éléments essentiels.

## Textes autorisés à l'écran (liste blanche §2.1)

TU ES TROP BELLE · DSKY · WTBW · MERCI · les 50 lignes du LRC SAUF les 5 lignes `credit_technique` ·
les mots de la pilule FR (traduction des refrains EN) · CLIQUE SUR + · LIKE & PARTAGE ·
Commente si tu aimes. **Rien d'autre.**
