# Contrôle des exports

| Export | Taille | Images | Durée conteneur | Gels détectés |
|---|---:|---:|---:|---:|
| clip-9x16.mp4 | 1080 × 1920 | 5 247 | 174,90 s | 0 |
| clip-4x5.mp4 | 1080 × 1350 | 5 247 | 174,90 s | 0 |
| teaser-9x16.mp4 | 1080 × 1920 | 300 | 10,00 s | 0 |

Les trois vidéos sont à 30 images/s. Recherche des gels avec `freezedetect=n=-50dB:d=2` sur la vidéo décodée. Chaque clip a été comparé au master sur les 160 premières secondes après décodage mono 8 kHz : corrélation 0,9997. L'audio est réencodé en AAC et la carte finale ajoute du silence. Les tags globaux MP4 sont absents.

Les scènes sont animées par recadrage mobile ; les transitions entre scènes sont des fondus. Les paroles ont une entrée animée et un halo, le badge alterne, et un filet progresse. Le contrôle des noms et octets est dans `CONTROLE-LIVRABLES.txt` ; le contrôle positif synthétique y est également consigné.

## Réserves

- Les fins de vers restent estimées, plafonnées à cinq secondes et non validées à l'écoute. Le teaser commence à 41,40 s et coupe le troisième vers du refrain.
- Les recadrages, le dégagement des visages et la lisibilité/contraste de tous les vers ne sont pas contrôlés sur toute la durée ; le contrôle des octets ne remplace ni OCR ni écoute ni contrôle complet des métadonnées.
- Les stickers, vagues, étincelles et clochette demandés ne sont pas ajoutés. La progression typographique n'est pas un calage mot à mot ; les animations ne satisfont pas nécessairement tous les critères du cahier des charges.
- Les scènes et couvertures ont été adaptées depuis des résolutions inférieures : elles ne sont pas natives aux dimensions finales.
