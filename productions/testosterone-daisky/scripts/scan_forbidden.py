#!/usr/bin/env python3
"""v8.5 §3.4 : scanner des crédits techniques interdits + test à l'envers.

Sort en code 1 si une occurrence interdite est trouvée dans les octets bruts,
les métadonnées conteneur, les tags audio ou le nom de fichier.
Usage:
  python3 scan_forbidden.py <fichier...>
  python3 scan_forbidden.py --selftest <fichier>
"""
import sys, os, re, json
from mutagen import File as MutagenFile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
FORBIDDEN = ['wolof techstein beat wê', 'wolof techstein', 'techstein',
             'stein2000', 'beat wê', 'sunocom', 'suno', 'lavf60']

def texts_in_file(path):
    data = open(path, 'rb').read()
    yield 'octets_bruts', data.decode('latin-1')
    try:
        m = MutagenFile(path, easy=False)
        if m and m.tags:
            for k, v in m.tags.items():
                yield f'tag:{k}', str(v)
        if m and hasattr(m, 'info'):
            yield 'info', str(m.info)
    except Exception:
        pass

def scan(path, words):
    found = {w: [] for w in words}
    name = os.path.basename(path)
    for w in words:
        if w.lower() in name.lower():
            found[w].append('nom_de_fichier')
    for src, txt in texts_in_file(path):
        low = txt.lower()
        for w in words:
            c = low.count(w.lower())
            if c:
                found[w].append(f'{src}:{c}')
    return found

if __name__ == '__main__':
    args = sys.argv[1:]
    selftest = args and args[0] == '--selftest'
    if selftest:
        target = args[1]
        r = scan(target, ['testostérone'])
        total = sum(len(v) for v in r.values())
        print(json.dumps({'mode': 'test_a_l_envers', 'mot': 'testostérone',
                          'occurrences': r['testostérone'], 'total': total}, ensure_ascii=False, indent=2))
        sys.exit(0 if total > 0 else 1)
    if not args:
        print('usage: scan_forbidden.py <file...> | --selftest <file>', file=sys.stderr)
        sys.exit(2)
    report, bad = {}, False
    for p in args:
        r = scan(p, FORBIDDEN)
        report[os.path.basename(p)] = r
        if any(r.values()):
            bad = True
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(1 if bad else 0)
