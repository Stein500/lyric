# Contrôles des maquettes — non définitif

Les trois vidéos dans `travail/` sont des montages de travail, pas les livrables définitifs.

| Fichier | Dimensions | Images décodées | Durée conteneur |
|---|---:|---:|---:|
| clip-9x16-maquette.mp4 | 1080 × 1920 | 5 247 à 30 i/s | 174,90 s |
| clip-4x5-maquette.mp4 | 1080 × 1350 | 5 247 à 30 i/s | 174,90 s |
| teaser-maquette.mp4 | 1080 × 1920 | 300 à 30 i/s | 10,00 s |

Les clips comprennent le morceau puis environ cinq secondes de carte finale. Les balises globales des MP4 ont été supprimées. Un contrôle limité des noms et octets est consigné dans `CONTROLE-PROVISOIRE.txt` ; il ne vérifie pas les images par OCR, le son, toutes les métadonnées ni les encodages alternatifs.

## Points bloquants

- Les images de fond sont fixes. Avec `freezedetect=n=-50dB:d=2`, le nombre de débuts de gels détectés est de **33** en 9:16, **35** en 4:5 et **2** dans le teaser. Ces chiffres indiquent un échec, pas une conformité.
- Les fins de vers sont estimées et plafonnées à cinq secondes, sans écoute de validation. Les horodatages de début viennent du LRC ; le teaser coupe la troisième ligne du refrain.
- Les recadrages et l'absence de superposition avec les visages ne sont pas vérifiés sur tous les plans. Un chevauchement du badge a été corrigé sur une image témoin du 4:5 ; ce seul contrôle ne suffit pas.
- La sélection de couleur emploie les percentiles P10/P90 calculés sur la zone des paroles du fond, mais le contraste réel de chaque mot n'a pas été validé. Halo, animations, badge, stickers, transitions et clochette ne sont pas tous conformes aux exigences finales.
- Les scènes originales et couvertures ont été générées sous les résolutions cibles puis adaptées ; elles ne sont pas natives en 1080 × 1350 / 1080 × 1080.
- Contrôles sonores, sûreté de l'ensemble des zones, texte image par image, métadonnées complètes et scanner final restent à faire.
