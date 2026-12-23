"""Construit verses_map.json, plans.json et CARTE-VERS.md depuis le LRC du dépôt (Windows-1252)."""
import glob, json, pathlib, re
BASE = pathlib.Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
lrc = pathlib.Path(glob.glob(str(RACINE / 'Wanyiyi*.lrc'))[0]).read_bytes().decode('cp1252')

# Orthographe : le LRC a perdu le « œ » et coupé deux mots japonais écrits en un seul mot ailleurs.
CORR = {'cSur': 'cœur', 'wakatte ru': 'wakatteru', 'ai shiteru': 'aishiteru'}

# Japonais -> français. Seuls les vers contenant du japonais sont traduits ;
# les mots en langue béninoise restent tels que chantés.
TRAD = {
 'Aishiteru': "Je t'aime",
 'Kimi wo aishiteru': "Toi, je t'aime",
 'Zutto soba ni iru yo': "Je serai toujours à tes côtés",
 'Suki da yo, wakatteru': "Je t'aime, tu le sais",
 'Aishiteru, shitteru desho': "Je t'aime, tu le sais, non\xa0?",
 'Hanaretemo wasurenai': "Même loin, je ne t'oublie pas",
 'Aishiteru, aishiteru': "Je t'aime, je t'aime",
 'Kokoro kara aishiteru': "Je t'aime du fond du cœur",
 'Dakishimete, hanasanai de': "Serre-moi fort, ne me lâche pas",
 'Itsumo arigatou': "Merci pour tout, toujours",
 'Ayon dèkpè, kimi wa kirei': "Tu es belle",
 'Shinjiteru yo': "Je crois en toi",
}
# Départs recalés : attaque vocale lue au spectrogramme, confirmée par les autres refrains.
DEBUT = {35.94: 36.95, 52.39: 53.10, 156.17: 156.80, 165.07: 165.70, 168.35: 168.55}
FIN = {7.91: 10.6, 12.66: 14.8, 52.39: 56.0, 110.59: 117.0, 132.96: 136.0,
       156.17: 159.6, 165.07: 168.2, 168.35: 171.8}
REFRAINS = [(36.9, 56.1), (81.3, 99.4), (117.0, 136.1)]

vers = []
for m, s, txt in re.findall(r'\[(\d+):([\d.]+)\](.*)', lrc):
    t = round(int(m) * 60 + float(s), 2); txt = txt.strip()
    if re.search(r'\bbeat\b', txt, re.I):           # crédit parlé : donnée gardée, écran propre
        vers.append(dict(lrc=t, debut=t, fin=None, disponible=True, texte_affiche=None,
                         masque='credit_technique')); continue
    aff = txt
    for a, b in CORR.items(): aff = aff.replace(a, b)
    vers.append(dict(lrc=t, debut=DEBUT.get(t, t), fin=None, disponible=True, texte_source=txt,
                     texte_affiche=aff, traduction=TRAD.get(aff), recale=t in DEBUT))
for i, v in enumerate(vers):
    v['fin'] = FIN.get(v['lrc'], vers[i + 1]['debut'] if i + 1 < len(vers) else v['debut'] + 3)
    v['refrain'] = any(a <= v['debut'] < b for a, b in REFRAINS)
    v['id'] = f'v{i+1:02d}'; v['debut_source'] = v['lrc']

japonais = re.compile(r'aishiteru|zutto|suki da|hanaretemo|kokoro|dakishimete|arigatou|kirei|shinjiteru', re.I)
manque = [v['id'] for v in vers if v['texte_affiche'] and japonais.search(v['texte_affiche']) and not v['traduction']]
assert not manque, f'vers japonais sans traduction : {manque}'

# (début, scène, mouvement, transition) — les coupes tombent toujours sur un début de vers.
P = """0 1 avance fondu|6.2 18 monte fondu|7.91 3 avance iris|12.66 4 gauche fondu|17.16 6 droite diagonale|20.37 9 avance fondu
22.99 14 gauche fondu|27.89 5 avance diagonale|30.38 10 droite fondu|34.21 17 avance fondu|36.95 13 recule iris|41.48 2 droite fondu
43.99 7 gauche diagonale|48.04 12 monte fondu|50.37 19 avance iris|53.10 1 recule fondu|56.0 18 droite fondu|59.7 16 avance iris
63.41 4 avance fondu|68.11 6 gauche fondu|70.47 11 avance iris|74.82 5 droite diagonale|76.96 15 gauche fondu|81.39 9 recule iris
85.97 12 monte fondu|88.21 8 gauche diagonale|92.61 17 avance fondu|94.59 13 droite iris|97.36 14 avance fondu|99.46 16 recule iris
103.70 5 avance fondu|105.77 10 gauche fondu|110.59 18 avance fondu|113.8 1 droite fondu|117.05 19 recule iris|121.45 2 gauche fondu
123.63 7 droite diagonale|125.72 8 avance fondu|128.02 12 monte fondu|130.21 11 recule iris|132.96 20 avance fondu|136.0 16 gauche iris
140.0 3 droite fondu|144.0 14 recule fondu|148.0 9 droite fondu|152.4 17 monte fondu|156.80 13 avance iris|161.0 6 recule fondu
165.70 20 droite iris|168.55 18 avance fondu|171.8 1 recule fondu"""
plans = [dict(debut=float(a), scene=f'{int(b):02d}', mouvement=c, transition=d)
         for a, b, c, d in (x.split() for x in re.split(r'[|\n]', P))]
json.dump(vers, open(BASE / 'verses_map.json', 'w'), ensure_ascii=False, indent=1)
json.dump(plans, open(BASE / 'plans.json', 'w'), ensure_ascii=False, indent=1)
L = ['# Carte des vers — Wanyiyi (L\'Amour)', '', '| # | Début | Fin | À l\'écran | Traduction affichée |', '|---|---|---|---|---|']
for v in vers:
    L.append(f"| {v['id']} | {v['debut']:.2f}{' *' if v.get('recale') else ''} | {v['fin']:.2f} | "
             f"{v['texte_affiche'] or '— rien (crédit parlé, masqué) —'} | {v.get('traduction') or ''} |")
L += ['', '\\* départ recalé sur la voix (le LRC était en avance).']
(BASE / 'CARTE-VERS.md').write_text('\n'.join(L) + '\n')
print(len(vers), 'vers,', sum(bool(v.get('traduction')) for v in vers), 'traduits,', len(plans), 'plans,', len({p['scene'] for p in plans}), 'scènes')
