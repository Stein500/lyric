#!/usr/bin/env python3
"""Contrôle des livrables : controler.py <dossier> -> qa/controle.json ; sort en code 1 si un crédit interdit est trouvé.

Mots interdits (crédits techniques, §3) : ceux de la source instrumentale (nom non recopié) et
« Suno » (plateforme de la source prière). Le badge affiche TechStein (artiste, autorisé) et le
titre « Entre tes mains » (autorisé). Le test à l'envers prouve que le scanner détecte bien.
"""
import json, math, pathlib, re, subprocess, sys
import numpy as np
from moteur import BASE, FF, FORMATS

INTERDITS = ['FL Studio', 'T.I.', 'Whatever You Like', 'Instrumental', 'Remake', 'MP3_70K', 'Suno']
DUR_AUDIO = 107.08                                   # durée décodée du master


def chercher(data, mot):
    d = data.lower()
    return sum(d.count(mot.lower().encode(e)) for e in ('utf-8', 'utf-16-le'))


def ff(*a):
    return subprocess.run([FF, '-hide_banner', *a], capture_output=True, text=True, errors='replace').stderr


def image(f, t, W, H):
    r = subprocess.run([FF, '-v', 'error', '-ss', f'{t:.3f}', '-i', f, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W, 3).astype(int)


def angle_cercle(im, F):
    """Part du cercle réellement coloriée, mesurée sur l'image rendue."""
    a = np.arange(0, 360, 1); ok = []
    for d in a:
        th = math.radians(d); m = 0
        for r in range(F['R'] - 8, F['R'] + 5, 2):
            x, y = int(F['med'][0] + r * math.sin(th)), int(F['med'][1] - r * math.cos(th)); p = im[y, x]
            m += (p[0] - p[2] > 40)
        ok.append(m >= 2)
    return sum(ok) / 360


rap, faute = {}, 0
dossier = pathlib.Path(sys.argv[1])
for f in sorted(p for p in dossier.iterdir() if p.suffix in ('.mp4', '.jpg', '.png')):
    data = f.read_bytes()
    tr = {m: chercher(data, m) + f.name.lower().count(m) for m in INTERDITS}
    piege = chercher(data + INTERDITS[0].encode(), INTERDITS[0])
    r = dict(octets=len(data), interdits_trouves=sum(tr.values()),
             test_a_l_envers_mot_ajoute_detecte=piege >= 1)
    faute |= sum(tr.values()) > 0 or piege < 1
    if f.suffix == '.mp4':
        info = ff('-i', str(f))
        w, h = map(int, re.search(r', (\d{3,4})x(\d{3,4})', info).groups())
        plein = ff('-i', str(f), '-vf', 'blackdetect=d=0.05:pix_th=0.10,freezedetect=n=-70dB:d=0.5', '-af', 'ebur128=peak=true', '-f', 'null', '-')
        strict = ff('-i', str(f), '-an', '-vf', 'blackdetect=d=0.05:pix_th=0.98,freezedetect', '-f', 'null', '-')
        n = int(re.findall(r'frame=\s*(\d+)', plein)[-1])
        s = plein[plein.rfind('Summary:'):]
        r.update(dimensions=f'{w}x{h}', images=n, duree=round(n / 30, 3),
                 codec=re.findall(r'(?:Video|Audio): (\w+)', info)[:2],
                 cadence=re.search(r'([\d.]+) fps', info).group(1), couleur='bt709' in info,
                 metadonnees=re.findall(r'(?:encoder|title|artist|comment|handler_name)\s*:\s*(.*)', info),
                 faststart=data.find(b'moov') < data.find(b'mdat'),
                 noir_pix010=plein.count('black_start'), noir_pix098=strict.count('black_start'),
                 gels_70dB=plein.count('freeze_start'), gels_defaut=strict.count('freeze_start'),
                 lufs=float(re.search(r'I:\s+(-?[\d.]+)', s).group(1)),
                 lra=float(re.search(r'LRA:\s+([\d.]+)', s).group(1)),
                 crete_vraie=float(re.search(r'Peak:\s+(-?[\d.]+)', s).group(1)))
        F = FORMATS['9x16' if h == 1920 else '5x7']
        temps = [2.5, 5, 7.5] if n <= 400 else [10, 40, 70, 95, 105]
        r['cercle'] = [dict(t=t, attendu=round(min(1, t / DUR_AUDIO), 3), mesure=round(angle_cercle(image(str(f), t, w, h), F), 3)) for t in temps]
    rap[f.name] = r
json.dump(rap, open(BASE / 'qa/controle.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(rap, ensure_ascii=False, indent=1))
print('CREDITS INTERDITS :', 'TROUVES' if faute else 'aucun')
sys.exit(int(faute))
