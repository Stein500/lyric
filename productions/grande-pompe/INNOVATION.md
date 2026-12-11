# INNOVATION — annoncée AVANT génération

**Décision (§4 fiche) : étincelles d'or pilotées par la section.**

À chaque entrée de refrain (i.e. à chaque timestamp des lignes de refrain), le moteur
émet un gerbe d'étincelles dorées vectorielles (particules déterministes, graine fixe)
en haut du cadre, qui retombent et s'estompent sur ~2,5 s. En couplet, seule une
scintillation rare (≤ 3 particules) subsiste.

**Comment elle sera vérifiée (§11, §12.4) :**
1. frames témoins extraites à 00:42,44 (entrée refrain 1) et 00:15,49 (couplet) ;
2. comptage des pixels « dorés » (R>190, G 140–215, B<110) dans la bande haute (y<620) :
   le gerbe du refrain doit compter **au moins 5×** les pixels dorés du couplet ;
3. le comptage est publié dans `reports/rapport_innovation.json`.

**Ce qui peut échouer (déclaré d'avance) :** si le comptage n'atteint pas le facteur 5,
l'innovation est déclarée **non validée** et le clip est livré en l'état avec la mention ;
on ne truque pas le rapport.
