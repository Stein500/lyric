"""Construit verses_map.json, plans.json et CARTE-VERS.md depuis le LRC du dépôt (Windows-1252).
Adapter du moteur precedent (« Nes Pour Briller ») : motif Rasengan*.lrc, aucun vers traduit
(les mots en langue beninoise restent tels que chantes), plans cales sur les debuts de vers."""
import glob, json, pathlib, re
BASE = pathlib.Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
lrc = pathlib.Path(glob.glob(str(RACINE / 'Rasengan*.lrc'))[0]).read_bytes().decode('cp1252')

# Orthographe : le LRC a perdu le « œ » (ecrit cSur).
CORR = {'cSur': 'cœur'}

# Refrains provisoires d'apres le LRC (a confirmer sur l'audio).
REFRAINS = [(9.66, 33.7), (61.74, 82.0), (121.26, 146.1)]

vers = []
for m, s, txt in re.findall(r'\[(\d+):([\d.]+)\](.*)', lrc):
    t = round(int(m) * 60 + float(s), 2); txt = txt.strip()
    if re.search(r'\bbeat\b', txt, re.I):           # credit parle : donnee gardee, ecran propre
        vers.append(dict(lrc=t, debut=t, fin=None, disponible=True, texte_affiche=None,
                         masque='credit_technique')); continue
    aff = txt
    for a, b in CORR.items(): aff = aff.replace(a, b)
    vers.append(dict(lrc=t, debut=t, fin=None, disponible=True, texte_source=txt,
                     texte_affiche=aff, traduction=None, recale=False))
for i, v in enumerate(vers):
    v['fin'] = vers[i + 1]['debut'] if i + 1 < len(vers) else v['debut'] + 3
    v['refrain'] = any(a <= v['debut'] < b for a, b in REFRAINS)
    v['id'] = f'v{i+1:02d}'; v['debut_source'] = v['lrc']

# (debut, scene, mouvement, transition) — les coupes tombent toujours sur un debut de vers.
P = """0 1 avance fondu|9.66 17 avance fondu|13.91 1 droite fondu|17.04 3 avance iris|20.87 15 monte fondu|23.4 11 droite fondu|26.77 10 avance fondu|33.04 17 recule iris|40.87 11 droite fondu|42.53 2 avance diagonale|44.13 16 gauche fondu|45.78 9 monte fondu|47.56 4 droite diagonale|49.21 16 gauche fondu|51.02 12 avance fondu|52.72 3 droite fondu|54.38 7 avance fondu|60.36 11 monte iris|61.74 17 avance fondu|65.51 1 droite fondu|69.03 17 avance iris|71.65 14 gauche fondu|73.28 12 droite fondu|75.01 6 avance fondu|80.98 15 recule iris|81.95 3 droite fondu|89.15 5 monte fondu|90.53 15 gauche diagonale|92.28 16 droite fondu|94.03 7 avance fondu|95.92 16 droite fondu|97.52 5 gauche fondu|99.19 12 droite fondu|100.83 3 avance iris|102.69 6 monte fondu|107.69 14 gauche fondu|110.83 17 droite fondu|112.6 14 recule fondu|114.3 4 avance diagonale|115.61 16 droite fondu|117.41 12 gauche fondu|119.06 6 avance iris|121.26 17 avance fondu|124.03 1 droite fondu|127.47 17 avance iris|130.11 11 droite fondu|131.87 8 gauche fondu|133.43 6 recule fondu|140.69 15 monte iris|146.06 17 droite fondu|155.4 1 avance fondu|157.47 2 droite fondu|158.78 3 gauche fondu|160.3 17 recule iris"""
plans = [dict(debut=float(a), scene=f'{int(b):02d}', mouvement=c, transition=d)
         for a, b, c, d in (x.split() for x in re.split(r'[|\n]', P))]
json.dump(vers, open(BASE / 'verses_map.json', 'w'), ensure_ascii=False, indent=1)
json.dump(plans, open(BASE / 'plans.json', 'w'), ensure_ascii=False, indent=1)
L = ['# Carte des vers — Rasengan Chidori (Vent et Foudre)', '', '| # | Début | Fin | À l\'écran |', '|---|---|---|---|']
for v in vers:
    L.append(f"| {v['id']} | {v['debut']:.2f} | {v['fin']:.2f} | "
             f"{v['texte_affiche'] or '— rien (crédit parlé, masqué) —'} |")
(BASE / 'CARTE-VERS.md').write_text('\n'.join(L) + '\n')
print(len(vers), 'vers,', len(plans), 'plans,', len({p['scene'] for p in plans}), 'scènes')
