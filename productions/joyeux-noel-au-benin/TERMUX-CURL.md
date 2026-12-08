# Téléchargements Termux — Joyeux Noël au Bénin, V2 anime

Les fichiers ci-dessous sont figés sur le commit Git immuable
`f5529fc26930c56eb35c18d3973b4abbf3a489b9`. Ce commit contient les livrables anime
V2 contrôlés : clip et teaser avec **WTBW** comme seule signature visible, MP3 avec
cover APIC, et les deux covers IA.

Prévoir environ 100 Mo de téléchargement et au moins 250 Mo libres pour les fichiers
et leur lecture.

## Préparer Termux

```sh
pkg update -y && pkg install -y curl coreutils
termux-setup-storage
mkdir -p "$HOME/storage/downloads/Joyeux-Noel-au-Benin-V2"
cd "$HOME/storage/downloads/Joyeux-Noel-au-Benin-V2"
```

Accepter l'autorisation Android quand elle est demandée. Les fichiers seront enregistrés
dans **Téléchargements/Joyeux-Noel-au-Benin-V2**.

## Télécharger les livrables

`-C -` permet à curl de reprendre un téléchargement interrompu. Chaque fichier est
d'abord écrit en `.part`, puis renommé uniquement si curl réussit.

```sh
BASE='https://raw.githubusercontent.com/Stein500/lyric/f5529fc26930c56eb35c18d3973b4abbf3a489b9/productions/joyeux-noel-au-benin'

curl -fL --retry 4 --retry-delay 2 -C - -o 'clip-joyeux-noel-au-benin.mp4.part' "$BASE/livrables/clip-joyeux-noel-au-benin.mp4" && mv 'clip-joyeux-noel-au-benin.mp4.part' 'clip-joyeux-noel-au-benin.mp4'

curl -fL --retry 4 --retry-delay 2 -C - -o 'teaser-joyeux-noel-au-benin.mp4.part' "$BASE/livrables/teaser-joyeux-noel-au-benin.mp4" && mv 'teaser-joyeux-noel-au-benin.mp4.part' 'teaser-joyeux-noel-au-benin.mp4'

curl -fL --retry 4 --retry-delay 2 -C - -o 'joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3.part' "$BASE/livrables/joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3" && mv 'joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3.part' 'joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3'

curl -fL --retry 4 --retry-delay 2 -C - -o 'cover-verticale-anime.jpg.part' "$BASE/covers/cover-verticale-anime.jpg" && mv 'cover-verticale-anime.jpg.part' 'cover-verticale-anime.jpg'

curl -fL --retry 4 --retry-delay 2 -C - -o 'cover-carree-anime.jpg.part' "$BASE/covers/cover-carree-anime.jpg" && mv 'cover-carree-anime.jpg.part' 'cover-carree-anime.jpg'
```

## Vérifier les fichiers téléchargés

```sh
sha256sum -c - <<'SHA256'
c6dd647a7ceaba00c120162f9e8d854d9c831a4187cd41c0d36dda6c1690907d  clip-joyeux-noel-au-benin.mp4
4371de714033a77b8ee57596b012776abbe3c38e53622090f777f75346d48419  teaser-joyeux-noel-au-benin.mp4
e926e131016bcc5dc754910faadfbb9d40e75d8331005e4e664a24aedc4716d1  joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3
c9b11abb7343f18e3145e86611175d328d2a0fc8f18999c0c98ae017d48da05e  cover-verticale-anime.jpg
902f6903a3ee115fb6d1b819bfe19a440fba034498431a57e846d2bd9f2ed2f5  cover-carree-anime.jpg
SHA256
```

Attendu : clip ≈81 Mo, teaser ≈8,8 Mo, MP3 ≈4,4 Mo. Un résultat `OK` pour chaque
ligne confirme l'intégrité. Ne renommez jamais un fichier `.part` à la main.

## Planche de contrôle (facultative)

```sh
curl -fL --retry 4 --retry-delay 2 -o 'planche-contact.jpg' "$BASE/livrables/planche-contact.jpg"
sha256sum -c - <<'SHA256'
91495abbc83ca7da595e140a3a4d934b40e7926ab448dc97a0d6a85fe108dc0f  planche-contact.jpg
SHA256
```
