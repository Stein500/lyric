# COMMANDES — un `curl` par fichier (reprenable après coupure)

`-C -` reprend où le téléchargement s'est arrêté ; `--retry 10` relance seul ;
`--speed-limit 1024 --speed-time 30` coupe une connexion qui ne bouge plus.

```bash
pkg install -y curl
mkdir -p ~/storage/shared/DSKY-WTBW/{films,brand,brand-print,pochettes,affiches,visuels,variations}
cd ~/storage/shared/DSKY-WTBW
```

## Films (9:16) (23)

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-ANNIVERSAIRE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-ANNIVERSAIRE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-AUBE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-AUBE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-CATALOGUE-34-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-CATALOGUE-34-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-CITATIONS-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-CITATIONS-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-EDUCATION-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-EDUCATION-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-FLEUR-BORDEAUX-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-FLEUR-BORDEAUX-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-FLEUR-IVOIRE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-FLEUR-IVOIRE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-FLEUR-LILAS-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-FLEUR-LILAS-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-FLEUR-ROSE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-FLEUR-ROSE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-FORCE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-FORCE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-MARIAGE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-MARIAGE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-MARIELLE-AURORE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-MARIELLE-AURORE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-MARIELLE-PETALES-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-MARIELLE-PETALES-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-MEMOIRE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-MEMOIRE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-PRIERE-A-1x1.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-PRIERE-A-1x1.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-PRIERE-B-4x5.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-PRIERE-B-4x5.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-PRIERE-C-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-PRIERE-C-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-PRIERE-D-16x9.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-PRIERE-D-16x9.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-PRIERE-ENTRE-TES-MAINS-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-PRIERE-ENTRE-TES-MAINS-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-SERVICES-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-SERVICES-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/FILM-SOURIRE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/FILM-SOURIRE-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/PUB-WTBW-BUMPER-5s-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/PUB-WTBW-BUMPER-5s-9x16.mp4
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "films/PUB-WTBW-CATALOGUE-9x16.mp4" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/PUB-WTBW-CATALOGUE-9x16.mp4
```

## Branding / logo — fichiers imprimeur (11)

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/DSKY-WTBW-badge-blanc-2000px.png" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/DSKY-WTBW-badge-blanc-2000px.png
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/DSKY-WTBW-lettrage-blanc-2400px.png" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/DSKY-WTBW-lettrage-blanc-2400px.png
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/DSKY-WTBW-lockup-STEIN-blanc-2400px.png" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/DSKY-WTBW-lockup-STEIN-blanc-2400px.png
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/DSKY-WTBW-lockup-STEIN-noir-2400px.png" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/DSKY-WTBW-lockup-STEIN-noir-2400px.png
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/DSKY-WTBW-lockup-blanc-2400px.png" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/DSKY-WTBW-lockup-blanc-2400px.png
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/DSKY-WTBW-lockup-noir-2400px.png" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/DSKY-WTBW-lockup-noir-2400px.png
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/DSKY-WTBW-sigle-blanc-2000px.png" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/DSKY-WTBW-sigle-blanc-2000px.png
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/DSKY-WTBW-sigle.svg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/DSKY-WTBW-sigle.svg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/WTBW-lettrage.svg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/WTBW-lettrage.svg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/WTBW-sigle-lettrage.svg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/WTBW-sigle-lettrage.svg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand-print/WTBW-sigle.svg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/print/WTBW-sigle.svg
```

