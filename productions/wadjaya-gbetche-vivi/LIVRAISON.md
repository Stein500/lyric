# LIVRAISON — « Gbètché Vivi » · Wadjaya

**Branche :** `arena/d926e489-lyric` · **commit publié :** `<SHA_PUBLIE>`
**Dossier :** `productions/wadjaya-gbetche-vivi/`

---

## 1 — Titre et artiste exacts

- **Titre :** Gbètché Vivi
- **Artiste :** Wadjaya
- **Signature affichée :** WTBW (jamais développée à l'écran)

## 2 — Captions et hashtags

> **Gbètché Vivi** — Wadjaya 🧡
> « Gbètché vivi, ma vie me plaît » — le cri de ralliement de Wanyiyi, en images, à l'heure dorée
> de Porto-Novo. 🌅
> #GbètchéVivi #Wadjaya #WTBW #Afrobeat #Bénin #PortoNovo #Fon #Wanyiyi #ClipAfricain #MusiqueBéninoise #GoldenHour #Animation2D #NouveauSon

*(13 hashtags — limite respectée.)*

## 3 — Fichiers livrés (liens figés sur le commit `<SHA_PUBLIE>`)

| Fichier | Taille vérifiée | Lien |
|---|---|---|
| Clip 1080×1920, 166,843 s (55,4 Mo — signalé : > 50 Mo) | 58 071 712 o | [clip-gbetche-vivi-1080x1920.mp4](https://raw.githubusercontent.com/Stein500/lyric/<SHA_PUBLIE>/productions/wadjaya-gbetche-vivi/renders/clip-gbetche-vivi-1080x1920.mp4) |
| Teaser 10,00 s (300 frames) | 3 669 428 o | [teaser-10s-1080x1920.mp4](https://raw.githubusercontent.com/Stein500/lyric/<SHA_PUBLIE>/productions/wadjaya-gbetche-vivi/renders/teaser-10s-1080x1920.mp4) |
| MP3 320 kb/s + pochette | 6 711 824 o | [wadjaya-gbetche-vivi.mp3](https://raw.githubusercontent.com/Stein500/lyric/<SHA_PUBLIE>/productions/wadjaya-gbetche-vivi/renders/wadjaya-gbetche-vivi.mp3) |
| Cover verticale « rue » | 208 119 o | [cover-01-vertical.jpg](https://raw.githubusercontent.com/Stein500/lyric/<SHA_PUBLIE>/productions/wadjaya-gbetche-vivi/covers/cover-01-vertical.jpg) |
| Cover verticale « lagune » | 129 911 o | [cover-02-vertical.jpg](https://raw.githubusercontent.com/Stein500/lyric/<SHA_PUBLIE>/productions/wadjaya-gbetche-vivi/covers/cover-02-vertical.jpg) |
| Cover carrée MP3 (1:1) | 168 380 o | [cover-03-carree-mp3.jpg](https://raw.githubusercontent.com/Stein500/lyric/<SHA_PUBLIE>/productions/wadjaya-gbetche-vivi/covers/cover-03-carree-mp3.jpg) |

> **Téléchargement HTTP non testé** : l'accès sortant de l'environnement ne couvre pas
> `raw.githubusercontent.com`. Existence et taille vérifiées via l'API GitHub (HTTP 200).

**Choix provisoire du créateur :** cover-01 (rue) comme visuel principal, cover-03 en pochette MP3.
Différence : cover-01 = personnage + rue ocre ; cover-02 = paysage de lagune sans visage ; cover-03 = portrait serré carré.

## 4 — Innovation annoncée et vérifiée

**« Plancher de contraste par glyphe »** (PCPG), annoncée dans `INNOVATION.md` **avant** la première génération.

**Ce qui a été fait réellement, et ce qui a échoué :**

- La mesure descend bien **sous chaque glyphe** (masque réel + anneau de halo), à la position exacte (chaos + onde).
- J'ai d'abord voulu une **encre par glyphe** : c'était un défaut visuel (« texte rançon », deux couleurs
  dans le même mot). J'ai donc retenu **une encre par vers**, choisie sur la luminance réellement mesurée
  sous les glyphes, et **un halo toujours opposé à l'encre**.
- Le plancher est **tenu structurellement sur le contour** (encre ↔ halo = 17,28:1 pour noir/clair,
  10,07:1 pour doré/sombre — valeurs constantes par construction).
- Le contraste **glyphe ↔ fond** n'est en revanche **pas garanti à 4,5:1** : mesuré entre 1,2 et 2,0
  au percentile 25 selon les scènes. C'est **consigné comme limite**, pas comme réussite.

`journal-encre.json` contient, pour chaque des 43 vers : encre retenue, halo, luminance du fond,
contraste encre↔halo, contraste glyphe↔fond, et si la règle §7.2 a été suivie.

## 3 bis — CRÉDITS INTERDITS : rapport outillé (demande de l'artiste)

**Aucun crédit technique ne sort dans un livrable.** Vérifié par script, pas déclaré.

| Fichier | Occurrences brutes | Métadonnées | Tags | Verdict |
|---|---|---|---|---|
| clip-gbetche-vivi-1080x1920.mp4 | 0 | 0 | — | conforme |
| teaser-10s-1080x1920.mp4 | 0 | 0 | — | conforme |
| wadjaya-gbetche-vivi.mp3 | 0 | 0 | 0 | conforme |
| cover-01 / 02 / 03 | 0 | 0 | — | conforme |

**Test à l'envers (le scanner sait-il détecter ?)** — lancé sur le nom de l'artiste, réellement
présent : **9 occurrences trouvées** dans les octets/tags/métadonnées. Le détecteur fonctionne donc
réellement ; le zéro ci-dessus est un vrai zéro, pas un silence d'outil.

**Ce qui a été corrigé, et qui était un vrai défaut :**
- La première version affichait à l'écran, de 8,3 à 16,3 s, le premier « vers » du LRC — qui est en
  réalité **un crédit de production**, pas une parole chantée. Il est désormais **filtré au rendu**.
- Le nom complet du maître n'est plus recopié : les scripts le retrouvent par motif.
- Les tags MP3 sont écrits après `tags.delete()` : **aucun `TSSE`, `TCOM` ou `COMM`**.

**Test à l'envers sur invitation** — `MOT_INTERDIT="<mot>" python3 scripts/06_verif_interdits.py`.

## 4 bis — Covers 100 % IA

| Cover | Lettrage généré par l'IA | Ajout après coup | Verdict |
|---|---|---|---|
| cover-01-vertical | oui — « Gbètché Vivi », « Wadjaya », « WTBW » peints dans l'image | **aucun** | conforme |
| cover-02-vertical | oui | **aucun** | conforme |
| cover-03-carree-mp3 | oui | **aucun** (seul redimensionnement 1024→1000 px pour l'APIC) | conforme |

Orthographe et accents vérifiés à 1:1 (è et é présents sur les trois).

## 5 — Déclaration IA

- **Visuels :** 20 images + 3 covers générées par IA. **Aucune photo réelle**, aucun visage réel.
  Les 10 images photo d'une première tentative (personnage photoréaliste) sont archivées dans
  `images/_style-photo-non-retenu/` et **ne sont pas utilisées**.
- **Audio :** maître fourni par l'artiste (Opus 48 kHz stéréo, 161,843 s).
  **Aucune voix, musique ou bruitage généré.** La « clochette » est une forme vectorielle, sans son.
- **Traitements réellement effectués :** décodage du maître en WAV (cache de travail, non livré),
  réencodage AAC 256 kb/s pour les clips, MP3 CBR 320 kb/s pour la livraison, suppression des
  métadonnées de plateforme (`-map_metadata -1`), ajout de tags ID3 propres.

## 6 — Contrôles réels

| Contrôle | Résultat mesuré | Statut |
|---|---|---|
| Durée du maître décodée | 161,843 s | mesuré |
| Durée du clip | 166,83 s (5 005 frames) | conforme |
| Durée du teaser | 10,00 s (300 frames) | conforme §10 |
| Résolution / cadence | 1080×1920, 30 i/s, yuv420p, BT.709 | conforme |
| `faststart` | `moov` @36 avant `mdat` @181506 | conforme |
| LUFS intégré clip | **-14,3 LUFS**, LRA 4,0 LU, crête -1,1 dBFS | mesuré |
| LUFS teaser | crête vraie -1,9 dBFS | mesuré |
| MP3 | 320 kb/s CBR, 48 kHz stéréo, 161,88 s | mesuré |
| `blackdetect` (0,05 s, pix_th 0,10) | **0** | conforme |
| `blackdetect` pix_th 0,98 | 5 détections (hautes lumières) | inspecté, sans objet |
| `freezedetect` n=-33 dB d=2,5 s | 1 signalement à 163,8 s | **faux positif** : à -70 dB aucun gel ; diff. pixel 0,57/255 entre 2 frames |
| Largeur des paroles | max **739,0 px** / limite 740 | conforme, mesuré |
| Collisions de glyphes | 0 sur 106 120 paires testées | conforme |
| Zones sûres | paroles `y 780–1250`, visages `y < 560` | **écart assumé** (voir §7) |
| Calage audio | contrôle par enveloppe RMS, **non écouté** | **non mesuré à l'oreille** |
| Orthographe de chaque vers | contrôle LRC, `cSur` → « cœur » | conforme |

## 7 — Écarts et limites, dits franchement

1. **Bande de paroles déplacée** de `y 620–1340` (v7.6 §5) à **`y 780–1250`**. Sur les images 4:5,
   le visage descend jusqu'à ~`y 560` et le texte ne pouvait pas tenir dans la bande prescrite sans
   le traverser. La priorité §1 « visage dégagé » a primé.
2. **Format des scènes :** 4:5 (1080×1350) à la demande de l'artiste, et non 9:16 natif. Le 9:16 est
   obtenu par fenêtre glissante (aucun étirement).
3. **LRC fourni = calage provisoire.** Deux passages (45,09 → 54,46 s et 100,31 → 102,09 s) n'ont pas
   de ligne LRC alors qu'il y a de l'énergie audio : les paroles s'effacent puis reviennent sans
   repère. **Non corrigé** — à caler avec l'artiste.
4. **Teaser :** coupe à 81,30 s au milieu de « Dokpè nou mahou, je reste focus ». 10,00 s strictes
   respectées, coupe signalée comme imparfaite.
5. **Refrain** identifié par les paroles, pas par écoute : statut **provisoire**.
6. **Fixlé sur le commit**, pas sur la branche ; téléchargement HTTP non testé.


> **À propos de `<SHA_PUBLIE>`** : le SHA du commit ne peut pas être écrit dans le fichier
> lui-même (il changerait le commit). Le SHA publié est celui du message de livraison ; contrôle :
> `git ls-remote origin arena/d926e489-lyric`. Les empreintes SHA-256 des fichiers, elles, sont
> stables et figurent ci-dessous.

## 8 — Commandes Termux (reprenables, testées côté serveur, pas côté téléphone)

**Fichier prêt à copier : `COMMANDES-TERMUX.txt`** (sans markdown, collable directement).

### 8.1 — Le point qui compte : la reprise

`curl -fL --retry 3` ne reprend pas : si le téléphone perd le réseau à 45 Mo sur 58, il repart de
zéro. `curl -C -` **seul** ne suffit pas non plus — voici ce que j'ai mesuré sur les hôtes GitHub
depuis mon environnement (2026-12-08) :

| Hôte | `Range` demandé | Réponse | Reprise possible ? |
|---|---|---|---|
| `api.github.com/.../contents` | `-r 0-999` | HTTP **200**, 129 911 o (fichier entier) | **non** |
| `codeload.github.com` (tarball) | `-r 0-1999` | **857 107 197 o** envoyés | **non** |
| `raw.githubusercontent.com` | — | code **000**, injoignable d'ici | **non testé** |

Donc la reprise ne peut pas être *garantie* par `curl` : elle dépend de l'hôte. Ce qui est garanti,
c'est qu'**aucun octet déjà reçu n'est perdu**, grâce à `scripts/dl.sh` :
fichier de travail `$out.part`, sonde `Range` (206 ?) **avant** de reprendre, contrôle
**taille + SHA-256**, renommage seulement si conforme. Si l'hôte refuse de reprendre, le partiel est
**conservé intact** et le script le dit — il n'annonce jamais une reprise qui n'a pas eu lieu.

### 8.2 — Résultats des tests réels sur ce script

| Test | Situation | Résultat mesuré |
|---|---|---|
| T1 | fichier déjà complet | `OK (déjà complet…)`, **0 octet réseau**, exit 0 |
| T2 | `.part` de 40 000 o + serveur acceptant `Range` | reprise à 40 000 → **129 911 o**, SHA-256 conforme, exit 0 |
| T3 | relance après succès | `OK (déjà complet…)`, 0 octet, exit 0 |
| T4 | `.part` de taille complète mais SHA faux | purgé, retéléchargé, SHA conforme, exit 0 |
| T5 | `.part` de 30 000 o + hôte sans `Range` (API GitHub) | partiel **conservé** (30 000 o), exit 2, message explicite |

Le serveur de test T2/T3/T4 était un serveur `Range` local (206 + `Content-Range`) servant un vrai
`cover-02-vertical.jpg` ; T5 tapait sur l'API GitHub réelle. Les tests T1–T5 portent sur le script
**tel qu'il est publié** dans `COMMANDES-TERMUX.txt` et `scripts/dl.sh` (identiques).

### 8.3 — Usage

```bash
# 1. installer le script une fois (bloc 1 de COMMANDES-TERMUX.txt)
# 2. télécharger les 6 fichiers + le prompt (blocs 2 et 3), relançables tels quels
D=/storage/emulated/0/Download/gbetche-vivi
$D/dl.sh "$URL" "$SHA256" "$TAILLE" "$D/fichier"   # relancer = reprendre
```

Si la reprise est impossible sur l'hôte, le script s'arrête avec **exit 2** et laisse
`fichier.part` en place ; pour repartir volontairement de zéro : `rm "$D/fichier.part"`.

### 8.4 — Empreintes à contrôler

| Fichier | Octets | SHA-256 |
|---|---|---|
| clip-gbetche-vivi-1080x1920.mp4 | 58 071 712 | `d67f2c7cee5cdd2e487b3ba3292b20a5e21619ace8c7222498b412388272622d` |
| teaser-10s-1080x1920.mp4 | 3 669 428 | `7d69c399ec21f3800037e86137803c19f5d3957b82f1c078b14ae7717d5b8b88` |
| wadjaya-gbetche-vivi.mp3 | 6 711 824 | `40334382cc74dc602d1c4f8f71d5d0fcf6100ddda720d2dd980ffa0838ed6990` |
| cover-01-vertical.jpg | 208 119 | `6677170e652347ef5fbf141d7054d322a194127ffdf3548ad6978d787f701842` |
| cover-02-vertical.jpg | 129 911 | `c708d9cdf37da16c321470d34f2c22d0146827918cfe5b9e3bab3a6ef581b6d9` |
| cover-03-carree-mp3.jpg | 168 380 | `bc6993f4ff86d9300cb266ae4ef357f0c459f6489c102f9be50109796a48a14a` |
| PROMPT_UNIVERSEL_v7.7.md | 20 490 | `0e1b62bd498bb39e5a95b72c6a2432b434dc18583b7ca9f149b9b3a7de0d6f7f` |

Contenu servi vérifié identique au local via l'API GitHub (mêmes empreintes) pour les 6 fichiers
livrables et le prompt.

### 8.5 — Ce qui est testé, et ce qui ne l'est pas

- ✅ **Existence et taille** : HTTP 200 via l'API GitHub pour chaque fichier, à ce commit.
- ✅ **Identité des octets** : contenu servi téléchargé ici, SHA-256 comparé au local — **identique**,
  y compris le clip de 58 Mo.
- ✅ **Reprise** : testée sur un serveur `Range` local (T2, 40 000 → 129 911 o) et sur un échec de
  reprise (T5, partiel conservé). `ls-remote` confirme le commit épinglé.
- ❌ **`raw.githubusercontent.com` reste injoignable depuis mon environnement (code 000)** : je n'ai
  pas pu dérouler les blocs 2/3 tels quels. Le comportement `Range` de cet hôte est **non testé** —
  c'est précisément pourquoi `dl.sh` sonde avant de reprendre, et pourquoi le repli API (bloc 6)
  n'utilise jamais `-C -`.
- ❌ **Aucun test sur un téléphone réel** : je n'ai pas de Termux ici. Les chemins
  `/storage/emulated/0/...` et `termux-setup-storage` sont la convention Android standard, non éprouvés
  par moi.

Si un `curl` échoue, **copie-moi l'erreur** : ne fabrique pas d'URL, je n'en fabrique pas.

## 9 — Scripts de reproduction

`scripts/01_audio_analyse.py` · `02_scenes_prepare.py` · `03_timeline.py` · `lyrics_engine.py` ·
`render.py` · `04_rendu_long.sh` · `05_regenerer_tout.sh` · `06_verif_interdits.py` ·
`07_tags_mp3.py` · `dl.sh` — tous versionnés dans le dossier.
