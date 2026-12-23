# Livraison — Rasengan Chidori · Vent et Foudre (v3 Naruto uniquement)

Commit figé des vidéos : `fd15c03bb4edcfb6ccf20f28a143ddcc824623ed`
(vérifié par l'API GitHub : existence et tailles). Téléchargement : `COMMANDES-TERMUX.txt`.

## Captions proposées

**9:16 / teaser**
Rasengan, Chidori dans les mains 🌀⚡ Je façonne le vent en spirale, je tombe et je me relève avec la foudre. On avance sans peur, en confiance — la victoire est validée !
#Rasengan #Chidori #Naruto #VentEtFoudre #WTBW #BattleBeats #Bénin #Musique #Clip #OnAvance

**5.5:7**
Le vent et l'éclair réunis dans les mains 🌀⚡ Tourbillon d'énergie, éclair divin — deux forces, un seul esprit. Rien ne peut nous stopper.
#Rasengan #Chidori #Naruto #VentEtFoudre #WTBW #Énergie #Force #Confiance #Bénin #Clip

## Fichiers livrés

| Fichier | Format | Images | Durée | Taille |
|---|---|---|---|---|
| `livrables/clip-naruto-9x16.mp4` | 1080×1920, 30 i/s | 5113 | 170,433 s | 50 437 874 o |
| `livrables/clip-naruto-5x7.mp4` | 1100×1400, 30 i/s | 5113 | 170,433 s | 48 027 467 o |
| `livrables/teaser-naruto-9x16.mp4` | 1080×1920, 30 i/s | 300 | 10,000 s | 3 352 331 o |
| `covers/cover-verticale-1-duel.jpg` | 1080×1350 | — | — | verticale principale proposée |
| `covers/cover-carree-1-duel.jpg` | 1080×1080 | — | — | carrée principale proposée |

+ 4 autres covers en propositions (`covers/`, lettrage 100 % généré et vérifié à 1:1).
MP3 : non livré (`MP3_DELIVERY = false`). Le 4:5 n'est plus produit (remplacé par le 5.5:7 à la demande).

## Contrôles réels (`qa/controle.json`)

- H.264/AAC, 30 i/s, BT.709, faststart : oui, sur les 3 vidéos.
- **Crédits interdits : 0 occurrence** sur l'ensemble des octets de chaque fichier ;
  test à l'envers du scanner positif (un mot volontairement ajouté est détecté).
- Noir standard : 0 segment. Noir strict (0.98) : relevé sur les scènes de nuit (14/4/1).
- Gels : 0 aux deux seuils. Audio : -14,7 LUFS, LRA 5,7, crête vraie -0,5 dB (clips).
- Paroles : largeur maximale mesurée 740 px ; encre/halo adaptatifs vérifiés sur témoins ;
  aucun texte pendant les crédits parlés (frames t=7 s et t=156 s) ; intro = titre seul,
  outro = « MERCI · WTBW · Rasengan Chidori ».
- Non vérifié : l'audio n'a pas été écouté — bornes du teaser (13,91 s + 10 s) d'après le LRC.

## Déclaration IA

Visuels des scènes et des covers : 100 % générés par IA (aucune image d'écran de l'anime).
Audio : maître conservé du dépôt, jamais généré. Traitements : normalisation 5.5:7 des scènes,
moteur de paroles (halo solide, encre adaptative), encodage H.264 faststart.
Personnages : Naruto (et Sasuke/Kakashi dans les covers/archives) relèvent d'une œuvre
sous droit d'auteur — usage fan-made à la demande explicite de l'artiste.
