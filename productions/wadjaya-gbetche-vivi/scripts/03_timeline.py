#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03_timeline.py — construit la timeline complète : vers, images, fenêtres de mouvement.

Sortie : timeline.json
  - pour chaque vers : i, debut, fin, texte, scene, fenetre (glissement), encre (remplie au rendu)
  - pour chaque plan (scene + bornes) : trajectoire de fenêtre (4 trajectoires douces)
  - intro 0 → premier vers, carte finale 161,843 → 166,843
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROD, dump_json

DUREE_MASTER = 161.843
DUREE_CARTE = 5.0
DUREE_CLIP = round(DUREE_MASTER + DUREE_CARTE, 3)   # 166,843 s
FPS = 30

# --- 20 images : ordre de passage pensé pour que le montage raconte quelque chose
ORDRE = [
    "ancre-01", "scene-02", "scene-16", "scene-04", "scene-05",
    "scene-11", "scene-08", "scene-17", "scene-09", "scene-10",
    "scene-12", "scene-06", "scene-07", "scene-13", "scene-14",
    "scene-19", "scene-18", "scene-03", "scene-08", "scene-15",
    "scene-20",
]

TRAJECTOIRES = ["x_gauche_droite", "x_droite_gauche", "diag_montant", "diag_descendant"]


def construire() -> dict:
    lrc = json.load(open(PROD / "audio" / "lrc-avec-rms.json"))
    n = len(lrc)
    vers = []
    for i, row in enumerate(lrc):
        fin = lrc[i + 1]["t"] if i + 1 < n else DUREE_MASTER
        scene = ORDRE[i % len(ORDRE)]
        vers.append({
            "i": i, "debut": row["t"], "fin": round(fin, 3),
            "texte": row["txt"].replace("cSur", "cœur"),
            "rms": row["rms_plein_vers"], "scene": scene,
            "statut_calage": "provisoire",
        })

    # --- plans : un plan = intervalle de temps pendant lequel une image reste à l'écran.
    # On ne change PAS d'image au milieu d'un vers : les bornes de plans sont des bornes de vers.
    plans = [{"scene": "ancre-01", "debut": 0.0, "fin": vers[0]["debut"], "type": "intro"}]
    for i, v in enumerate(vers):
        # nouvelle image = nouveau plan, y compris si la même image revient plus tard
        if plans[-1]["scene"] == v["scene"] and plans[-1]["type"] == "plan":
            plans[-1]["fin"] = v["fin"]
        else:
            plans.append({"scene": v["scene"], "debut": v["debut"], "fin": v["fin"], "type": "plan"})
    plans.append({"scene": "scene-20", "debut": DUREE_MASTER, "fin": DUREE_CLIP, "type": "carte_finale"})

    # trajectoires : on alterne les quatre, une par plan
    for k, p in enumerate(plans):
        p["trajectoire"] = TRAJECTOIRES[k % len(TRAJECTOIRES)]
        p["duree"] = round(p["fin"] - p["debut"], 3)

    return {
        "duree_master": DUREE_MASTER, "duree_carte": DUREE_CARTE, "duree_clip": DUREE_CLIP,
        "fps": FPS, "images_total": len(set(v["scene"] for v in vers)),
        "vers": vers, "plans": plans,
    }


if __name__ == "__main__":
    t = construire()
    dump_json(PROD / "timeline.json", t)
    print(f"clip {t['duree_clip']} s | {len(t['vers'])} vers | {len(t['plans'])} plans | "
          f"{t['images_total']} images distinctes")
    for p in t["plans"][:6] + t["plans"][-2:]:
        print(f"  {p['debut']:7.2f} → {p['fin']:7.2f}  {p['scene']:14s} {p['trajectoire']}")
