#!/usr/bin/env python3
"""Construit verses_map.json, plans.json et CARTE-VERS.md pour « Entre tes mains » (TechStein).

Moteur adapté de la production Rasengan Chidori (v8.3, §15). Source : « Entre tes mains.txt »
(LRC [mm:ss.xx], UTF-8). Le premier tag « C'est Techstein » est un crédit parlé : donnée conservée,
écran muet (§3.2/§10). Aucune traduction : tout est français (§7.5).
Plans : coupes tombant toujours sur un début de vers ; scènes 5.5:7.
"""
import glob, json, pathlib, re

BASE = pathlib.Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
lrc = pathlib.Path(glob.glob(str(RACINE / 'Entre tes mains.txt'))[0])
texte = lrc.read_bytes()
for enc in ('utf-8', 'cp1252'):
    try:
        lrc_text = texte.decode(enc); break
    except UnicodeDecodeError:
        continue

# Corrections d'orthographe du LRC (signalées, §7.5) : aucune correction nécessaire ici.
CORR = {}

# Refrain-titre identifié : « Entre Tes mains, je remets tout » (85,02 s, cf. analyse antérieure).
REFRAINS = [(85.02, 93.21)]

vers = []
for m, s, txt in re.findall(r'\[(\d+):([\d.]+)\](.*)', lrc_text):
    t = round(int(m) * 60 + float(s), 2); txt = txt.strip()
    if not txt:
        continue
    if t < 5.0:                                            # crédit parlé « C'est Techstein » : masqué
        vers.append(dict(lrc=t, debut=t, fin=None, disponible=True, texte_affiche=None,
                         masque='credit_parle', texte_source=txt))
        continue
    aff = txt
    for a, b in CORR.items(): aff = aff.replace(a, b)
    vers.append(dict(lrc=t, debut=t, fin=None, disponible=True, texte_source=txt,
                     texte_affiche=aff, traduction=None, recale=False))
for i, v in enumerate(vers):
    v['fin'] = vers[i + 1]['debut'] if i + 1 < len(vers) else v['debut'] + 3
    v['refrain'] = any(a <= v['debut'] < b for a, b in REFRAINS)
    v['id'] = f'v{i+1:02d}'; v['debut_source'] = v['lrc']

# (debut, scene, mouvement, transition) — coupes sur les débuts de vers. 20 scènes.
P = """0 01 avance fondu|5.14 02 droite fondu|10.03 03 monte iris|15.81 04 avance fondu|20.40 05 droite diagonale|28.6 06 avance fondu|33.31 07 gauche fondu|41.78 08 monte fondu|44.69 09 droite iris|53.05 11 avance fondu|58.48 12 recule fondu|65.97 13 droite diagonale|73.04 14 gauche fondu|74.3 15 monte fondu|78.27 16 avance iris|79.06 17 droite fondu|81.53 18 gauche fondu|85.02 19 avance iris|93.21 20 recule fondu"""
plans = [dict(debut=float(a), scene=f'{int(b):02d}', mouvement=c, transition=d)
         for a, b, c, d in (x.split() for x in re.split(r'[|\n]', P))]
json.dump(vers, open(BASE / 'verses_map.json', 'w'), ensure_ascii=False, indent=1)
json.dump(plans, open(BASE / 'plans.json', 'w'), ensure_ascii=False, indent=1)
L = ['# Carte des vers — Entre tes mains (TechStein)', '', '| # | Début | Fin | À l\'écran |', '|---|---|---|---|']
for v in vers:
    L.append(f"| {v['id']} | {v['debut']:.2f} | {v['fin']:.2f} | "
             f"{v['texte_affiche'] or '— rien (crédit parlé, masqué) —'} |")
(BASE / 'CARTE-VERS.md').write_text('\n'.join(L) + '\n')
print(len(vers), 'vers,', len(plans), 'plans,', len({p['scene'] for p in plans}), 'scènes')
