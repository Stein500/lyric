#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Vérification de l'INNOVATION (étincelles d'or) par différence de rendu.
Mêmes frames, étincelles ON puis OFF : les pixels dorés comptés sont donc
strictement ceux des étincelles (aucun faux positif de ciel d'aube).
Seuille annoncée AVANT validation : facteur >= 5 entre entrée de refrain et couplet.
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image

import render as R

ROOT = R.ROOT
REPORTS = os.path.join(ROOT, "reports")
WORK = os.path.join(ROOT, "work")


def gold_count(img):
    a = np.asarray(img.convert("RGB"), dtype=np.int16)
    bande = a[:620]                       # bande haute, hors zone de paroles
    r, g, b = bande[..., 0], bande[..., 1], bande[..., 2]
    mask = (r > 190) & (g > 140) & (g < 215) & (b < 110)
    return int(mask.sum())


def render_frame(t, sparks_on):
    eng = R.Engine()
    if not sparks_on:
        eng.draw_sparks = lambda im, tt: None
    img = eng.frame(t)
    return img


def main():
    os.makedirs(WORK, exist_ok=True)
    cas = {"refrain": 43.0, "couplet": 15.49}
    res = {"methode": "différence de rendu ON/OFF sur mêmes frames, bande y<620",
           "seuil_annonce": 5, "mesures": {}}
    for nom, t in cas.items():
        on = render_frame(t, True)
        off = render_frame(t, False)
        c_on, c_off = gold_count(on), gold_count(off)
        net = max(0, c_on - c_off)
        res["mesures"][nom] = {"t": t, "or_on": c_on, "or_off": c_off,
                               "or_net_etincelles": net}
        on.save(os.path.join(WORK, "innov-%s-on.png" % nom))
        off.save(os.path.join(WORK, "innov-%s-off.png" % nom))
    net_r = res["mesures"]["refrain"]["or_net_etincelles"]
    net_c = res["mesures"]["couplet"]["or_net_etincelles"]
    ratio = round(net_r / net_c, 2) if net_c > 0 else float("inf")
    res["facteur_refrain_sur_couplet"] = ratio
    res["validation"] = "validée" if ratio >= 5 else "NON VALIDÉ"
    json.dump(res, open(os.path.join(REPORTS, "rapport_innovation.json"), "w"),
              ensure_ascii=False, indent=1)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    if res["validation"] != "validée":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
