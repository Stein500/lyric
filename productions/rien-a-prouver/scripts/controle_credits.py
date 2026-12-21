#!/usr/bin/env python3
"""Contrôle indicatif d'octets et noms, pas de reconnaissance d'image ou de son."""
from pathlib import Path
import re
import tempfile

ROOT = Path(__file__).resolve().parents[3]
PROD = ROOT / 'productions' / 'rien-a-prouver'
sources = list(ROOT.glob('Rien à Prouver - En Paix*.lrc'))
if len(sources) != 1:
    raise SystemExit('Source LRC introuvable ou ambiguë')
source = sources[0].read_bytes().decode('cp1252')
credit = next(line.split(']', 1)[1] for line in source.splitlines()
              if re.match(r'\[\d+:\d+\.\d+\]', line) and 'beat w' in line.lower())
# Extraire les noms propres de la ligne masquée et le suffixe du nom de source.
terms = [w for w in re.findall(r'[\wÀ-ÿ]+', credit) if len(w) >= 5]
terms.append(sources[0].stem.rsplit(' - ', 1)[-1])
terms = list(dict.fromkeys(t.casefold() for t in terms))

def scan(files, needles):
    matches = []
    patterns = [n.encode('utf-8').lower() for n in needles]
    for file in files:
        data = file.read_bytes().lower()
        name = str(file.name).casefold()
        if any(n in name for n in needles) or any(p in data for p in patterns):
            matches.append(file.name)
    return matches

files = [p for p in (PROD / 'livrables').iterdir() if p.is_file()]
files += [p for p in (PROD / 'travail').glob('*-maquette.mp4') if p.is_file()]
control = 'controlepositif7319'
with tempfile.TemporaryDirectory() as d:
    probe = Path(d) / 'test.dat'
    probe.write_text('prefixe ' + control + ' suffixe', encoding='utf-8')
    reverse_ok = scan([probe], [control]) == ['test.dat']
hits = scan(files, terms)
print('Contrôle positif synthétique :', 'DÉTECTÉ' if reverse_ok else 'ÉCHEC')
print('Fichiers examinés :', len(files))
print('Résultat noms et octets UTF-8 :', 'DÉTECTION' if hits else 'aucune détection')
print('Périmètre : couvertures livrables et maquettes MP4 présentes ; pas de contrôle OCR, audio, métadonnées structurées ou encodages alternatifs.')
if hits:
    print('Fichiers concernés :', ', '.join(hits))
if not reverse_ok or hits:
    raise SystemExit(1)
