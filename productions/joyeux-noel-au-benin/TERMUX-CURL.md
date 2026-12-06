# Téléchargements Termux — Joyeux Noël au Bénin

Les URLs ci-dessous sont figées sur le commit Git **`e69c1f677ebe16a99f8fd775107ee9f11297167f`**. Elles ne dépendent pas de la branche et resteront donc liées exactement à cette version des fichiers.

Prévoir environ 105 Mo à télécharger et au moins 250 Mo libres pour l'enregistrement et la lecture du clip.


> **Important V2 anime :** les commandes ci-dessous pointent sur le SHA pré-anime et des clips antérieurs où l’ancien habillage pouvait afficher « Treblo ». Elles sont retirées de la livraison courante. Ne les utilisez pas. Les nouvelles commandes seront publiées après le rerendu final V2, dont la signature visible est exclusivement `WTBW`.

## Préparer Termux

```sh
pkg update -y && pkg install -y curl
termux-setup-storage
mkdir -p "$HOME/storage/downloads/Joyeux-Noel-au-Benin"
cd "$HOME/storage/downloads/Joyeux-Noel-au-Benin"
```

Accepter l'autorisation Android lorsque Termux le demande. Les fichiers seront dans **Téléchargements/Joyeux-Noel-au-Benin**.

## Télécharger les trois livrables

Ces commandes reprennent proprement un téléchargement interrompu avec `-C -` et n'écrasent le fichier final qu'après réussite.

```sh
BASE='https://raw.githubusercontent.com/Stein500/lyric/e69c1f677ebe16a99f8fd775107ee9f11297167f/productions/joyeux-noel-au-benin/livrables'

curl -fL --retry 4 --retry-delay 2 -C - -o 'clip-joyeux-noel-au-benin.mp4.part' "$BASE/clip-joyeux-noel-au-benin.mp4" && mv 'clip-joyeux-noel-au-benin.mp4.part' 'clip-joyeux-noel-au-benin.mp4'

curl -fL --retry 4 --retry-delay 2 -C - -o 'teaser-joyeux-noel-au-benin.mp4.part' "$BASE/teaser-joyeux-noel-au-benin.mp4" && mv 'teaser-joyeux-noel-au-benin.mp4.part' 'teaser-joyeux-noel-au-benin.mp4'

curl -fL --retry 4 --retry-delay 2 -C - -o 'joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3.part' "$BASE/joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3" && mv 'joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3.part' 'joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3'
```

## Vérifier sans application supplémentaire

```sh
ls -lh *.mp4 *.mp3
file clip-joyeux-noel-au-benin.mp4 teaser-joyeux-noel-au-benin.mp4 joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3
```

Attendu : clip ≈84 Mo, teaser ≈9,8 Mo, MP3 ≈4,2 Mo. Ne renommez pas les fichiers `.part` avant que leur commande `curl` ait terminé.

## Fichiers de contrôle facultatifs

```sh
curl -fL --retry 4 --retry-delay 2 -o 'planche-contact.jpg' 'https://raw.githubusercontent.com/Stein500/lyric/e69c1f677ebe16a99f8fd775107ee9f11297167f/productions/joyeux-noel-au-benin/livrables/planche-contact.jpg'
curl -fL --retry 4 --retry-delay 2 -o 'CONTROLES.md' 'https://raw.githubusercontent.com/Stein500/lyric/e69c1f677ebe16a99f8fd775107ee9f11297167f/productions/joyeux-noel-au-benin/CONTROLES.md'
```

> État transparent de ce commit : le MP3 est livré sans pochette APIC et les deux covers IA ne sont pas encore générées. Voir `CONTROLES.md`.
