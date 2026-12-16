#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Contrôles réels des livrables — §11 + vérification du « souffle lumineux ».

Étiquettes strictes : « conforme » / « défaut » / « non mesuré ».
Écrit rapports/controles.json + rapports/CONTROLES.md + planches de frames.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LIVRABLES = os.path.join(ROOT, "livrables")
RAPPORTS = os.path.join(ROOT, "rapports")
TEXTES = os.path.join(ROOT, "textes", "verses.json")

import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()

BAND_TOP, BAND_BOT = 330, 1420   # zone des blocs ×3 (salve C)
SAFE_TOP, SAFE_BOT = 144, 1574
TEXT_MAX_W = 740   # limite v7.7 stricte (cible moteur 720)


def run(args):
    p = subprocess.run([FF, "-hide_banner", *args], capture_output=True, text=True)
    return p.stderr + "\n" + p.stdout


def infos(path):
    err = run(["-i", path])
    d = {}
    m = re.search(r"Duration: (\d+):(\d+):([\d.]+)", err)
    if m:
        d["duree_s"] = round(int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3)), 3)
    m = re.search(r"Video:.*?(\d{2,4})x(\d{2,4})", err)
    if m:
        d["dims"] = [int(m.group(1)), int(m.group(2))]
    m = re.search(r"(\d+) fps", err)
    if m:
        d["fps"] = int(m.group(1))
    d["h264"] = "h264" in err
    d["yuv420p"] = "yuv420p" in err
    d["bt709"] = "bt709" in err
    d["aac"] = "aac" in err
    # faststart : moov avant mdat dans les premiers octets
    with open(path, "rb") as f:
        head = f.read(2_000_000)
    mo, md = head.find(b"moov"), head.find(b"mdat")
    d["faststart"] = bool(mo != -1 and md != -1 and mo < md)
    return d


def frame_count(path):
    err = run(["-i", path, "-map", "0:v", "-c", "copy", "-f", "null", "-"])
    m = re.search(r"frame=\s*(\d+)", err)
    return int(m.group(1)) if m else None


def passes(path):
    out = {}
    e1 = run(["-i", path, "-vf", "blackdetect=d=0.05:pix_th=0.10,freezedetect=n=-60dB:d=2",
              "-an", "-f", "null", "-"])
    e2 = run(["-i", path, "-vf", "blackdetect=d=0.05:pix_th=0.98,freezedetect=n=-70dB:d=2",
              "-an", "-f", "null", "-"])
    out["black_0.10"] = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e1)
    out["black_0.98"] = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e2)
    out["freeze_defaut"] = re.findall(r"freeze_start:([\d.]+) freeze_end:([\d.]+)", e1)
    out["freeze_-70dB"] = re.findall(r"freeze_start:([\d.]+) freeze_end:([\d.]+)", e2)
    return out


