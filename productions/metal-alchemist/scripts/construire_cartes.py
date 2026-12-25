"""Construit verses_map.json, plans.json et CARTE-VERS.md depuis le LRC du dépôt (Windows-1252).
Metal Alchemist — crédits parlés masqués (§3.2), traductions fon->français confirmées seulement (§7.5)."""
import glob, json, pathlib, re
BASE = pathlib.Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
lrc = pathlib.Path(glob.glob(str(RACINE / 'Metal Alchemist*.lrc'))[0]).read_bytes().decode('cp1252')

# Le LRC est décodé en Windows-1252 : l'orthographe (cœur, crâne, Validé) est déjà correcte.
CORR = {}

# Fon -> français. SEULES les traductions confirmées sont portées ; les mots fon dont le sens
# n'est pas confirmé restent tels que chantés et sont signalés dans la fiche (§7.5).
# Confirmés : Gbètché = « ma voix » (fon/goun) ; Dokpè (Dòkpè) = « patience » ; Wanyiyi = « l'amour »
# (sous-titre du morceau Wanyiyi (L'Amour)).
TRAD = {
 'Gbètché vivi ma vie brille': "Ma voix vivante, ma vie brille",
 'Wanyiyi dans la machine': "L'amour dans la machine",
 'Dokpè nou mahou on avance': "Patience, nous on avance",
}
# Mots fon au sens NON confirmé (signalés, jamais traduits à l'écran) :
# Gbafore nouyé, Tchité, Djayi man Roumindé, Monwê, Yoryor, Wadjaya, mahou.
REFRAINS = [(8.90, 21.81), (37.77, 50.57), (72.11, 85.07)]

vers = []
for m, s, txt in re.findall(r'\[(\d+):([\d.]+)\](.*)', lrc):
    t = round(int(m) * 60 + float(s), 2); txt = txt.strip()
    if re.search(r'\bbeat\b', txt, re.I):           # crédit parlé : donnée gardée, écran propre
        vers.append(dict(lrc=t, debut=t, fin=None, disponible=True, texte_affiche=None,
                         masque='credit_technique')); continue
    aff = txt
    for a, b in CORR.items(): aff = aff.replace(a, b)
    vers.append(dict(lrc=t, debut=t, fin=None, disponible=True, texte_source=txt,
                     texte_affiche=aff, traduction=TRAD.get(aff), recale=False))
for i, v in enumerate(vers):
    v['fin'] = vers[i + 1]['debut'] if i + 1 < len(vers) else v['debut'] + 3
    v['refrain'] = any(a <= v['debut'] < b for a, b in REFRAINS)
    v['id'] = f'v{i+1:02d}'; v['debut_source'] = v['lrc']

# Contrôle : chaque vers confirmé DOIT porter sa traduction (garde-fou anti-faute de frappe).
for ligne in TRAD:
    assert any(v['texte_affiche'] == ligne and v['traduction'] for v in vers), f'traduction manquante : {ligne}'

# (début, scène, mouvement, transition) — les coupes tombent toujours sur un début de vers.
P = """0 1 avance fondu|2.54 2 monte fondu|4.06 3 avance iris|5.60 4 gauche fondu|7.88 5 droite diagonale|8.90 6 avance fondu
12.07 7 gauche fondu|15.34 8 avance iris|21.81 9 recule fondu|24.88 10 droite diagonale|28.16 11 avance fondu|31.27 12 monte fondu
34.76 13 gauche iris|36.14 14 avance fondu|37.77 6 droite fondu|40.89 7 gauche diagonale|44.24 8 avance fondu|50.57 15 avance iris
52.25 16 recule fondu|53.70 17 droite fondu|55.30 18 gauche diagonale|57.03 19 avance fondu|60.12 20 monte iris|61.83 21 droite fondu
63.37 22 gauche fondu|66.64 23 avance fondu|69.78 24 recule iris|72.11 6 avance fondu|76.06 7 droite diagonale|79.30 8 gauche fondu
85.07 1 avance fondu|87.92 3 recule iris"""
plans = [dict(debut=float(a), scene=f'{int(b):02d}', mouvement=c, transition=d)
         for a, b, c, d in (x.split() for x in re.split(r'[|\n]', P))]
json.dump(vers, open(BASE / 'verses_map.json', 'w'), ensure_ascii=False, indent=1)
json.dump(plans, open(BASE / 'plans.json', 'w'), ensure_ascii=False, indent=1)
L = ['# Carte des vers — Metal Alchemist', '', '| # | Début | Fin | À l\'écran | Traduction affichée |', '|---|---|---|---|---|']
for v in vers:
    L.append(f"| {v['id']} | {v['debut']:.2f} | {v['fin']:.2f} | "
             f"{v['texte_affiche'] or '— rien (crédit parlé, masqué) —'} | {v.get('traduction') or ''} |")
(BASE / 'CARTE-VERS.md').write_text('\n'.join(L) + '\n')
print(len(vers), 'vers,', sum(bool(v.get('traduction')) for v in vers), 'traduits,', len(plans), 'plans,', len({p['scene'] for p in plans}), 'scènes')
