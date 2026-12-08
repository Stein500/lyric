# CONTRÔLES RÉELS — Joyeux Noël au Bénin, V2 anime (v7.6 §11)

Mesures exécutées le 2026-12-06 avec ffmpeg imageio-ffmpeg n9.0.2. Les états mesuré,
visuellement contrôlé et non mesuré sont explicitement distingués.

## Sources anime V2

- **20/20** fonds générés en anime Noël béninois festif, tous au format 4:5 portrait :
  scène 01 = 1122×1402 (ratio 0,8003) ; scènes 02–20 = 928×1152 (ratio 0,8056).
- Inspection visuelle des planches `fonds-anime-v2/controle-*.jpg` : aucun texte,
  lettre, chiffre, logo, watermark, drapeau ou QR code visible ; héroïne fictive
  cohérente ; visages/action en haut et bande centrale-basse réservée aux paroles.
- Les 20 fichiers V2 ont remplacé `fonds/scene-01.jpg` à `fonds/scene-20.jpg`.
  Détails : `fonds-anime-v2/CONTROLE-V2.md`, `fonds-anime-v2.json`.

## Clip V2 anime

- Fichier : `livrables/clip-joyeux-noel-au-benin.mp4` — **81 Mo**.
- Durée : **113,67 s** affichée (maître 108,68 s + carte finale 5,00 s, arrondi conteneur).
- Vidéo : H.264 High, yuv420p progressif, **1080×1920**, 30 i/s, **3410 frames** décodées.
- Audio : AAC 48 kHz stéréo, 199 kb/s ; réencodage déclaré du maître conservé.
- Réencodage livraison : vidéo H.264 6M pour rester sous 100 Mo Git ; AAC préservé.
- Loudness ebur128 : I **−14,1 LUFS**, LRA **6,0 LU**, true peak **−0,9 dBFS**.
- `blackdetect=d=0.05:pix_th=0.10` : aucun intervalle noir.
- `freezedetect=n=−33dB:d=2.5` : aucun gel détecté.
- Faststart : `moov@36` avant `mdat@122855`.
- Planche : `livrables/planche-contact.jpg`, 3240×2880, 18 tuiles de 540×960
  (intro, vers 01–16, outro) — inspection visuelle : orthographe et accents relus,
  visages dégagés, encre adaptative lisible, direction anime cohérente.
- Journal : `journal-lisibilite.json`, 16/16 à 0 collision, largeurs **675–740 px**
  (limite respectée). Encre mesurée : crème, dorée ou noire selon luminance.
- Signature visible : inspection de la planche V2 et audit des appels de dessin
  (`d.text` / `draw_centered`) : **WTBW uniquement ; aucun « Treblo » rendu à l'écran**.

## Teaser V2 anime — unique

- Fichier : `livrables/teaser-joyeux-noel-au-benin.mp4` — **8,8 Mo**.
- **10,00 s**, **300 frames**, 1080×1920, H.264 High yuv420p, 30 i/s.
- Source : [70,91 ; 80,91], vers 13–16 ; audio AAC 48 kHz stéréo 196 kb/s, réencodage déclaré.
- `blackdetect` : aucun noir ; `freezedetect` : aucun gel.
- Faststart : `moov@36` avant `mdat@12379`.
- Compromis documenté : 0,42 s de queue sans paroles pour respecter la durée stricte.

## MP3 + APIC

- Fichier : `livrables/joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3` — **4,4 Mo**.
- 48 kHz, stéréo, CBR 320 kb/s, durée lue 108,70 s.
- Tags vérifiés : titre « Joyeux Noël au Bénin — Le Cœur en Or », artiste « Treblo ».
  Cette métadonnée audio n'est pas un élément visuel du clip ni du teaser.
- APIC vérifié avec Mutagen : **1** front cover JPEG, type 3, `Front cover`, 165 361 octets.
- Loudness ebur128 : I −14,1 LUFS, LRA 6,0 LU, true peak −0,8 dBFS.

## Covers IA

- `covers/cover-verticale-anime.jpg` : 928×1152, 4:5.
- `covers/cover-carree-anime.jpg` : 1024×1024, 1:1 ; intégrée en APIC.
- Inspection visuelle : texte peint par IA, lisible et exact : « JOYEUX NOËL »,
  « AU BÉNIN », « LE CŒUR EN OR », « WTBW » ; aucun « Treblo » visible.
- Aucun lettrage n'a été ajouté après génération. Voir `covers-anime-v2.json`.

## Limite connue

L'écoute humaine du calage n'a pas été mesurée. Les fins de vers demeurent `null` dans
le LRC et les fins de rendu sont provisoires ; c'est à confirmer à l'écoute.
