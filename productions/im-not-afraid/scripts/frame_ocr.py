#!/usr/bin/env python3
"""Relit le clip rendu : frame_ocr.py <clip.mp4>  -> livrables/frame-ocr-<clip>.json ; code 1 si échec.

1. chaque vers : image prise pendant le vers, lue par OCR, comparée au texte et à la traduction attendus ;
2. chaque fenêtre de crédit parlé (et l'intro) : une image toutes les 0,4 s, comparée au décor seul ; rien ne doit s'y
   ajouter. Test à l'envers : la même mesure doit réagir sur des images qui portent un texte ;
3. aucun terme interdit lu, sur aucune image. Les termes viennent des sources, ils ne sont jamais écrits ici."""
import json, subprocess, sys, unicodedata
from pathlib import Path
import cv2, numpy as np
from moteur import BASE, FF, FORMATS, FPS, Film
from scan_deliverables import source_terms
from rapidocr_onnxruntime import RapidOCR

SEUIL = .80   # part minimale des lettres attendues retrouvées dans l'ordre


def norme(s): return ''.join(c for c in unicodedata.normalize('NFKD', s.replace('œ', 'oe')).casefold() if c.isalnum() and c.isascii())


def ressemblance(attendu, lu):
    a, b = norme(attendu), norme(lu)
    if not a or not b: return 0.
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return max(0., 1 - p[-1] / max(len(a), len(b)))


def main():
    clip = BASE / 'livrables' / sys.argv[1]; fmt = '9x16' if '9x16' in clip.name else '4x5'; F = FORMATS[fmt]; W, H = F['W'], F['H']
    V = json.load(open(BASE / 'verses_map.json')); ocr = RapidOCR(); termes = [t.casefold() for t in source_terms()]; interdits = []

    def image(t):
        r = subprocess.run([FF, '-v', 'error', '-ss', f'{t:.3f}', '-i', str(clip), '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
        return np.frombuffer(r, np.uint8).reshape(H, W, 3)

    def lire(im):
        """Lecture ligne par ligne, puis de gauche à droite (les lettres dansent : la hauteur seule mélange les mots)."""
        res, _ = ocr(im[..., ::-1].copy()); m = []
        for boite, texte, score in res or []:
            ys = [p[1] for p in boite]; m.append(dict(x=min(p[0] for p in boite), y=sum(ys) / 4, h=max(ys) - min(ys), t=texte))
        if any(k in ' '.join(o['t'] for o in m).casefold() for k in termes): interdits.append(True)
        lignes = []
        for o in sorted(m, key=lambda o: o['y']):
            if lignes and abs(o['y'] - np.mean([q['y'] for q in lignes[-1]])) < .5 * max(o['h'], lignes[-1][0]['h']): lignes[-1].append(o)
            else: lignes.append([o])
        return ' '.join(o['t'] for l in lignes for o in sorted(l, key=lambda o: o['x']))

    film = Film(fmt); zones = {x['v']['id']: x for x in film.textes}
    vers = []
    for v in V:
        if not v['texte_affiche']: continue
        x = zones[v['id']]; h = x['bl'].hauteur / 2; y0, y1 = int(max(0, x['cy'] - h - 20)), int(min(H, x['cy'] + h + x['defil'] + 20))
        attendu = v['texte_affiche'] + ' ' + (v.get('traduction') or ''); best = (0., '')
        for u in (.5, .65, .35):                                   # un pétale peut gêner une image : trois essais au plus
            im = image(v['debut'] + u * (v['fin'] - v['debut'])); hors = im.copy(); hors[:y0] = hors[y1:] = 128; hors[:, :110] = hors[:, 970:] = 128
            for q in (hors, cv2.copyMakeBorder(im[y0:y1, 110:970], 140, 140, 140, 140, cv2.BORDER_REPLICATE)):   # deux cadrages
                lu = lire(q); best = max(best, (ressemblance(attendu, lu), lu))
            if best[0] >= .95: break
        vers.append(dict(id=v['id'], attendu=attendu.strip(), lu=best[1], ressemblance=round(best[0], 3), ok=best[0] >= SEUIL))

    # passages muets : l'image du clip doit être celle du décor seul, au bruit de compression près
    film.textes, film.cartes, film.stickers = [], [], []
    doux = lambda a: cv2.GaussianBlur(a.astype(np.float32), (0, 0), 3)

    def ajout(t):
        """Part de l'image (hors médaille), en %, qui s'écarte de plus de 40 niveaux du décor seul."""
        i = int(t * FPS); e = np.abs(doux(image((i - .5) / FPS)) - doux(film.image(i))).max(2)
        cx, cy = F['med']; R = F['R'] + 45; e[cy - R:cy + R, max(0, cx - R):cx + R] = 0
        return round(100 * float((e > 40).mean()), 3)
    fen = [(v['debut'], v['fin'], v['id']) for v in V if v.get('masque')]
    if V[0].get('masque'): fen.insert(0, (0., V[0]['debut'], 'intro'))
    muettes = [dict(fenetre=nom, t=round(float(t), 2), ajout_pct=ajout(float(t))) for a, b, nom in fen for t in np.arange(a + .05, b - .12, .4)]
    parasites = [m for m in muettes if m['ajout_pct'] > .05]
    envers = [dict(t=t, ajout_pct=ajout(t)) for t in (9., 38.5, 100.5, 177.)]      # avec un texte à l'écran, la mesure doit réagir
    r = dict(clip=clip.name, seuil=SEUIL, vers_lus=len(vers), vers_ok=sum(v['ok'] for v in vers), a_relire=[v for v in vers if not v['ok']],
             images_muettes_controlees=len(muettes), images_muettes_avec_texte=parasites,
             ajout_max_muet_pct=max(m['ajout_pct'] for m in muettes), test_a_l_envers_images_avec_texte=envers, termes_interdits_lus=len(interdits))
    r['passed'] = r['vers_ok'] == len(vers) == 52 and not parasites and not interdits and all(e['ajout_pct'] > 1 for e in envers)
    print(json.dumps(r, ensure_ascii=False, indent=1)); r['vers'] = vers; r['fenetres_muettes'] = muettes
    (BASE / f'livrables/frame-ocr-{clip.stem}.json').write_text(json.dumps(r, ensure_ascii=False, indent=1) + '\n'); sys.exit(0 if r['passed'] else 1)


if __name__ == '__main__': main()
