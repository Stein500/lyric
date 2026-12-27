#!/usr/bin/env python3
"""Relie les boîtes visages de chaque scène normalisée (1540 x 1960) par détection automatique
(OpenCV haarcascade frontal + profil). Sortie : visages.json (fractions de l'image 5.5:7).
Usage : relever_visages.py [salve-a|salve-b|tout]
"""
import glob, json, pathlib, sys
import cv2
import numpy as np

BASE = pathlib.Path(__file__).resolve().parents[1]
SRC_W, SRC_H = 1540, 1960
HC = cv2.data.haarcascades
casc = [cv2.CascadeClassifier(HC + f) for f in
        ('haarcascade_frontalface_default.xml', 'haarcascade_profileface.xml')]


def detecter(im):
    gris = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
    gris = cv2.equalizeHist(gris)
    boites = []
    for img in (im, cv2.flip(im, 1)):                                    # profil droit : image miroir
        g = cv2.equalizeHist(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY))
        for c in casc:
            for scale in (1.1, 1.25):
                d = c.detectMultiScale(g, scaleFactor=scale, minSize=(int(SRC_W * .07), int(SRC_H * .07)),
                                       flags=cv2.CASCADE_SCALE_IMAGE)
                for x, y, w, h in d:
                    boites.append((x, y, x + w, y + h))
    # filtrage des faux positifs : une tête ne couvre pas la moitié de l'image
    boites = [b for b in boites if 0.08 < (b[3] - b[1]) / SRC_H < 0.5 and 0.06 < (b[2] - b[0]) / SRC_W < 0.8]
    if not boites:
        return []
    return [max(boites, key=lambda b: b[3] - b[1])]                       # le visage principal (le plus grand)


def main():
    salve = sys.argv[1] if len(sys.argv) > 1 else 'tout'
    files = sorted(glob.glob(str(BASE / 'scenes' / salve / 'scene-*.jpg'))) if salve != 'tout' \
        else sorted(glob.glob(str(BASE / 'scenes' / '*' / 'scene-*.jpg')))
    vis = {}
    for f in files:
        im = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2RGB)
        b = detecter(im)
        if b:
            x0 = min(x[0] for x in b); y0 = min(x[1] for x in b)
            x1 = max(x[2] for x in b); y1 = max(x[3] for x in b)
            # mariage des détections frontales + profils : boîte englobante
            vis[pathlib.Path(f).name[6:8]] = [[round(x0 / SRC_W, 4), round(y0 / SRC_H, 4),
                                               round(x1 / SRC_W, 4), round(y1 / SRC_H, 4)]]
        else:
            vis[pathlib.Path(f).name[6:8]] = []
    # conservation des clés déjà présentes (visages est un JSON fusionné)
    ancien = {}
    p = BASE / 'visages.json'
    if p.exists():
        ancien = json.load(open(p))
        ancien.pop('_aide', None)
    for k, v in vis.items():
        ancien[k] = v
    ancien['_aide'] = 'Boîtes visages par détection automatique (frontal+profil), fractions 5.5:7. Vérifier sur frames.'
    json.dump(ancien, open(p, 'w'), ensure_ascii=False, indent=1)
    for k in sorted(vis):
        print(k, vis[k] or 'aucun visage détecté')


if __name__ == '__main__':
    main()
