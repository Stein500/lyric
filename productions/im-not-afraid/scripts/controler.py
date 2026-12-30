"""Contrôle des livrables : controler.py <dossier> -> qa/controle.json ; sort en code 1 si un crédit interdit est trouvé
ou si un clip n'est pas conforme (dimensions, images, noir, gel, cercle, son).
Les mots interdits sont lus dans la source au moment du contrôle : ils ne sont écrits nulle part ici."""
import glob, json, math, pathlib, re, subprocess, sys
import cv2, numpy as np
from moteur import BASE, FF, FORMATS, RACINE, masque_coeur

# crédits techniques interdits §3.4 — mots lus ici, jamais écrits dans les livrables
INTERDITS = ['techstein', 'wolof techstein', 'beat wê', 'beat w', 'prod. techstein',
             'producteur', 'beatmaker', 'daisky']

def chercher(data, mot):
    d = data.lower(); return sum(d.count(mot.encode(e)) for e in ('utf-8', 'utf-16-le'))

def ff(*a): return subprocess.run([FF, '-hide_banner', *a], capture_output=True, text=True, errors='replace').stderr

def image(f, t, W, H):
    r = subprocess.run([FF, '-v', 'error', '-ss', f'{t:.3f}', '-i', f, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(H, W, 3).astype(int)

def angle_cercle(im, F):
    """Position réelle de la tête de lecture : on cherche la forme du cœur dans toute la médaille, sans indice sur la réponse."""
    cx, cy = F['med']; k = F['R'] + 40; z = im[cy - k:cy + k, cx - k:cx + k]
    rouge = ((z[..., 0] - z[..., 1] > 90) & (z[..., 0] - z[..., 2] > 40)).astype(np.float32); best = (-1, 0, 0)
    for s in range(42, 66, 2):
        t = np.pad(masque_coeur(s).astype(np.float32), 6); t /= t.max()
        _, v, _, (x, y) = cv2.minMaxLoc(cv2.matchTemplate(rouge, t, cv2.TM_CCOEFF_NORMED)); best = max(best, (v, x + t.shape[1] / 2 - k, y + t.shape[0] / 2 - k))
    return (math.atan2(best[1], -best[2]) / (2 * math.pi)) % 1 if best[0] > .6 else float('nan')

def comparer_son(f, t0, n):
    """Le son du clip est-il bien celui du maître, au bon endroit ? Corrélation et décalage, sans écoute."""
    maître = glob.glob(str(RACINE / "I'm not afraid*"))[0]
    lire = lambda *a: np.frombuffer(subprocess.run([FF, '-v', 'error', *a, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float)
    a = lire('-i', maître)[int(t0 * 8000):]; b = lire('-i', str(f)); pire = (2., 0)
    for t in ([10, 60, 110, 165] if n > 400 else [1, 5]):
        x = b[t * 8000:(t + 4) * 8000]; best = (-1., 0)
        for d in range(-800, 801):
            i = t * 8000 + d; y = a[i:i + len(x)]; best = max(best, (float(np.corrcoef(x, y)[0, 1]), d))
        pire = min(pire, best)
    return dict(correlation=round(pire[0], 4), decalage_ms=round(-pire[1] / 8, 2))

rap, faute = {}, 0
dossier = pathlib.Path(sys.argv[1])
for f in sorted(p for p in dossier.iterdir() if p.suffix in ('.mp4', '.jpg', '.png')):
    data = f.read_bytes(); tr = {m: chercher(data, m) + f.name.lower().count(m) for m in INTERDITS}
    piege = min(chercher(data + m.encode('utf-8'), m) - chercher(data, m) for m in INTERDITS)   # un mot réellement présent doit être détecté
    r = dict(octets=len(data), interdits_trouves=sum(tr.values()), test_a_l_envers_mot_ajoute_detecte=piege >= 1)
    faute |= sum(tr.values()) > 0 or piege < 1
    if f.suffix == '.mp4':
        info = ff('-i', str(f)); w, h = map(int, re.search(r', (\d{3,4})x(\d{3,4})', info).groups())
        plein = ff('-i', str(f), '-vf', 'blackdetect=d=0.05:pix_th=0.10,freezedetect=n=-70dB:d=0.5', '-af', 'ebur128=peak=true', '-f', 'null', '-')
        strict = ff('-i', str(f), '-an', '-vf', 'blackdetect=d=0.05:pic_th=0.98:pix_th=0.10,freezedetect', '-f', 'null', '-')
        n = int(re.findall(r'frame=\s*(\d+)', plein)[-1]); s = plein[plein.rfind('Summary:'):]
        r.update(dimensions=f'{w}x{h}', images=n, duree=round(n / 30, 3), codec=re.findall(r'(?:Video|Audio): (\w+)', info)[:2],
                 cadence=re.search(r'([\d.]+) fps', info).group(1), couleur=bool(re.search(r'\(tv, bt709[,)]', info)), metadonnees=re.findall(r'(?:encoder|title|artist|comment|handler_name)\s*:\s*(.*)', info),
                 faststart=data.find(b'moov') < data.find(b'mdat'), noir_pix010=plein.count('black_start'), noir_pic098=strict.count('black_start'),
                 gels_70dB=plein.count('freeze_start'), gels_defaut=strict.count('freeze_start'), lufs=float(re.search(r'I:\s+(-?[\d.]+)', s).group(1)),
                 lra=float(re.search(r'LRA:\s+([\d.]+)', s).group(1)), crete_vraie=float(re.search(r'Peak:\s+(-?[\d.]+)', s).group(1)))
        F = FORMATS['9x16' if h == 1920 else '5.5x7']
        # teaser : progression sur sa propre durée ; clip : progression sur la durée réelle du maître (sans OUTRO)
        if n <= 400:
            D = n / 30
        else:
            _maître = glob.glob(str(RACINE / "I'm not afraid*"))[0]
            _lire = lambda *a: np.frombuffer(subprocess.run([FF, '-v', 'error', *a, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(float)
            D = len(_lire('-i', _maître)) / 8000
        r['cercle'] = [dict(t=t, attendu=round(min(1, t / D), 3), mesure=round(angle_cercle(image(str(f), t, w, h), F), 3)) for t in ([20, 60, 95, 130, 160, 178] if n > 400 else [2.5, 5, 7.5])]
        ATT = {'clip-im-not-afraid-9x16': (1080, 1920, 6604), 'clip-im-not-afraid-5.5x7': (1100, 1400, 6604),
               'teaser-im-not-afraid-9x16': (1080, 1920, 300)}[f.stem]
        r['son'] = comparer_son(f, 89.9 if f.stem.startswith('teaser') else 0., n)
        r['conforme'] = bool((w, h, n) == ATT and r['cadence'] == '30' and r['codec'] == ['h264', 'aac'] and r['couleur'] and r['faststart'] and not r['noir_pix010'] and not r['noir_pic098']
                             and not r['gels_70dB'] and all(abs((c['attendu'] - c['mesure'] + .5) % 1 - .5) <= .015 for c in r['cercle']) and not [m for m in r['metadonnees'] if m.strip()] and r['son']['correlation'] > .98 and abs(r['son']['decalage_ms']) <= 25)
        faute |= not r['conforme']
    rap[f.name] = r
json.dump(rap, open(BASE / 'qa/controle.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps(rap, ensure_ascii=False, indent=1)); print('CREDITS INTERDITS :', sum(x['interdits_trouves'] for x in rap.values()), '| CONTROLE', 'ECHEC' if faute else 'REUSSI'); sys.exit(int(bool(faute)))
