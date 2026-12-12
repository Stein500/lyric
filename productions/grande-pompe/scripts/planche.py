#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""§11 : planche de tous les plans du clip + crops 1:1 du lettrage des covers.
Sorties : reports/planche-clip.png, reports/crop-cover-square.png,
reports/crop-cover-vertical.png
"""
import json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imageio_ffmpeg
from PIL import Image, ImageDraw

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIV = os.path.join(ROOT, "livrables")
COV = os.path.join(ROOT, "covers")
REP = os.path.join(ROOT, "reports")
WORK = os.path.join(ROOT, "work")
os.makedirs(WORK, exist_ok=True)

# instants choisis : intro, couplets, refrains, instrumentales, carte finale
INSTANTS = [
    (2.0, "intro"), (14.5, "v1 debut"), (24.0, "v1"), (36.5, "pont"),
    (43.0, "refrain1"), (50.5, "refrain1"), (58.5, "instru"),
    (66.5, "v2"), (76.0, "v2"), (86.0, "v2"), (96.5, "refrain2"),
    (104.0, "refrain2"), (111.5, "instru"), (119.5, "fin v2"),
    (130.0, "outro"), (144.0, "carte finale"),
]


def extract(t, out):
    subprocess.run([FF, "-y", "-hide_banner", "-i", os.path.join(LIV, "clip-grande-pompe.mp4"),
                    "-ss", "%.2f" % t, "-frames:v", "1", out],
                   capture_output=True, check=True)


def planche():
    tw, th = 270, 480
    sheet = Image.new("RGB", (tw * 4, (th + 20) * 4), (16, 16, 20))
    d = ImageDraw.Draw(sheet)
    for k, (t, lab) in enumerate(INSTANTS):
        p = os.path.join(WORK, "pl-%05.1f.png" % t)
        extract(t, p)
        im = Image.open(p).resize((tw, th), Image.LANCZOS)
        x, y = (k % 4) * tw, (k // 4) * (th + 20) + 18
        sheet.paste(im, (x, y))
        d.text((x + 4, y - 15), "%.1fs %s" % (t, lab), fill=(255, 220, 120))
    out = os.path.join(REP, "planche-clip.png")
    sheet.save(out)
    print("planche:", out, sheet.size)


def crops():
    # crop 1:1 (aucun redimensionnement) sur les zones de lettrage
    sq = Image.open(os.path.join(COV, "cover-square.png"))
    w, h = sq.size
    sq.crop((0, 0, w, int(h * 0.40))).save(os.path.join(REP, "crop-cover-square.png"))
    vt = Image.open(os.path.join(COV, "cover-vertical.png"))
    w, h = vt.size
    vt.crop((0, 0, w, int(h * 0.30))).save(os.path.join(REP, "crop-cover-vertical.png"))
    # zone WTBW
    sq.crop((0, int(h * 0.85), w, h)).save(os.path.join(REP, "crop-cover-square-wtbw.png"))
    print("crops 1:1 écrits")


if __name__ == "__main__":
    planche()
    crops()
