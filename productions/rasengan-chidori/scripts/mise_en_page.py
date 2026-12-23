"""Contrôle rapide avant rendu : largeur, zones sûres, visages, contrastes, pour chaque vers et chaque format."""
import json
from moteur import BASE, FORMATS, Film
for k, F in FORMATS.items():
    f = Film(k); R = f.rapport; json.dump(R, open(BASE / f'qa/mise-en-page-{k}.json', 'w'), ensure_ascii=False, indent=1)
    print(k, '| substitués', f.S.substituts, '| largeur max', max(r['largeur'] for r in R), '| tailles', sorted({r['taille'] for r in R}), '| trad', sorted({r['taille_trad'] for r in R if r['taille_trad']}),
          '\n   marge mini au menton', min(r['haut'] - r['menton'] for r in R), '| bas max', max(r['bas'] for r in R), '/', F['bas'], '| séparation mini', min(min(r['sep_p10'], r['sep_p90']) for r in R),
          '| trad/halo mini', min(r['c_trad_halo'] for r in R), '| encres', {e: sum(r['encre'] == e for r in R) for e in ('creme', 'noir')}, '| médaille sur visage :', [p['scene'] for p in f.plans if p.get('touche')])
    print('   petits :', [(r['id'], r['texte'], r['taille']) for r in R if r['taille'] < 132])