## Branding — 10 applications merch (10)

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-01-LOGO-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-01-LOGO-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-02-TSHIRT-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-02-TSHIRT-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-03-HOODIE-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-03-HOODIE-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-04-TOTE-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-04-TOTE-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-05-CAP-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-05-CAP-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-06-SNEAKERS-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-06-SNEAKERS-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-07-BAG-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-07-BAG-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-08-STICKERS-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-08-STICKERS-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-09-CARDS-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-09-CARDS-1080x1350.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "brand/BRAND-10-VINYL-1080x1350.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/brand/BRAND-10-VINYL-1080x1350.jpg
```

## Pochettes — 34 couvertures catalogue (34)

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-01-NOUKIKO-TCHE-WE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-01-NOUKIKO-TCHE-WE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-02-AYON-DEKPE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-02-AYON-DEKPE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-03-TU-ES-TROP-BELLE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-03-TU-ES-TROP-BELLE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-04-MONSTER-POSITIVE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-04-MONSTER-POSITIVE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-05-JE-ME-RELEVE-TOUJOURS-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-05-JE-ME-RELEVE-TOUJOURS-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-06-GBETCHE-VIVI-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-06-GBETCHE-VIVI-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-07-NAN-YI-A-GA-DJIN-WE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-07-NAN-YI-A-GA-DJIN-WE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-08-CONCENTRE-SUR-LE-CHEMIN-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-08-CONCENTRE-SUR-LE-CHEMIN-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-09-SANGUIN-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-09-SANGUIN-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-10-ON-NOUS-A-VOLE-NOTRE-EDUCATION-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-10-ON-NOUS-A-VOLE-NOTRE-EDUCATION-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-11-CA-MONTE-CA-DESCEND-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-11-CA-MONTE-CA-DESCEND-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-12-LE-GOUT-BON-DE-LA-VIE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-12-LE-GOUT-BON-DE-LA-VIE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-13-MAHU-TI-TE-GBE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-13-MAHU-TI-TE-GBE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-14-VIVI-O-O-R-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-14-VIVI-O-O-R-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-15-GLACE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-15-GLACE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-16-GOINFRES-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-16-GOINFRES-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-17-GRAND-MARCHEUR-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-17-GRAND-MARCHEUR-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-18-MASQUE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-18-MASQUE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-19-GHOST-U-SEE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-19-GHOST-U-SEE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-20-NONVI-KONOU-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-20-NONVI-KONOU-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-21-YAFOY-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-21-YAFOY-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-22-LE-SURVIVANT-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-22-LE-SURVIVANT-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-23-JE-SUIS-PAUVRE-ET-RICHE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-23-JE-SUIS-PAUVRE-ET-RICHE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-24-TESTOSTERONE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-24-TESTOSTERONE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-25-JE-CRACHE-LES-DEMONS-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-25-JE-CRACHE-LES-DEMONS-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-26-DES-LE-DEBUT-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-26-DES-LE-DEBUT-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-27-ENTRE-TES-MAINS-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-27-ENTRE-TES-MAINS-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-28-CALM-IN-OFF-DOWN-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-28-CALM-IN-OFF-DOWN-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-29-DRAGUE-MOI-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-29-DRAGUE-MOI-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-30-JE-M-AIME-TELLEMENT-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-30-JE-M-AIME-TELLEMENT-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-31-SEUL-DANS-MA-TETE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-31-SEUL-DANS-MA-TETE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-32-L-AMOUR-EST-LA-REPONSE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-32-L-AMOUR-EST-LA-REPONSE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-33-MOTIVE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-33-MOTIVE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-34-WOLOF-TECHSTEIN-ESSAIE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/catalogue/POCHE-34-WOLOF-TECHSTEIN-ESSAIE-1080.jpg
```

