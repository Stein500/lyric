# LIVRAISON v7.4 — « Je vois flou » · WTBW

SHA de référence : **60e676e8090f11bc03796a526ca507db268209d9**
Branche : `arena/d75b1d6c-lyric` · dépôt public `Stein500/lyric`

## Innovation annoncée avant génération
**Lisibilité adaptative pigmentaire.** Le moteur mesure la luminance réelle du fond sous chaque
vers et choisit l'encre : crème sur fond sombre (< 92), noire sur fond clair (> 150), dorée entre
les deux. Ce n'est ni un voile ni une plaque : la couleur des glyphes s'adapte.
Journal vérifiable : `qc/luminance-log.jsonl` (frame, vers, luminance mesurée, encre retenue).
**Chaos déterministe** : chaque glyphe a rotation/échelle/décalage pseudo-aléatoires mais
reproductibles (graine = index du vers). Vérifié : 0 collision de glyphes, largeur max 728 px.

## Fichiers et tailles réelles (API GitHub = local)
| Fichier | Octets |
|---|---|
| video/Je-vois-flou-WTBW-v74-git.mp4 | 60 329 729 |
| video/Teaser-WTBW-10s.mp4 | 6 638 573 |
| audio/Je-vois-flou-WTBW-v74-MASTER.mp3 | 7 495 500 |
| covers/Cover-A-WTBW-1080x1920.jpg | 633 401 |
| covers/Cover-B-WTBW-1080x1920.jpg | 697 205 |
| covers/Cover-A-WTBW-1080x1080.jpg | 364 370 |

## Commandes Termux — une ligne, séparateur `;`

```
pkg install -y curl; termux-setup-storage; mkdir -p /storage/emulated/0/Download/je-vois-flou
```

```
cd /storage/emulated/0/Download/je-vois-flou; curl -fL --retry 5 --retry-delay 3 -C - -O https://raw.githubusercontent.com/Stein500/lyric/60e676e8090f11bc03796a526ca507db268209d9/productions/je-vois-flou/video/Je-vois-flou-WTBW-v74-git.mp4; termux-media-scan -v Je-vois-flou-WTBW-v74-git.mp4
```

```
cd /storage/emulated/0/Download/je-vois-flou; curl -fL --retry 5 --retry-delay 3 -C - -O https://raw.githubusercontent.com/Stein500/lyric/60e676e8090f11bc03796a526ca507db268209d9/productions/je-vois-flou/video/Teaser-WTBW-10s.mp4; termux-media-scan -v Teaser-WTBW-10s.mp4
```

```
cd /storage/emulated/0/Download/je-vois-flou; curl -fL --retry 5 --retry-delay 3 -C - -O https://raw.githubusercontent.com/Stein500/lyric/60e676e8090f11bc03796a526ca507db268209d9/productions/je-vois-flou/audio/Je-vois-flou-WTBW-v74-MASTER.mp3; termux-media-scan -v Je-vois-flou-WTBW-v74-MASTER.mp3
```

```
cd /storage/emulated/0/Download/je-vois-flou; curl -fL --retry 5 --retry-delay 3 -C - -O https://raw.githubusercontent.com/Stein500/lyric/60e676e8090f11bc03796a526ca507db268209d9/productions/je-vois-flou/covers/Cover-A-WTBW-1080x1920.jpg; termux-media-scan -v Cover-A-WTBW-1080x1920.jpg
```

```
cd /storage/emulated/0/Download/je-vois-flou; curl -fL --retry 5 --retry-delay 3 -C - -O https://raw.githubusercontent.com/Stein500/lyric/60e676e8090f11bc03796a526ca507db268209d9/productions/je-vois-flou/covers/Cover-B-WTBW-1080x1920.jpg; termux-media-scan -v Cover-B-WTBW-1080x1920.jpg
```

```
cd /storage/emulated/0/Download/je-vois-flou; curl -fL --retry 5 --retry-delay 3 -C - -O https://raw.githubusercontent.com/Stein500/lyric/60e676e8090f11bc03796a526ca507db268209d9/productions/je-vois-flou/covers/Cover-A-WTBW-1080x1080.jpg; termux-media-scan -v Cover-A-WTBW-1080x1080.jpg
```

Vérification : `ls -l /storage/emulated/0/Download/je-vois-flou`
