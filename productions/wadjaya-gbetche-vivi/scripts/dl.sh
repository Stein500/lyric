#!/data/data/com.termux/files/usr/bin/bash
# dl.sh <url> <sha256> <taille_octets> <fichier_de_sortie>
#
# Téléchargement REPRENABLE et VÉRIFIÉ.
#   - ne retélécharge pas un fichier déjà complet (0 octet réseau) ;
#   - reprend au milieu d'un .part si l'hôte accepte les requêtes Range ;
#   - si l'hôte REFUSE Range, ne tente pas -C - (ça empilerait les octets) :
#     il le dit et conserve le partiel intact ;
#   - ne renomme le .part en fichier final qu'après contrôle taille + SHA-256.
#
# Code de sortie : 0 = fichier final vérifié | 2 = incomplet (partiel conservé)
#                  64 = mauvais usage
url="$1"; sha="$2"; taille="$3"; out="$4"
if [ -z "$url" ] || [ -z "$sha" ] || [ -z "$taille" ] || [ -z "$out" ]; then
  echo "usage : dl.sh <url> <sha256> <taille> <sortie>"; exit 64
fi
tmp="$out.part"
taille_de() { stat -c%s "$1" 2>/dev/null || echo 0; }
verifie() {
  [ -f "$1" ] || return 1
  [ "$(taille_de "$1")" = "$taille" ] || return 1
  [ "$(sha256sum "$1" | cut -d' ' -f1)" = "$sha" ]
}

# --- 1. rien à faire ? -------------------------------------------------
if verifie "$out"; then
  echo "OK (déjà complet, aucun octet retéléchargé) : $(basename "$out")"; exit 0
fi
if verifie "$tmp"; then
  mv -f "$tmp" "$out"; echo "OK (assemblé depuis le .part) : $(basename "$out")"; exit 0
fi

# --- 2. récupérer un éventuel partiel mal nommé ------------------------
if [ -f "$out" ] && ! verifie "$out"; then
  if [ -f "$tmp" ]; then
    [ "$(taille_de "$out")" -gt "$(taille_de "$tmp")" ] && mv -f "$out" "$tmp" || rm -f "$out"
  else
    mv -f "$out" "$tmp"
  fi
fi

# --- 2bis. partiel de taille déjà complète mais empreinte fausse -------
# (téléchargement corrompu, page d'erreur, mauvais fichier) : reprendre
# au-delà de la fin ne servirait à rien, -C - boucle sans fin.
if [ -f "$tmp" ] && [ "$(taille_de "$tmp")" -ge "$taille" ] && ! verifie "$tmp"; then
  echo "partiel de taille complète mais SHA-256 incorrect = corrompu."
  echo "  $(basename "$tmp") : $(taille_de "$tmp") / $taille octets, supprimé, on repart de zéro."
  rm -f "$tmp"
fi

# --- 3. un .part existe : l'hôte sait-il reprendre ? -------------------
entete=()
case "$url" in *api.github.com*) entete=(-H "Accept: application/vnd.github.raw") ;; esac

reprendre=0
if [ -f "$tmp" ]; then
  # sonde courte : 206 = Range accepté ; 200 = fichier entier, reprise impossible
  code=$(curl -sL -o /dev/null -r 0-0 --max-filesize 2048 -w '%{http_code}' "${entete[@]}" "$url" 2>/dev/null)
  if [ "$code" = "206" ]; then
    reprendre=1
    echo "reprise de $(basename "$tmp") à $(taille_de "$tmp") / $taille octets"
  else
    echo "NOTE : cet hôte ne gère pas la reprise (réponse ${code:-aucune}, attendu 206)."
    echo "       Le partiel est CONSERVÉ intact : $(basename "$tmp") ($(taille_de "$tmp") octets)."
    echo "       Pour repartir de zéro volontairement : rm \"$tmp\""
    exit 2
  fi
else
  echo "début : $(basename "$out")"
fi

# --- 4. télécharger ----------------------------------------------------
if command -v curl >/dev/null 2>&1; then
  if [ "$reprendre" = "1" ]; then
    curl -fL --retry 5 --retry-delay 3 --retry-all-errors -C - -o "$tmp" "${entete[@]}" "$url"; rc=$?
    if [ $rc -eq 33 ]; then
      echo "INCOMPLET : l'hôte a refusé la reprise en cours de route ; partiel conservé."
      echo "            $(basename "$tmp") : $(taille_de "$tmp") / $taille octets"; exit 2
    fi
  else
    curl -fL --retry 5 --retry-delay 3 --retry-all-errors -o "$tmp" "${entete[@]}" "$url"; rc=$?
  fi
else
  [ "$reprendre" = "1" ] && wget -c --tries=5 --waitretry=3 -O "$tmp" "$url" \
                          || wget --tries=5 --waitretry=3 -O "$tmp" "$url"
  rc=$?
fi
[ $rc -ne 0 ] && echo "curl/wget a retourné $rc (on garde le partiel)"

# --- 5. contrôle -------------------------------------------------------
if verifie "$tmp"; then
  mv -f "$tmp" "$out"; echo "OK : $(basename "$out") — $taille octets, SHA-256 conforme"; exit 0
fi
reste=$(taille_de "$tmp")
echo "INCOMPLET : $reste / $taille octets dans $(basename "$tmp")"
if [ "$reste" -gt "$taille" ]; then
  echo "            fichier plus gros que prévu = mauvais contenu ou JSON d'erreur."
  echo "            À supprimer : rm \"$tmp\""
else
  echo "            relance la même commande : la reprise doit se poursuivre à $reste octets."
fi
exit 2
