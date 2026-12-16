# CONTROLES — Fêtes 2027 (§11)

- `clip-01-voeux-dsky-wtbw.mp4` : **conforme** — 90.0 s / 2700 frames (attendu 90.0 s / 2700) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
  - noir 0.10/0.98 : [] / [('0', '89.966667')]
  - gel défaut / -70dB : [] / []
  - audio : {'lufs_integre': -13.5, 'lra': 6.8, 'crete_vraie_dbfs': 2.7}
- `clip-02-encouragement-dsky-wtbw.mp4` : **conforme** — 90.0 s / 2700 frames (attendu 90.0 s / 2700) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
  - noir 0.10/0.98 : [] / [('0', '65.333333'), ('65.433333', '71.8'), ('71.933333', '79.233333'), ('79.366667', '84.966667')]
  - gel défaut / -70dB : [] / []
  - audio : {'lufs_integre': -13.2, 'lra': 2.5, 'crete_vraie_dbfs': 2.4}
- `clip-03-priere-dsky-wtbw.mp4` : **conforme** — 90.0 s / 2700 frames (attendu 90.0 s / 2700) · [1080, 1920] @30 · faststart=True · h264=True · yuv420p=True · bt709=True
  - noir 0.10/0.98 : [] / [('0', '30'), ('49.933333', '55.1'), ('59.533333', '89.966667')]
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

- 35 vers comparés source↔rendu : **conforme** (identité stricte)
- planches : `rapports/planche-v1.jpg`, `planche-v2.jpg`, `planche-v3.jpg` (lecture 1:1 des bandes de texte)

## Zones sûres et largeurs

- 35 vers : **conforme** (largeur max 729 px / 740 ; bloc y 330→1420 (salve C « écrits ×3 » ; badge et filet dégagés)

## Souffle lumineux (innovation)

- v1 vers 2 « Joyeux Noël à toi qui tiens bon. » : {'dispersal': 9551, 'temoin': 1285}
- v1 vers 7 « Le meilleur n'est pas encore écrit. » : {'dispersal': 7016, 'temoin': 7054}
- v1 vers 10 « LE MEILLEUR ARRIVE. » : {'dispersal': 21744, 'temoin': 28540}
- v2 vers 2 « TU VAS Y ARRIVER » : {'dispersal': 116319, 'temoin': 146617}
- v2 vers 7 « Ne compare pas ton début. » : {'dispersal': 224782, 'temoin': 215811}
- v2 vers 10 « Le doute tue plus que l'échec. » : {'dispersal': 39160, 'temoin': 39921}
- v3 vers 2 « Après la nuit, le jour se lève. » : {'dispersal': 5329, 'temoin': 5335}
- v3 vers 7 « La foi déplace les montagnes. » : {'dispersal': 97314, 'temoin': 76701}
- v3 vers 10 « Amen. Ton plus beau jour vient. » : {'dispersal': 74233, 'temoin': 72945}

## Audio (mesuré sur les clips)

- voir § Audio ci-dessus (LUFS / LRA / crête vraie par fichier)

## Non mesuré

- audio NON écouté (pas d'écoute humaine possible)
- gel : freezedetect peut signaler la carte finale lente (faux positif possible) — différences inter-frames non calculées pour l'instant : déclaré **non mesuré** sur ce point
