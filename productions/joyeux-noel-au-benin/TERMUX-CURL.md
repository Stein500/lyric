# Copier-coller Termux — V2 anime, reprise réseau automatique

Les fichiers sont figés sur le commit artefacts immuable
`f5529fc26930c56eb35c18d3973b4abbf3a489b9`. Le script ci-dessous télécharge clip,
teaser, MP3 avec APIC et les deux covers anime.

- Si le réseau coupe, il attend 10 secondes, puis **reprend automatiquement**.
- Si Termux ou le téléphone ferme l'application, relancer exactement le même bloc :
  les fichiers `.part` reprennent au dernier octet téléchargé.
- Chaque fichier est vérifié par SHA256 avant son renommage final ; un fichier incomplet
  ne peut donc pas être confondu avec un livrable terminé.
- Pour arrêter volontairement : `Ctrl+C`. Relancer le bloc ensuite pour continuer.

## Coller ce bloc entier dans Termux

```sh
pkg update -y && pkg install -y curl coreutils
termux-setup-storage
mkdir -p "$HOME/storage/downloads/Joyeux-Noel-au-Benin-V2"
cd "$HOME/storage/downloads/Joyeux-Noel-au-Benin-V2" || exit 1

if command -v termux-wake-lock >/dev/null 2>&1; then
  termux-wake-lock
  trap 'termux-wake-unlock' EXIT INT TERM
fi

BASE='https://raw.githubusercontent.com/Stein500/lyric/f5529fc26930c56eb35c18d3973b4abbf3a489b9/productions/joyeux-noel-au-benin'

sha_ok() {
  [ -f "$2" ] && [ "$(sha256sum "$2" | awk '{print $1}')" = "$1" ]
}

download_resume() {
  expected="$1"
  url="$2"
  output="$3"
  part="${output}.part"

  if sha_ok "$expected" "$output"; then
    printf 'OK déjà téléchargé : %s\n' "$output"
    return 0
  fi

  while :; do
    if sha_ok "$expected" "$part"; then
      mv -f "$part" "$output"
      printf 'OK vérifié : %s\n' "$output"
      return 0
    fi

    printf 'Téléchargement/reprise : %s\n' "$output"
    if curl -fL -C - --connect-timeout 20 --retry 8 --retry-delay 3 --retry-connrefused -o "$part" "$url"; then
      if sha_ok "$expected" "$part"; then
        mv -f "$part" "$output"
        printf 'OK vérifié : %s\n' "$output"
        return 0
      fi
      printf 'Checksum incorrect : reprise propre de %s\n' "$output"
      rm -f "$part"
    else
      printf 'Réseau coupé ou serveur indisponible. Nouvelle tentative dans 10 secondes…\n'
      sleep 10
    fi
  done
}

download_resume 'c6dd647a7ceaba00c120162f9e8d854d9c831a4187cd41c0d36dda6c1690907d' "$BASE/livrables/clip-joyeux-noel-au-benin.mp4" 'clip-joyeux-noel-au-benin.mp4'
download_resume '4371de714033a77b8ee57596b012776abbe3c38e53622090f777f75346d48419' "$BASE/livrables/teaser-joyeux-noel-au-benin.mp4" 'teaser-joyeux-noel-au-benin.mp4'
download_resume 'e926e131016bcc5dc754910faadfbb9d40e75d8331005e4e664a24aedc4716d1' "$BASE/livrables/joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3" 'joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3'
download_resume 'c9b11abb7343f18e3145e86611175d328d2a0fc8f18999c0c98ae017d48da05e' "$BASE/covers/cover-verticale-anime.jpg" 'cover-verticale-anime.jpg'
download_resume '902f6903a3ee115fb6d1b819bfe19a440fba034498431a57e846d2bd9f2ed2f5' "$BASE/covers/cover-carree-anime.jpg" 'cover-carree-anime.jpg'

printf '\nTous les livrables V2 sont téléchargés et vérifiés.\n'
ls -lh
```

Les fichiers finalisés se trouvent dans **Téléchargements/Joyeux-Noel-au-Benin-V2**.

## Planche de contrôle facultative

```sh
cd "$HOME/storage/downloads/Joyeux-Noel-au-Benin-V2" || exit 1
curl -fL --retry 8 --retry-delay 3 -C - -o 'planche-contact.jpg.part' 'https://raw.githubusercontent.com/Stein500/lyric/f5529fc26930c56eb35c18d3973b4abbf3a489b9/productions/joyeux-noel-au-benin/livrables/planche-contact.jpg' && mv 'planche-contact.jpg.part' 'planche-contact.jpg'
echo '91495abbc83ca7da595e140a3a4d934b40e7926ab448dc97a0d6a85fe108dc0f  planche-contact.jpg' | sha256sum -c -
```
