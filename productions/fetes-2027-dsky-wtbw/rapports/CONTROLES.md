# CONTROLES — Fêtes 2027 (§11)

- `clip-01-voeux-dsky-wtbw.mp4` : **conforme** — 90.0 s / 2700 frames (attendu 90.0 s / 2700) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
  - noir 0.10/0.98 : [] / [('0', '89.966667')]
  - gel défaut / -70dB : [] / []
  - audio : {'lufs_integre': -13.5, 'lra': 6.8, 'crete_vraie_dbfs': 2.7}
- `clip-02-encouragement-dsky-wtbw.mp4` : **conforme** — 90.0 s / 2700 frames (attendu 90.0 s / 2700) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
  - noir 0.10/0.98 : [] / [('0', '89.966667')]
  - gel défaut / -70dB : [] / []
  - audio : {'lufs_integre': -13.2, 'lra': 2.5, 'crete_vraie_dbfs': 2.4}
- `clip-03-priere-dsky-wtbw.mp4` : **conforme** — 90.0 s / 2700 frames (attendu 90.0 s / 2700) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
  - noir 0.10/0.98 : [] / [('0', '89.966667')]
  - gel défaut / -70dB : [] / []
  - audio : {'lufs_integre': -13.5, 'lra': 12.6, 'crete_vraie_dbfs': 3.5}
- `status-01-voeux-dsky-wtbw.mp4` : **conforme** — 30.0 s / 900 frames (attendu 30.0 s / 900) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
- `status-02-encouragement-dsky-wtbw.mp4` : **conforme** — 30.0 s / 900 frames (attendu 30.0 s / 900) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
- `status-03-priere-dsky-wtbw.mp4` : **conforme** — 30.0 s / 900 frames (attendu 30.0 s / 900) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
- `teaser-fetes-2027-dsky-wtbw.mp4` : **conforme** — 10.0 s / 300 frames (attendu 10.0 s / 300) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
  - noir 0.10/0.98 : [] / [('0', '9.966667')]
  - gel défaut / -70dB : [] / []
  - audio : {'lufs_integre': -14.1, 'lra': 1.0, 'crete_vraie_dbfs': 1.0}

## Orthographe

- 42 vers comparés source↔rendu : **conforme** (identité stricte)
- planches : `rapports/planche-v1.jpg`, `planche-v2.jpg`, `planche-v3.jpg` (lecture 1:1 des bandes de texte)

## Zones sûres et largeurs

- 42 vers : **conforme** (largeur max 561.0 px / 720 ; bande y 940→1340 descendue §6 « visage dégagé »)

## Souffle lumineux (innovation)

- v1 vers 2 « Joyeux Noël à toi et à ceux que tu aimes » : {'dispersal': 768, 'temoin': 371}
- v1 vers 7 « En 2027, que la santé soit ton premier cadeau » : {'dispersal': 15025, 'temoin': 14452}
- v1 vers 10 « Ce que tu as semé cette année va pousser » : {'dispersal': 15756, 'temoin': 17478}
- v2 vers 2 « Mais regarde d'où tu viens » : {'dispersal': 138858, 'temoin': 145481}
- v2 vers 7 « TU VAS Y ARRIVER » : {'dispersal': 38603, 'temoin': 37781}
- v2 vers 10 « Ton tour arrive » : {'dispersal': 43750, 'temoin': 42983}
- v3 vers 2 « Fortifie celui qui est fatigué » : {'dispersal': 166, 'temoin': 180}
- v3 vers 7 « Rends-leur l'espérance » : {'dispersal': 2293, 'temoin': 2241}
- v3 vers 10 « Bénis nos familles, bénis nos travaux » : {'dispersal': 19653, 'temoin': 20007}

## Audio (mesuré sur les clips)

- voir § Audio ci-dessus (LUFS / LRA / crête vraie par fichier)

## Non mesuré

- audio NON écouté (pas d'écoute humaine possible)
- gel : freezedetect peut signaler la carte finale lente (faux positif possible) — différences inter-frames non calculées pour l'instant : déclaré **non mesuré** sur ce point
