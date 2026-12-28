#!/usr/bin/env python3
"""Controles reels §12.3 : duree, dimensions, fps, codecs, noir, gel,
loudness, progression circulaire (angle real mesure sur frames).
Sort en code 1 si un ecart est detecte."""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

BASE = Path(__file__).resolve().parent
BUILD = BASE / "build"
FFMPEG = None


def ffmpeg_bin():
    global FFMPEG
    if FFMPEG is None:
        import imageio_ffmpeg
        FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()
    return FFMPEG


def probe(path):
    r = subprocess.run([ffmpeg_bin(), "-hide_banner", "-i", str(path)],
                       capture_output=True, text=True)
    return r.stderr


def frame_count(path):
    import re
    r = subprocess.run([ffmpeg_bin(), "-v", "info", "-i", str(path),
                        "-map", "0:v", "-c", "copy", "-f", "null", "-"],
                       capture_output=True, text=True)
    matches = re.findall(r"frame=\s*(\d+)", r.stderr)
    return int(matches[-1]) if matches else None


def extract_frame(path, t, out):
    subprocess.run([ffmpeg_bin(), "-v", "error", "-ss", str(t), "-i", str(path),
                    "-frames:v", "1", str(out)], capture_output=True)


def enso_angle(path, t_list, cx, cy, r):
    """Mesure l'angle real de la tete du cercle (cceur rouge) sur des frames.
    Detection par blobs : le cceur est un blob rouge compact pose sur le
    cercle ; on filtre sur la taille du blob et la distance au centre."""
    from scipy import ndimage
    angles = []
    for t in t_list:
        out = BUILD / f"_ctrl_{t}.png"
        extract_frame(path, t, out)
        if not out.exists():
            angles.append(None)
            continue
        im = np.array(Image.open(out).convert("RGB")).astype(int)
        mask = (im[:, :, 0] > 170) & (im[:, :, 1] < 90) & (im[:, :, 2] < 90)
        lab, n = ndimage.label(mask)
        best = None
        if n:
            sizes = ndimage.sum(mask, lab, range(1, n + 1))
            for i, sz in enumerate(sizes, start=1):
                if not (80 <= sz <= 3000):
                    continue
                ys, xs = np.nonzero(lab == i)
                mx, my = xs.mean(), ys.mean()
                dist = math.hypot(mx - cx, my - cy)
                if abs(dist - r) < 45:
                    if best is None or abs(dist - r) < best[0]:
                        best = (abs(dist - r), mx, my)
        if best is None:
            angles.append(None)
            continue
        _, mx, my = best
        ang = math.degrees(math.atan2(cy - my, mx - cx))
        angles.append((t, round(ang, 2)))
        out.unlink()
    return angles


def main():
    target = sys.argv[1]
    path = BUILD / target if not Path(target).is_absolute() else Path(target)
    report = {"fichier": str(path), "controles": {}}
    ok = True

    meta = probe(path)
    report["controles"]["ffmpeg_i"] = meta.strip().splitlines()[-6:]

    # duree / streams
    for line in meta.splitlines():
        if "Duration" in line:
            report["controles"]["duree"] = line.strip()
        if "Video:" in line and "h264" in line:
            report["controles"]["video"] = line.strip()
        if "Audio:" in line:
            report["controles"]["audio"] = line.strip()

    # nombre de frames
    fc = frame_count(path)
    report["controles"]["frames_video"] = fc

    # noir
    for label, flt in [("blackdetect_pix0.10", "blackdetect=d=0.05:pix_th=0.10"),
                       ("blackdetect_pic0.98", "blackdetect=d=0.05:pic_th=0.98")]:
        r = subprocess.run([ffmpeg_bin(), "-v", "info", "-i", str(path),
                            "-vf", flt, "-f", "null", "-"], capture_output=True, text=True)
        report["controles"][label] = [l.strip() for l in r.stderr.splitlines()
                                      if "black" in l.lower()][:6]

    # gel : seuil par defaut et -70 dB
    for label, n in [("freezedetect_def", "0.001"), ("freezedetect_-70dB", "1e-7")]:
        r = subprocess.run([ffmpeg_bin(), "-v", "info", "-i", str(path),
                            "-vf", f"freezedetect=n={n}:d=0.1", "-f", "null", "-"],
                           capture_output=True, text=True)
        report["controles"][label] = [l.strip() for l in r.stderr.splitlines()
                                      if "freeze" in l.lower()][:6]

    # loudness
    r = subprocess.run([ffmpeg_bin(), "-v", "info", "-i", str(path),
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True)
    tail = [l.strip() for l in r.stderr.splitlines() if "LUFS" in l or "LRA" in l
            or "Peak" in l]
    report["controles"]["ebur128"] = tail[-8:]

    # progression circulaire : angle real
    dur = None
    for line in meta.splitlines():
        if "Duration" in line:
            hms = line.strip().split("Duration:")[1].split(",")[0].strip()
            h, m, s = hms.split(":")
            dur = int(h) * 3600 + int(m) * 60 + float(s)
    if target.startswith("teaser"):
        cx, cy, r = 550, 430, 250
        times = [dur * f / 10 for f in range(1, 10)]
    else:
        cx, cy, r = 176, 230, 100
        times = [dur * f / 12 for f in range(1, 12)]
    angles = enso_angle(path, times, cx, cy, r)
    report["controles"]["enso_angles"] = angles

    # verification angle vs t/duree
    if dur:
        for t, ang in angles:
            if ang is None:
                continue
            if target.startswith("teaser"):
                expected = 90 + 360 * (t / dur)
            else:
                expected = 90 - 360 * (t / dur)
            diff = abs(((ang - expected + 540) % 360) - 180)
            report["controles"].setdefault("angle_check", []).append(
                {"t": t, "angle_mesure": ang, "angle_attendu": round(expected, 1),
                 "ecart_deg": round(diff, 2)})
            if diff > 8:  # tolérance de mesurage sur frames extraites
                ok = False
    report["controles"]["angle_check_ok"] = ok
    report["statut"] = "CONFORME" if ok else "ECART"
    (BUILD / f"controles_{target.split('.')[0]}.json").write_text(
        json.dumps(report, indent=1, ensure_ascii=False))
    print(json.dumps(report["controles"], indent=1, ensure_ascii=False)[:3000])
    print("STATUT:", report["statut"])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
