# Production — En Dessous - Le Monstre Réveillé

État : fiche, innovation, plan de scènes, scripts et carte de vers provisoire. Le maître et le LRC restent à la racine du dépôt; le dossier ne recopie pas leur nom complet. Aucun master n'est modifié. La première salve reste incomplète : 9 fichiers image générés, 7 acceptables à première vue, 2 à régénérer, 1 manquant après blocage de génération. Le quota de 10 générations de ce tour est atteint; aucun autre appel image ne sera fait dans ce tour.

## Environnement de reproduction

```sh
python3 -m venv .venv
.venv/bin/pip install -r productions/en-dessous-monstre-reveille/requirements.txt
```

Le script utilise le binaire FFmpeg fourni par `imageio-ffmpeg` et le paquet `mutagen` pour les tags ID3. Les scripts recherchent la source par motif, pas par nom de fichier complet.

## Étapes

1. `INNOVATION.md` et `scene_plan.json` sont annoncés avant génération.
2. Générer les scènes en deux salves de 10; l'ancre est la scène 01.
3. `scripts/build_verses_map.py` construit `verses_map.json` et `CARTE-VERS.md`; les fins inconnues restent `null`.
4. Après les deux salves et les contrôles visuels, générer les deux covers IA puis rendre clip, teaser et MP3.
5. `scripts/render_video.py --mode clip` et `--mode teaser` produisent les vidéos; `scripts/scan_deliverables.py` scanne les livrables. Le scanner récupère le nom technique à masquer depuis le LRC source en mémoire et ne l'écrit pas dans le rapport.

Les timings de fin sont provisoires tant qu'aucune écoute humaine n'a été faite. Ne pas annoncer un contrôle visuel, audio ou de typo qui n'a pas eu lieu.
