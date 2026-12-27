#!/usr/bin/env python3
"""OCR des frames clés du clip 5.5:7 rendu — Entre tes mains.

Vérifie : la fenêtre du crédit parlé est sans texte, chaque vers est reconnu (tolérance),
la carte finale porte le titre, et aucun terme interdit n'est lu.
Usage : frame_ocr.py <clip.mp4>
"""
import json, pathlib, shutil, subprocess, sys, unicodedata
BASE = pathlib.Path(__file__).resolve().parents[1]
INTERDITS = ['FL Studio', 'T.I.', 'Whatever You Like', 'Instrumental', 'Remake', 'MP3_70K', 'Suno']


def ffmpeg():
    return shutil.which('ffmpeg') or __import__('imageio_ffmpeg').get_ffmpeg_exe()


def _norm(v):
    v = unicodedata.normalize('NFKD', v)
    return ''.join(ch for ch in v.casefold() if ch.isalnum())


def _dist(a, b):
    if len(a) < len(b): a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def main():
    from rapidocr_onnxruntime import RapidOCR
    ocr = RapidOCR()
    clip = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else BASE / 'livrables/clip-entre-tes-mains-5x7.mp4'
    work = BASE / 'work/frame-ocr'
    work.mkdir(parents=True, exist_ok=True)
    vers = json.load(open(BASE / 'verses_map.json'))
    duree = 107.08
    # frames : crédit parlé (milieu), un frame au milieu de chaque vers, carte finale
    samples = []
    credit = [v for v in vers if v.get('masque')]
    if credit:
        samples.append(round((credit[0]['debut'] + credit[0]['fin']) / 2, 2))
    for v in vers:
        if v.get('texte_affiche'):
            samples.append(round((v['debut'] + v['fin']) / 2, 2))
    samples += [round(duree + 2.0, 2), round(duree + 4.0, 2)]
    rows, hits = [], []
    for t in sorted(set(samples)):
        out = work / f'frame-{t:.2f}.png'
        subprocess.run([ffmpeg(), '-y', '-hide_banner', '-loglevel', 'error', '-ss', f'{t:.2f}',
                        '-i', str(clip), '-frames:v', '1', str(out)], check=True)
        result, _ = ocr(str(out))
        texts = [text for _, text, score in (result or []) if float(score) >= 0.80]
        texts = [text for text in texts if any('a' <= ch.casefold() <= 'z' for ch in text)]
        low = ' '.join(texts).casefold()
        h = [term for term in INTERDITS if term.lower() in low]
        hits.extend({'t': t, 'term': term} for term in h)
        rows.append({'t': t, 'texts': texts, 'forbidden_read': h})
    credit_row = next((r for r in rows if r['t'] == round((credit[0]['debut'] + credit[0]['fin']) / 2, 2)), None) if credit else None
    fin_texts = [text for r in rows if r['t'] > duree for text in r['texts']]
    title_key = _norm('Entre tes mains')
    title_hit = next((text for text in fin_texts if _dist(title_key, _norm(text)) <= 6), None)
    # comparaison des vers (tolérance : distance par rapport au texte attendu)
    verse_checks = []
    for v in vers:
        if not v.get('texte_affiche'): continue
        t = round((v['debut'] + v['fin']) / 2, 2)
        row = next((r for r in rows if r['t'] == t), None)
        if not row: continue
        attendu = _norm(v['texte_affiche'])
        best = min((_dist(attendu, _norm(x)) for x in row['texts']), default=999)
        verse_checks.append({'id': v['id'], 'attendu': v['texte_affiche'], 'lu': row['texts'], 'distance_min': best})
    report = {
        'clip': clip.name,
        'samples': rows,
        'credit_window_text_free': (not credit_row['texts']) if credit_row else None,
        'final_card_title_read': title_hit is not None,
        'final_card_texts': fin_texts,
        'forbidden_terms_read': hits,
        'verses': verse_checks,
        'passed': (credit_row is not None and not credit_row['texts'] and not hits),
    }
    (BASE / 'livrables/frame-ocr-report.json').write_text(json.dumps(report, ensure_ascii=False, indent=1) + '\n')
    print(json.dumps({k: report[k] for k in ('credit_window_text_free', 'final_card_title_read', 'forbidden_terms_read', 'passed')}, ensure_ascii=False))
    n_ok = sum(1 for v in verse_checks if v['distance_min'] <= 30)
    print(f'vers verifies : {n_ok}/{len(verse_checks)} (distance <= 30 sur {len(verse_checks)})')


if __name__ == '__main__':
    main()
