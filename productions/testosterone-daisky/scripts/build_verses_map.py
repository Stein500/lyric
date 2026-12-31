#!/usr/bin/env python3
"""Construit verses_map.json depuis Testostérone.txt (encodage UTF-8).

Correction C : chaque marque `-M:SS` du fichier source est la FIN du vers ;
le début réel est la marque précédente. Les crédits techniques parlés sont
conservés avec texte_affiche: null et masque: "credit_technique".
"""
import json, re, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SRC = os.path.join(ROOT, 'Testostérone.txt')
OUT = os.path.join(ROOT, 'productions', 'testosterone-daisky', 'verses_map.json')

CREDIT = re.compile(r'wolof\s+techstein\s+beat\s+w[êe]', re.I)
MARK = re.compile(r'(?:-|\s)(\d+):(\d{2}(?:\.\d+)?)\s*$')
SEC = re.compile(r'^\[([^\]]+)\]')

def sec(s):
    return float(s.split(':')[0]) * 60 + float(s.split(':')[1])

def section_key(label):
    l = label.upper()
    if 'INTRO' in l: return 'intro'
    if 'REFRAIN FINAL' in l: return 'refrain_final'
    if 'REFRAIN' in l: return 'refrain'
    if 'PRÉ-REFRAIN' in l or 'PRE-REFRAIN' in l: return 'pre_refrain'
    if 'COUPLET' in l: return 'couplet'
    if 'PONT' in l: return 'pont'
    if 'OUTRO' in l: return 'outro'
    return 'autre'

raw = []
section = 'intro'
for line in open(SRC, encoding='utf-8'):
    s = line.strip()
    if not s or s.startswith('"Trap /'):
        continue
    m = SEC.match(s)
    if m:
        section = section_key(m.group(1))
        continue
    m = MARK.search(s)
    if not m:
        continue
    span = re.search(r'(\d+:\d{2})\s*-\s*(\d+:\d{2})', s)
    end = sec(m.group(1) + ':' + m.group(2))
    debut_explicite = None
    if span:
        debut_explicite = sec(span.group(1))
        end = sec(span.group(2))
    text = s[:m.start()].strip()
    # crédit parlé « 0:05-0:07 » : bornes explicites
    text = s[:m.start()].strip()
    raw.append({'section': section, 'texte_source': text, 'fin_marquee': end, 'debut_explicite': debut_explicite})

verses = []
prev_end = 0.0
for i, r in enumerate(raw):
    # debut = fin du vers précédent (correction C), sauf crédit à bornes explicites
    if r.get('debut_explicite') is not None:
        start = r['debut_explicite']
    else:
        start = prev_end
    end = r['fin_marquee']
    if end <= start:
        end = start + 1.5
    is_credit = bool(CREDIT.search(r['texte_source']))
    # marque 0:36.5 = fin du refrain 1 juste avant le tag ; ne pas laisser un trou
    verses.append({
        'id': f'V{i+1:02d}',
        'section': r['section'],
        'debut_s': round(start, 2),
        'fin_s': round(end, 2),
        'texte_source': r['texte_source'],
        'texte_affiche': None if is_credit else r['texte_source'],
        'masque': 'credit_technique' if is_credit else None,
        'traduction_fr': None,
        'langue': 'fr',
        'note': 'debut = fin du vers precedent (marque -M:SS = fin)' if not is_credit else 'credit parle : jamais affiche',
    })
    prev_end = end

# Le tag de fin de refrain à 0:36.5 ne doit pas décaler le vers 1 du couplet 1 :
# le couplet 1 commence à la fin du dernier vers du refrain (0:36).
for i, v in enumerate(verses):
    if v['section'] == 'couplet' and i > 0 and verses[i-1]['section'] == 'refrain':
        v['debut_s'] = verses[i-1]['fin_s']

# Refrain = bloc contigu marqué refrain (R1 : 4 vers) ; bornes teaser = premier début, dernière fin
r1 = [v for v in verses if v['section'] == 'refrain' and v['debut_s'] < 60]
teaser = [round(r1[0]['debut_s'], 2), round(r1[-1]['fin_s'], 2)]

data = {
    'titre': 'Testostérone',
    'source': 'Testostérone.txt',
    'regle_debut': 'chaque marque -M:SS = FIN du vers ; debut = marque precedente (correction C)',
    'credit_technique': 'texte_affiche null + masque credit_technique, filtre applique au rendu',
    'duree_maitre_s': 208.152,
    'refrain_bloc_contigu_s': teaser,
    'vers': verses,
}
json.dump(data, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('verses:', len(verses), 'refrain:', teaser)
for v in verses[:14]:
    print(v['id'], v['section'], v['debut_s'], v['fin_s'], v['masque'] or '', v['texte_affiche'] or v['texte_source'])