def ebur(path):
    err = run(["-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    out = {}
    m = re.search(r"Integrated loudness:\s*\n\s*I:\s*(-?[\d.]+) LUFS", err)
    if m:
        out["lufs_integre"] = float(m.group(1))
    m = re.search(r"Loudness range:\s*\n\s*LRA:\s*(-?[\d.]+) LU", err)
    if m:
        out["lra"] = float(m.group(1))
    m = re.search(r"True peak:\s*\n\s*Peak:\s*(-?[\d.]+) dBFS", err)
    if m:
        out["crete_vraie_dbfs"] = float(m.group(1))
    return out


def extraire_frame(path, t, dst):
    subprocess.run([FF, "-y", "-hide_banner", "-loglevel", "error",
                    "-ss", f"{t:.3f}", "-i", path, "-frames:v", "1", dst], check=True)
    return dst


def planche(vid, clip, verses, dst):
    """Planche orthographique : bande de texte recadrée, 3 colonnes."""
    thumbs = []
    for d in verses:
        t = (d["window"][0] + d["window"][1]) / 2
        tmp = os.path.join(RAPPORTS, f"_p_{vid}_{d['i']}.png")
        extraire_frame(clip, t, tmp)
        im = Image.open(tmp).convert("RGB")
        crop = im.crop((0, 300, 1080, 1440)).resize((486, 513), Image.LANCZOS)
        thumbs.append(crop)
        os.remove(tmp)
    cols = 3
    rows = (len(thumbs) + cols - 1) // cols
    grid = Image.new("RGB", (cols * 486, rows * 513), (10, 8, 6))
    for k, th in enumerate(thumbs):
        grid.paste(th, ((k % cols) * 486, (k // cols) * 513))
    grid.save(dst, quality=88)
    return dst


def souffle(vid, clip, verses):
    """Comptage d'étincelles dorées : fenêtre de dispersal vs témoin (§ INNOVATION)."""
    res = []
    for d in verses:
        if d["i"] not in (2, 7, 10):
            continue
        fin = d["window"][1]
        mid = (d["window"][0] + fin) / 2
        f_disp = os.path.join(RAPPORTS, f"_s_{vid}_{d['i']}_disp.png")
        f_tem = os.path.join(RAPPORTS, f"_s_{vid}_{d['i']}_tem.png")
        extraire_frame(clip, fin + 0.35, f_disp)
        extraire_frame(clip, mid, f_tem)
        comptages = {}
        top = max(150, int(d["y0"]) - 260)
        bot = max(top + 40, int(d["y0"]) - 20)
        for tag, p in (("dispersal", f_disp), ("temoin", f_tem)):
            a = np.asarray(Image.open(p).convert("RGB"))[top:bot, :, :]
            gold = ((a[:, :, 0] > 190) & (a[:, :, 1] > 150) & (a[:, :, 2] < 160)
                    & ((a[:, :, 0].astype(int) - a[:, :, 2]) > 60))
            comptages[tag] = int(gold.sum())
            os.remove(p)
        res.append({"video": vid, "vers": d["i"], "texte": d["texte"],
                    "pixels_dores_hors_bande": comptages})
    return res


def main():
    rap = {"fichiers": {}, "orthographe": [], "zones": [], "souffle": [],
           "etiquettes": []}
    md = ["# CONTROLES — Fêtes 2027 (§11)\n"]

    # ---- fichiers vidéo
    attendus = {
        "clip-01-voeux-dsky-wtbw.mp4": (90.0, 2700),
        "clip-02-encouragement-dsky-wtbw.mp4": (90.0, 2700),
        "clip-03-priere-dsky-wtbw.mp4": (90.0, 2700),
        "status-01-voeux-dsky-wtbw.mp4": (30.0, 900),
        "status-02-encouragement-dsky-wtbw.mp4": (30.0, 900),
        "status-03-priere-dsky-wtbw.mp4": (30.0, 900),
        "teaser-fetes-2027-dsky-wtbw.mp4": (10.0, 300),
    }
    for fn, (dur_att, fr_att) in attendus.items():
        path = os.path.join(LIVRABLES, fn)
        if not os.path.exists(path):
            rap["fichiers"][fn] = {"statut": "non mesuré", "raison": "fichier absent"}
            md.append(f"- `{fn}` : **non mesuré** (fichier absent)")
            continue
        d = infos(path)
        d["frames"] = frame_count(path)
        d["duree_attendue"] = dur_att
        d["frames_attendues"] = fr_att
        ok_d = abs(d.get("duree_s", 0) - dur_att) <= 0.05
        ok_f = d["frames"] == fr_att
        d["statut"] = "conforme" if (ok_d and ok_f and d["faststart"] and d["h264"]
                                     and d["yuv420p"] and d.get("dims") == [1080, 1920]
                                     and d.get("fps") == 30) else "défaut"
        rap["fichiers"][fn] = d
        md.append(f"- `{fn}` : **{d['statut']}** — {d.get('duree_s')} s / "
                  f"{d['frames']} frames (attendu {dur_att} s / {fr_att}) · "
                  f"{d.get('dims')} @{d.get('fps')} · faststart={d['faststart']} · "
                  f"h264={d['h264']} · yuv420p={d['yuv420p']} · bt709={d['bt709']}")
        if fn.startswith("clip-") or fn.startswith("teaser"):
            d["detect"] = passes(path)
            d["audio"] = ebur(path)
            md.append(f"  - noir 0.10/0.98 : {d['detect']['black_0.10']} / "
                      f"{d['detect']['black_0.98']}")
            md.append(f"  - gel défaut / -70dB : {d['detect']['freeze_defaut']} / "
                      f"{d['detect']['freeze_-70dB']}")
            md.append(f"  - audio : {d['audio']}")

    # ---- orthographe + zones sûres depuis les dumps moteur
    with open(TEXTES, encoding="utf-8") as f:
        textes = json.load(f)
    par_id = {v["id"]: v for v in textes["videos"]}
    for vid in ("v1", "v2", "v3"):
        p = os.path.join(RAPPORTS, f"render-{vid}.json")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            r = json.load(f)
        orig = par_id[vid]["verses"]
        for d in r["verses"]:
            meme = d["texte"] == orig[d["i"]]
            rap["orthographe"].append({"video": vid, "i": d["i"],
                                       "texte": d["texte"], "identique_source": meme})
            # dérivés exacts du rendu : x0 = (1080-w)/2 ; y0 = 875 - h/2
            # (w/h stockés dans le dump depuis la salve C)
            w = d.get("w") or (1080 - 2 * d["x0"])
            h = d.get("h") or 2 * (875 - d["y0"])
            x1 = d["x0"] + w
            y1 = d["y0"] + h
            z = {"video": vid, "i": d["i"], "w": w, "h": h,
                 "x": [d["x0"], x1], "y": [d["y0"], y1],
                 "largeur_ok": w <= TEXT_MAX_W,
                 "zone_ok": (y1 <= 1426 and d["y0"] >= 324 and x1 <= 910)}
            rap["zones"].append(z)
        # planche orthographique
        clip = os.path.join(LIVRABLES,
                            [k for k in attendus if k.startswith(f"clip-0{vid[1]}")][0])
        if os.path.exists(clip):
            planche(vid, clip, r["verses"],
                    os.path.join(RAPPORTS, f"planche-{vid}.jpg"))
            rap["souffle"] += souffle(vid, clip, r["verses"])

    # ---- orthographe synthèse
    ok = all(o["identique_source"] for o in rap["orthographe"])
    md.append("\n## Orthographe\n")
    md.append(f"- {len(rap['orthographe'])} vers comparés source↔rendu : "
              f"**{'conforme' if ok else 'défaut'}** (identité stricte)")
    md.append("- planches : `rapports/planche-v1.jpg`, `planche-v2.jpg`, "
              "`planche-v3.jpg` (lecture 1:1 des bandes de texte)")
    md.append("\n## Zones sûres et largeurs\n")
    bad = [z for z in rap["zones"] if not (z["largeur_ok"] and z["zone_ok"])]
    md.append(f"- {len(rap['zones'])} vers : "
              f"**{'conforme' if not bad else 'défaut'}** "
              f"(largeur max {max((z['w'] for z in rap['zones']), default=0)} px / 740 ; "
              f"bloc y {BAND_TOP}→{BAND_BOT} (salve C « écrits ×3 » ; badge et "
              f"filet dégagés)")
    md.append("\n## Souffle lumineux (innovation)\n")
    for s in rap["souffle"]:
        md.append(f"- {s['video'] if 'video' in s else ''} vers {s['vers']} « {s['texte']} » : "
                  f"{s['pixels_dores_hors_bande']}")
    md.append("\n## Audio (mesuré sur les clips)\n")
    md.append("- voir § Audio ci-dessus (LUFS / LRA / crête vraie par fichier)")
    md.append("\n## Non mesuré\n")
    md.append("- audio NON écouté (pas d'écoute humaine possible)")
    md.append("- gel : freezedetect peut signaler la carte finale lente (faux positif "
              "possible) — différences inter-frames non calculées pour l'instant : "
              "déclaré **non mesuré** sur ce point")

    with open(os.path.join(RAPPORTS, "controles.json"), "w", encoding="utf-8") as f:
        json.dump(rap, f, ensure_ascii=False, indent=1)
    with open(os.path.join(RAPPORTS, "CONTROLES.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md) + "\n")
    print("\n".join(md[:40]))
    print("rapports -> rapports/controles.json + rapports/CONTROLES.md")


if __name__ == "__main__":
    main()
