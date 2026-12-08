#!/data/data/com.termux/files/usr/bin/bash
# dl.sh — téléchargement reprenable ET vérifié (Termux, curl ou wget)
# usage : dl.sh <url> <sha256> <taille> <sortie>
#
# Principe : un fichier n'est "terminé" que si sa TAILLE et son SHA-256 correspondent.
# On travaille toujours dans un fichier temporaire "<sortie>.part" :
#   - si le fichier final existe déjà et est conforme, on ne télécharge rien ;
#   - si un ".part" existe, on REPREND à partir de ses octets (curl -C - ou wget -c) ;
#   - si le serveur refuse les requêtes Range, on le DIT, et on ne détruit pas l'existant :
#     on garde le ".part" pour la prochaine tentative (rien n'est perdu) ;
#   - le ".part" n'est renommé en nom final qu'après vérification taille + empreinte.
#
# Codes de sortie : 0 = fichier conforme ; 2 = incomplet/empreinte fausse ; 64 = mauvais usage.

url="$1"; sha="$2"; taille="$3"; out="$4"
tmp="$out.part"

if [ -z "$url" ] || [ -z "$sha" ] || [ -z "$taille" ] || [ -z "$out" ]; then
  echo "usage : dl.sh <url> <sha256> <taille> <sortie>"; exit 64
fi

verifie() {  # verifie <fichier> -> 0 si taille + empreinte ok
  [ -f "$1" ] || return 1
  [ "$(stat -c%s "$1")" = "$taille" ] || return 1
  [ "$(sha256sum "$1" | cut -d' ' -f1)" = "$sha" ] || return 1
  return 0
}

# 1) déjà complet ?
if verifie "$out"; then
  echo "OK (déjà complet, non retéléchargé) : $(basename "$out")"; exit 0
fi
# un .part déjà complet (crash avant renommage) ?
if verifie "$tmp"; then
  mv -f "$tmp" "$out"; echo "OK (assemblé depuis le .part) : $(basename "$out")"; exit 0
fi
# un ancien fichier final incomplet sert de point de reprise
if [ -f "$out" ] && ! verifie "$out"; then
  if [ -f "$tmp" ]; then
    # on garde le plus avancé des deux
    if [ "$(stat -c%s "$out")" -gt "$(stat -c%s "$tmp")" ]; then mv -f "$out" "$tmp"; else rm -f "$out"; fi
  else
    mv -f "$out" "$tmp"
  fi
fi

if [ -f "$tmp" ]; then
  echo "reprise de $(basename "$tmp") à $(stat -c%s "$tmp") octets"
else
  echo "début : $(basename "$out")"
fi

# 2) téléchargement (curl si présent, sinon wget)
sans_range=0
if command -v curl >/dev/null 2>&1; then
  curl -fL --retry 5 --retry-delay 3 --retry-all-errors -C - -o "$tmp" "$url"
  rc=$?
  if [ $rc -eq 33 ]; then
    sans_range=1
    echo "NOTE : ce serveur ignore les requêtes Range — reprise impossible avec curl -C -."
  fi
else
  wget -c --tries=5 --waitretry=3 -O "$tmp" "$url"
  rc=$?
fi

# 3) décision : taille + empreinte, pas le code de sortie
if verifie "$tmp"; then
  mv -f "$tmp" "$out"; echo "OK : $(basename "$out") ($taille octets)"; exit 0
fi

reste=$(stat -c%s "$tmp" 2>/dev/null || echo 0)
echo "INCOMPLET : $(basename "$out") — $reste/$taille octets conservés dans $(basename "$tmp")"
if [ "${sans_range:-0}" = "1" ]; then
  echo "            ce serveur ne sait pas reprendre : à la prochaine tentative, il faudra"
  echo "            soit un autre hôte, soit accepter de repartir de zéro (rm '$(basename "$tmp")')."
else
  echo "            relance la même commande : la reprise doit se poursuivre à $reste octets."
fi
exit 2
