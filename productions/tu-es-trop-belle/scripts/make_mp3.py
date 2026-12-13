#!/usr/bin/env python3
"""make_mp3.py — §11 : MP3 depuis le maître, tags ID3 propres, AUCUN crédit technique.

- Master retrouvé par motif (§2.3), jamais recopié dans les livrables.
- `-map_metadata -1` + bitexact : aucun tag hérité du maître, aucun TSSE/encoder.
- Tags écrits PUIS relus : TIT2, TPE1, TALB, APIC (pochette carrée) — et rien d'autre.
Reproductible : rejouer ce script reconstruit le fichier (§12).
"""
import glob, os, subprocess
import imageio_ffmpeg
from mutagen.id3 import ID3, TIT2, TPE1, TALB, APIC

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROD))

masters = sorted(glob.glob(os.path.join(ROOT, "Tu es trop belle*.mp3")))
assert masters, "master introuvable (motif)"
OUT = os.path.join(PROD, "out", "tu-es-trop-belle-dsky-320.mp3")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

ff = imageio_ffmpeg.get_ffmpeg_exe()
subprocess.run([ff, "-y", "-v", "error", "-i", masters[0],
                "-map_metadata", "-1", "-vn",
                "-ar", "48000", "-ac", "2",
                "-c:a", "libmp3lame", "-b:a", "320k",
                "-fflags", "+bitexact",
                OUT], check=True)

# tags propres — un seul à un
t = ID3()
t["TIT2"] = TIT2(encoding=3, text="Tu es trop belle")
t["TPE1"] = TPE1(encoding=3, text="DSKY")
t["TALB"] = TALB(encoding=3, text="WTBW")
sq = os.path.join(PROD, "out", "cover-tu-es-trop-belle-1x1.jpg")
if os.path.exists(sq):
    t["APIC"] = APIC(encoding=3, mime="image/jpeg", type=3, desc="",
                     data=open(sq, "rb").read())
    print("APIC: pochette carrée intégrée")
else:
    print("APIC: ABSENT (cover-1x1.jpg pas encore produite) — relancer après covers")
t.save(OUT, v2_version=3)

# relecture : publier la liste EXACTE
r = ID3(OUT)
print("MP3:", OUT)
print("tags relus:", {k: str(v) for k, v in r.items()})
interdits = ["techstein", "wolof", "beat wê", "beat we"]
blob = str({k: str(v) for k, v in r.items()}).lower()
hits = [w for w in interdits if w in blob]
print("crédits interdits dans les tags:", hits if hits else "aucun")
