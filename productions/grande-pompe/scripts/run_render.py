#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pilote de rendu — Grande Pompe (DSKY).
Sous-commandes : gates | plate <t> <out> | clip | teaser | limit <n>
Mesure la durée décodée du maître à chaque run (jamais supposée).
"""
import glob, json, os, subprocess, sys, time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imageio_ffmpeg
from PIL import Image

from render import (Engine, W, H, FPS, ROOT, SONG_END, REFRAIN_ENTRY,
                    INKS, HALOS, contrast, MAX_W)

FF = imageio_ffmpeg.get_ffmpeg_exe()
WORK = os.path.join(ROOT, "work")
REPORTS = os.path.join(ROOT, "reports")
LIV = os.path.join(ROOT, "livrables")
os.makedirs(LIV, exist_ok=True)
os.makedirs(WORK, exist_ok=True)
os.makedirs(REPORTS, exist_ok=True)


def master():
    hits = [p for p in glob.glob(os.path.join(ROOT, "..", "..", "Grande Pompe*"))
            if p.lower().endswith((".ogg", ".mp3", ".m4a"))]
    if len(hits) != 1:
        raise SystemExit("motif maître ambigu: %r" % hits)
    return hits[0]


def duree_mesuree():
    """Durée décodée mesurée (ffmpeg -f null), jamais supposée."""
    cache = os.path.join(WORK, "duree.json")
    r = subprocess.run([FF, "-hide_banner", "-i", master(), "-f", "null", "-"],
                       capture_output=True, text=True)
    d = None
    for line in r.stderr.splitlines():
        if "time=" in line:
            ts = line.split("time=")[-1].split(" ")[0]
            try:
                h, m, s = ts.split(":")
                d = int(h) * 3600 + int(m) * 60 + float(s)
            except Exception:
                pass
    if d is None:
        raise SystemExit("durée introuvable")
    json.dump({"duree_decodee_s": round(d, 3)}, open(cache, "w"))
    return d


def encode_cmd(out, nframes, audio=None, extra=None):
    dur = nframes / FPS
    cmd = [FF, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
           "-r", str(FPS), "-i", "-"]
    if audio:
        cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-af", "apad",
                "-c:a", "aac", "-b:a", "192k"]
    else:
        cmd += ["-an"]
    # aucun crédit technique : métadonnées d'entrée zappées, pas de tag encoder
    cmd += ["-map_metadata", "-1", "-fflags", "+bitexact", "-flags", "+bitexact",
            "-metadata", "encoder=", "-metadata:s:v", "encoder=",
            "-metadata:s:a", "encoder=",
            "-t", "%.4f" % dur, "-c:v", "libx264", "-preset", "medium", "-crf", "23",
            "-pix_fmt", "yuv420p", "-profile:v", "high",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
            "-movflags", "+faststart"]
    if extra:
        cmd += extra
    cmd += [out]
    return cmd


def render(out, t0, nframes, audio=None, label="clip", extra=None):
    eng = Engine()
    report = []
    seen = set()
    cmd = encode_cmd(out, nframes, audio, extra)
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    t_start = time.time()
    for j in range(nframes):
        t = t0 + j / FPS
        img = eng.frame(t, report=report)
        p.stdin.write(img.tobytes())
        if j % 400 == 0:
            el = time.time() - t_start
            print("[%s] %d/%d  t=%.1fs  écoulé %.0fs" % (label, j, nframes, t, el), flush=True)
    p.stdin.close()
    rc = p.wait()
    if rc != 0:
        print(p.stderr.read().decode()[-2000:], file=sys.stderr)
        raise SystemExit("ffmpeg a échoué (%d)" % rc)
    # rapport de contraste (un enregistrement par vers, première décision)
    uniq = {}
    for r in report:
        uniq[r["i"]] = r
    path = os.path.join(REPORTS, "contraste_par_vers.json")
    json.dump(sorted(uniq.values(), key=lambda r: r["i"]), open(path, "w"),
              ensure_ascii=False, indent=1)
    print("[%s] OK %s — %d frames, %.1fs" % (label, out, nframes, time.time() - t_start))
    return eng


def cmd_gates():
    """§7.0 : largeur, collision, encre (3 frames témoins)."""
    eng = Engine()
    rows, ko = [], 0
    for v in eng.verses:
        if v["texte_affiche"] is None:
            continue
        size = eng.fit(v["i"])
        lay = eng.layout(v["i"], size)
        if lay is None:
            rows.append({"i": v["i"], "erreur": "impossible à disposer en 2 lignes"})
            ko += 1
            continue
        ok = lay["width"] <= MAX_W and lay["overlaps"] == 0
        if not ok:
            ko += 1
        rows.append({"i": v["i"], "taille": size, "largeur": lay["width"],
                     "lignes": lay["nlines"], "chevauchements": lay["overlaps"],
                     "conforme": ok})
    # 3 frames témoins : fond sombre, fond clair, fond à cheval
    plates = []
    for t, nom in ((16.0, "sombre"), (43.0, "clair"), (79.0, "cheval")):
        rep = []
        img = eng.frame(t, report=rep)
        path = os.path.join(WORK, "plate-%s.png" % nom)
        img.save(path)
        plates.append({"t": t, "nom": nom, "fichier": os.path.basename(path),
                       "encres": sorted({r["encre"] for r in rep}),
                       "lignes_mesurees": [r["i"] for r in rep]})
    inks = set()
    for p in plates:
        inks.update(p["encres"])
    # largeur max globale
    widths = [r.get("largeur", 0) for r in rows]
    out = {"vers_total": len(rows), "non_conformes": ko,
           "largeur_max_mesuree": max(widths) if widths else 0,
           "seuille_largeur": MAX_W, "encres_distinctes": sorted(inks),
           "vers": rows, "plates": plates}
    json.dump(out, open(os.path.join(REPORTS, "gates.json"), "w"),
              ensure_ascii=False, indent=1)
    print("gates : %d vers, %d non-conforme(s), largeur max = %d px, encres = %s"
          % (len(rows), ko, out["largeur_max_mesuree"], sorted(inks)))
    if ko or out["largeur_max_mesuree"] > MAX_W:
        raise SystemExit(1)


def cmd_plate(t, out):
    eng = Engine()
    rep = []
    eng.frame(float(t), report=rep).save(out)
    print("plate t=%s -> %s (%d vers mesurés)" % (t, out, len(rep)))


def cmd_clip(limit=0):
    d = duree_mesuree()
    n = int(round((d + 5.0) * FPS))
    if limit:
        n = min(n, limit)
    out = os.path.join(LIV, "clip-grande-pompe.mp4")
    render(out, 0.0, n, audio=master(), label="clip")
    json.dump({"duree_decodee_s": round(d, 3), "frames": n,
               "duree_video_s": round(n / FPS, 4),
               "carte_finale_s": round(n / FPS - d, 3)},
              open(os.path.join(WORK, "clip_infos.json"), "w"))


def cmd_teaser(limit=0):
    t0, t1 = 42.44, 52.44
    n = int(round((t1 - t0) * FPS))   # 300 frames = 10,00 s exactes
    if limit:
        n = min(n, limit)
    audio = os.path.join(WORK, "teaser-audio.m4a")
    subprocess.run([FF, "-y", "-hide_banner", "-i", master(),
                    "-ss", "%.2f" % t0, "-t", "%.2f" % (n / FPS),
                    "-c:a", "aac", "-b:a", "192k", audio], check=True,
                   capture_output=True)
    out = os.path.join(LIV, "teaser-grande-pompe.mp4")
    render(out, t0, n, audio=audio, label="teaser")
    json.dump({"debut_source": t0, "fin_source": round(t0 + n / FPS, 4),
               "frames": n}, open(os.path.join(WORK, "teaser_infos.json"), "w"))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        raise SystemExit("usage: run_render.py gates|plate|clip|teaser|limit")
    if a[0] == "gates":
        cmd_gates()
    elif a[0] == "plate":
        cmd_plate(a[1], a[2])
    elif a[0] == "clip":
        cmd_clip(int(a[1]) if len(a) > 1 else 0)
    elif a[0] == "teaser":
        cmd_teaser(int(a[1]) if len(a) > 1 else 0)
    else:
        raise SystemExit("commande inconnue")
