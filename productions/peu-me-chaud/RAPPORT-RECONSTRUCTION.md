# Reconstruction — Peu me chaud · Dsky

## Résultat et état

Ces médias sont de **nouveaux rendus**, non identiques à ceux perdus. Ils utilisent les 17 scènes récupérées, chacune employée au moins une fois ; les huit autres scènes de la version acceptée à 25 sont perdues. Les 50 affectations sont disponibles (`verses_map.json`). Le nom Dsky est déduit du fichier source, pas confirmé explicitement ; le tag du maître indique `stein2000`.

- Clip `livrables/Peu-me-chaud-clip.mp4` : **149,800 s / 4494 images**, soit les 144,800 s décodées du maître + carte de 5 s.
- Teaser unique `livrables/Peu-me-chaud-teaser.mp4` : **10,000 s / 300 images**, extrait 84,600–94,600 s du maître autour du refrain indiqué à 84,61 s dans les paroles. Découpage aligné sur une image de 30 fps.
- Vidéos : H.264, yuv420p, 1080×1920 pixels carrés, 30 fps, BT.709, AAC 48 kHz stéréo ; atome `moov` avant `mdat`. Toutes les images ont été comptées (`controle/ffprobe-reconstruction.txt`).
- MP3 `livrables/Peu-me-chaud-Dsky.mp3` : 320 kb/s CBR, 48 kHz stéréo, réencodé avec pertes à partir du MP3 fourni, sans ajout ni limiteur. Métadonnées héritées retirées ; titre, artiste et APIC carré écrits et relus, ainsi que le tag encodeur `TSSE` créé par FFmpeg.
- Covers `covers/cover-carree.png` et `covers/cover-verticale.png` : images générées par IA avec le titre, Dsky et WTBW directement dans l'image. Elles ont été inspectées ; la verticale n'est pas exactement au ratio 9:16. Voir `controle/COUVERTURES.md`.
- Pas de voix, musique, effet ou bruitage ajoutés. Le maître source comporte des métadonnées associées à Suno : cette indication ne suffit pas à préciser quels éléments sont générés. Les visuels sont générés par IA ; les paroles du clip ont été composées séparément par script.

## Calage et limites artistiques

Les débuts viennent des horodatages écrits, quantifiés à l'image près ; les fins de vers et les coupes ne sont **pas validées à l'écoute**. Pour éviter qu'une parole reste affichée durant de longues pauses, le texte disparaît après 5 s maximum ; cette règle peut effacer une syllabe encore chantée. La fin du teaser à 94,6 s tombe après une ligne démarrant à 94,10 s : elle peut couper une phrase ou syllabe. L'écoute et la correction manuelle restent nécessaires avant publication définitive.

L'écriture utilise la police manuscrite Kalam, une rotation et une taille déterministes par glyphe, une ondulation indépendante, une dérive du fond et des fondus du texte. Le texte apparaît vers par vers : **il ne défile pas continûment**. Le filet de progression est mis à jour par vers et non continûment ; le badge alterne mais se réinitialise à chaque vers. Les changements de fonds sont des coupes, pas des fondus ; les étincelles, stickers et clochette silencieuse ne sont pas présents. Plusieurs cadrages peuvent ne pas garder le visage au-dessus de y=560 ; les captures contrôlées ne constituent pas une vérification exhaustive. Ces écarts interdisent de présenter le résultat comme intégralement conforme au prompt v7.6.

## Contrôles techniques

- `controle/encre-reconstruction.json` : pour 50 vers, mesure de 32 positions animées sur la première seconde et sélection d'une couleur stable par vers ; maximum mesuré **737 px**, tracking inclus ; 50 encres crème. Cette vérification ne couvre pas chaque image ni la durée complète des plans. Les témoins de bascule sombre/crème et clair/noir sont **synthétiques** (`encre-temoin-sombre.jpg`, `encre-temoin-clair.jpg`) ; la bascule sur fond réel n'a pas été démontrée. Recadrage vidéo arrondi à deux pixels et compression non mesurés au pixel près. Collisions vérifiées sur les boîtes de base, sans certification optique de tous les contours et toutes les images animées.
- Quelques images du clip et du teaser ont été examinées (`controle/reconstruction-*.png`), pas toutes les frames ni tous les vers. La zone de paroles prévue reste dans le cadre sûr, mais les zones faciales et les commandes d'application n'ont pas été vérifiées exhaustivement.
- `blackdetect=d=0.05:pix_th=0.10` détecte les cartes sombres avec texte de 0 à 4,267 s et 144,8 à 149,767 s ; ce ne sont pas des images entièrement noires. `pix_th=0.98` signale quasiment tout le clip, seuil volontairement très haut et non preuve de noir complet. Voir le journal `controle/black-freeze-reconstruction.txt`.
- `freezedetect=n=-33dB:d=2.5` signale l'intro statique de 0 à 4,267 s, puis 18,367–21,233 s, 98,9–102,467 s, 120,4–124,167 s, 129–131,5 s et 141,933–144,8 s ; la carte finale statique débute à 144,8 s et se poursuit jusqu'à la fin. Certaines portions sont faiblement animées mais restent détectées comme gelées au seuil demandé. On ne revendique pas zéro gel.
- Mesures EBU R128 avec crête vraie (`controle/ebur128-reconstruction.txt`) : clip −14,4 LUFS, LRA 11,2 LU, −0,6 dBTP ; teaser −13,2 LUFS, LRA 1,7 LU, −1,1 dBTP ; MP3 −14,4 LUFS, LRA 11,1 LU, **+0,1 dBTP**, sans limiteur.
- Les empreintes de tous les médias sont dans `controle/sha256-reconstruction.txt`. Aucun ne dépasse 50 Mio.

## Reproduction

`python3 scripts/build_plan.py`, puis `python3 scripts/reconstruire_clips.py` depuis ce dossier ou le dépôt. Dépendances : Python 3, Pillow, NumPy et imageio-ffmpeg avec libx264. Les intermédiaires sont placés dans `.cache/peu-rendu/`. Le prompt v7.6 complet a été retrouvé dans le dépôt sur `arena/d75b1d6c-lyric` et copié ici. Les commandes Termux de téléchargement doivent être vérifiées séparément sur le SHA effectivement publié.
