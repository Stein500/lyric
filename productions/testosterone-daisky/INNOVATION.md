# INNOVATION — « Testostérone » (v8.5 §0.4)

**Annoncée avant toute génération.**

- **Signature unique du teaser : « ENCRES VIVANTES ».** Dans le teaser uniquement (refrain entier, 12,00 → 37,00 s, 5:8), les cases du storyboard se dessinent à l'encre rouge sang en temps réel, trait par trait, au rythme des frappes du refrain ; le dernier trait referme l'ensō autour du mot « ROI » à la dernière seconde.
- **Vérification prévue :** frames dédiées à 12,5 / 18,5 / 25,5 / 32,5 / 36,5 s sur le teaser, comparaison avec les frames correspondantes du clip et de la cover (élément absent).
- **Corrections artistique / techniques de cette reprise :**
  - A : pop WTWB + clochette déplacés hors de la bande des paroles, avec test par frame `bbox(pop) ∩ bbox(paroles) = 0` (+12 px) et apparition non retardée sur les fenêtres libres.
  - B : style **storyboard** consigné ici et dans `production.json` avant la première génération, constant sur les 24 scènes et la cover.
  - C : re-minutage des vers par décalage d'un intervalle vers l'avant, validé par corrélation spectrale sur le maître (refrains détectés à 12,00 / 73,94 / 160,64 s contre 17 / 80 / 160 s annotés).