## Pochettes — 10 héros (11)

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/PLANCHE-10.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/PLANCHE-10.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-01-NOUKIKO-TCHE-WE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-01-NOUKIKO-TCHE-WE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-02-MONSTER-POSITIVE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-02-MONSTER-POSITIVE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-03-NAN-YI-A-GA-DJIN-WE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-03-NAN-YI-A-GA-DJIN-WE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-04-GBETCHE-VIVI-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-04-GBETCHE-VIVI-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-05-MAHU-TI-TE-GBE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-05-MAHU-TI-TE-GBE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-06-TU-ES-TROP-BELLE-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-06-TU-ES-TROP-BELLE-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-07-SANGUIN-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-07-SANGUIN-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-08-ON-NOUS-A-VOLE-NOTRE-EDUCATION-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-08-ON-NOUS-A-VOLE-NOTRE-EDUCATION-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-09-CONCENTRE-SUR-LE-CHEMIN-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-09-CONCENTRE-SUR-LE-CHEMIN-1080.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "pochettes/POCHE-10-LE-SURVIVANT-1080.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/pochettes/POCHE-10-LE-SURVIVANT-1080.jpg
```

## Affiches services — 10 (22)

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-01-MARIAGE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-01-MARIAGE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-01-MARIAGE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-01-MARIAGE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-02-ANNIVERSAIRE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-02-ANNIVERSAIRE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-02-ANNIVERSAIRE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-02-ANNIVERSAIRE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-03-MÉMOIRE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-03-MÉMOIRE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-03-MÉMOIRE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-03-MÉMOIRE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-04-FÊTE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-04-FÊTE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-04-FÊTE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-04-FÊTE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-05-CLIP-916-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-05-CLIP-916-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-05-CLIP-916.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-05-CLIP-916.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-06-ÉCRITURE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-06-ÉCRITURE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-06-ÉCRITURE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-06-ÉCRITURE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-07-ÉDUCATION-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-07-ÉDUCATION-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-07-ÉDUCATION.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-07-ÉDUCATION.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-08-ÉVÉNEMENT-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-08-ÉVÉNEMENT-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-08-ÉVÉNEMENT.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-08-ÉVÉNEMENT.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-09-ÉGLISE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-09-ÉGLISE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-09-ÉGLISE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-09-ÉGLISE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-10-PARTOUT-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-10-PARTOUT-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/AFFICHE-10-PARTOUT.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/AFFICHE-10-PARTOUT.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/PLANCHE-10-FEED.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/PLANCHE-10-FEED.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "affiches/PLANCHE-AFFICHES.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/affiches/PLANCHE-AFFICHES.jpg
```

## Visuels universels — 10 (21)

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/PLANCHE-10.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/PLANCHE-10.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-01-CITATION-HISTOIRE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-01-CITATION-HISTOIRE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-01-CITATION-HISTOIRE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-01-CITATION-HISTOIRE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-02-CITATION-MEMOIRE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-02-CITATION-MEMOIRE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-02-CITATION-MEMOIRE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-02-CITATION-MEMOIRE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-03-CITATION-COEUR-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-03-CITATION-COEUR-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-03-CITATION-COEUR.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-03-CITATION-COEUR.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-04-UNIVERSEL-EMOTION-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-04-UNIVERSEL-EMOTION-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-04-UNIVERSEL-EMOTION.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-04-UNIVERSEL-EMOTION.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-05-UNIVERSEL-AGES-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-05-UNIVERSEL-AGES-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-05-UNIVERSEL-AGES.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-05-UNIVERSEL-AGES.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-06-SERVICE-CLIP-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-06-SERVICE-CLIP-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-06-SERVICE-CLIP.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-06-SERVICE-CLIP.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-07-SERVICE-POCHE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-07-SERVICE-POCHE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-07-SERVICE-POCHE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-07-SERVICE-POCHE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-08-METIER-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-08-METIER-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-08-METIER.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-08-METIER.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-09-BADGE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-09-BADGE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-09-BADGE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-09-BADGE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-10-MANIFESTE-STORY.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-10-MANIFESTE-STORY.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "visuels/UNI-10-MANIFESTE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/universel/UNI-10-MANIFESTE.jpg
```

## Variations laiton — 10 (11)

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/PLANCHE-10.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/PLANCHE-10.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-01-ALBUM.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-01-ALBUM.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-02-DANSE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-02-DANSE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-03-ENFANTS.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-03-ENFANTS.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-04-GUITARE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-04-GUITARE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-05-SALLE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-05-SALLE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-06-34.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-06-34.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-07-CITATION.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-07-CITATION.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-08-FRISE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-08-FRISE.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-09-MERCI.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-09-MERCI.jpg
```

```bash
curl -L -C - --retry 10 --retry-all-errors --retry-delay 3 \
     --speed-limit 1024 --speed-time 30 -o "variations/VAR-10-ANNONCE.jpg" \
     https://raw.githubusercontent.com/Stein500/lyric/arena/9a0dd1bb-lyric/productions/pub-wtbw/livrables/variations/VAR-10-ANNONCE.jpg
```
