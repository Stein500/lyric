# INNOVATION — « I'm not afraid » (DSKY WTBW)

**Spécification :** PROMPT UNIVERSEL v8.3 · **Annoncée avant génération — §0.4.**
**Moteur :** réutilisé de `productions/wanyiyi` (§15), copié puis adapté.

## SIGNATURE UNIQUE : la médaille ensō à cœur battant + badge croisé artiste

**Concept :** la production porte une **médaille de progression circulaire (ensō)**
obligatoire, tracée à la main au pinceau, qui **s'ouvre et se referme avec la
progression du clip**. Une **tête de lecture en cœur** parcourt le cercle et **bat
avec l'audio** (le motif du cœur gonfle au rythme du volume). Au centre, un
**badge animé en fondu croisé** alterne l'artiste (`DSKY WTBW`) et la signature
`WTBW` — jamais superposés, un seul nom visible à la fois.

**Pourquoi c'est unique :**
- **Clip (9:16 et 5.5:7) :** la médaille ensō + cœur battant + badge croisé vivent
  en permanence, synchronisés sur la progression et l'audio.
- **Teaser 10 s :** même médaille, mais sa progression est ramenée sur la durée
  propre du teaser (10.00 s = 300 images) ; le cœur bat sur l'extrait du refrain.
- **Cover :** lettrage fixe 100 % IA, aucun dispositif animé.

**Cohérence des trois livrables :** le dispositif animé (ensō + cœur + badge) est
réservé aux clips et au teaser ; la cover reste une image fixe, conformément à la
séparation des formats.

**Vérification :** `controler.py` détecte la position réelle du cœur sur le cercle
à plusieurs instants (par recherche de forme, sans indice) et la compare à la
progression attendue ; sortie code 0 uniquement si tous les points concordent.

**Annonce :** 2026-12-28, avant la première génération de scènes (2 salves de 10).
