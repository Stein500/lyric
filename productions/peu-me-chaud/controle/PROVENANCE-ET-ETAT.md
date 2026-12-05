# Provenance et état du dossier restauré

**Actualisation :** l’artiste a accepté 25 scènes et autorisé le montage ; cette copie ne contient que 17 scènes et aucun export, malgré le rendu annoncé au tour précédent. Voir `../ETAT-RESTAURATION.md`. Les consignes antérieures de pause et de 30 scènes ci-dessous sont historiques, remplacées par cette décision.

## Audio fourni

- Source : `master-source.mp3`, copie exacte du fichier fourni `Peu me chaud Dsky.mp3`.
- FFmpeg a décodé **27 801 600 octets PCM s16le stéréo à 48 000 Hz**, soit **6 950 400 échantillons par canal = 144,800 s**. Durée MP3 conteneur indiquée par Mutagen : 144,84 s ; la durée décodée est retenue.
- Analyse EBU R128 FFmpeg : **−14,4 LUFS intégrés**, LRA **11,1 LU**, crête vraie **0,0 dBFS**. Silence détecté à −45 dB du temps 143,999875 s à 144,800 s ; ce n'est pas une preuve de silence absolu.
- Le fichier source porte des métadonnées `made with suno`, un identifiant Suno, une URL et une signature C2PA. Ces métadonnées indiquent une provenance associée à Suno, **sans établir à elles seules quels éléments (voix, musique, paroles) ont été générés**. La version livrée devra retirer les métadonnées héritées conformément à la demande, mais cette provenance doit rester déclarée dans le dossier. La production n'ajoute ni voix, ni musique, ni bruitage.
- Le tag source `artist=stein2000` diffère de l'indication du nom de fichier `Dsky`. La fiche choisit Dsky d'après ce fichier ; la graphie reste **non confirmée explicitement pour ce morceau**. `Daïsky` apparaît dans de vieux documents mais ne prouve pas le nom pour ce titre. Ne pas présenter ce point comme certain.
- Aucun export MP3, clip ou teaser n’est actuellement présent dans ce dossier restauré ; un rendu avait été annoncé précédemment. Audio fourni préservé ; aucun traitement musical supplémentaire effectué.

## Visuels

- 30 images de scènes demandées, y compris l'ancre. **17 fichiers uniques générés à ce stade** : `scene-00.png` à `scene-16.png`. L'ancre a été corrigée pour enlever la barbe ; les deux salves de 8 scènes ont été inspectées, et les scènes 10 et 12 régénérées pour défauts visibles. Les scènes 10 et 16 ont des mains jointes à revérifier ; voir `salve-02.json`. L'interprétation dessinée n'est pas une garantie de ressemblance parfaite.
- Les scènes 17–24 acceptées avaient été annoncées comme générées mais sont absentes du dossier restauré. Les deux couvertures restent également à générer et vérifier pour leur texte généré par IA ; aucune ne peut être déclarée conforme actuellement.
- `verses_map.json` et `CARTE-VERS.md` sont provisoires et recalculent le champ `disponible` depuis le disque ; fins et coupes non vérifiées à l'écoute.

## Blocages avant production finale

1. Retrouver ou régénérer les 8 scènes absentes afin de revenir aux 25 scènes acceptées et les inspecter.
2. Générer et vérifier les deux couvertures IA, titre « Peu me chaud », artiste choisi et « WTBW » directement dans l'image, sans retouche typographique. Échec de lisibilité = non conforme, pas de réparation par superposition.
3. Vérifier les bornes du refrain et écouter les coupes ; si impossible, déclarer l'incertitude explicitement. Le repère texte `01:24.61–01:37.64` couvre a priori un refrain de plus de 10 secondes, mais n'a pas été validé à l'écoute.
4. Terminer et réussir les contrôles de typographie, encre aux positions réelles animées, frames témoins sombre/clair, puis rendre et contrôler les médias.
5. La version intégrale du prompt v7.6 n'existe pas dans le dépôt : seuls les critères résumés dans le contexte courant sont disponibles. Ne pas inventer son texte complet.

## Instruction artiste du dernier tour

Varier parfois les scènes pour plus d’inclusivité. Des personnages secondaires divers apparaissent aux scènes 10 et 13 ; conserver le personnage principal reconnaissable. L’artiste a depuis donné son signal pour lancer le montage.
