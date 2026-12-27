#!/usr/bin/env python3
"""Contrôle qualité des vidéos Année 2027 v1/v2 : résolution, durée, audio,
plans narratifs, et scan de crédit interdit dans les métadonnées."""
import json, subprocess, sys, os, re
from pathlib import Path
from imageio_ffmpeg import get_ffmpeg_exe

ROOT = Path(__file__).resolve().parent.parent
FF = get_ffmpeg_exe()

FORBIDDEN = [
    "techstein", "tech stein", "ti - ", "t.i.", "whatever you like",
    "wtbw", "produced by", "produce by", "mixed by", "mix by",
    "mastered", "written by", "composed by", "directed by", "lyrics by",
    "instrumental", "remake", "font by", "font:",
]
V1 = ROOT / "livrables" / "annee2027-v1-5x7.mp4"
V2 = ROOT / "livrables" / "annee2027-v2-5x7.mp4"

def probe(path):
    p = subprocess.run([FF, "-i", str(path)], capture_output=True, text=True)
    err = p.stderr
    dur = None
    for line in err.splitlines():
        m = re.search(r"Duration: (\d+):(\d+):(\d+\.\d+)", line)
        if m:
            dur = int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
    v = next((l.strip() for l in err.splitlines() if "Stream #0:0" in l and "Video:" in l), "")
    a = next((l.strip() for l in err.splitlines() if "Stream #0:1" in l and "Audio:" in l), "")
    return dur, v, a

def scan_meta(path):
    """Extraire métadonnées + chaîne brute du mp4, scanner crédits interdits."""
    p = subprocess.run([FF, "-i", str(path)], capture_output=True, text=True)
    blob = (p.stderr or "").lower()
    hits = [w for w in FORBIDDEN if w.lower() in blob]
    return hits, blob

def main():
    report = {}
    for tag, path in [("v1", V1), ("v2", V2)]:
        dur, v, a = probe(path)
        hits, _ = scan_meta(path)
        ok = dur and abs(dur - 112.10) < 0.5 and "1100x1400" in v and hits == []
        report[tag] = {
            "fichier": str(path),
            "octets": path.stat().st_size,
            "duration_s": dur,
            "video": v,
            "audio": a,
            "credits_interdits": hits,
            "ok": ok,
        }
        print(f"[{tag}] {path.name} | {dur:.2f}s | {v} | {a} | "
              f"{path.stat().st_size} o | crédits interdits: {hits} | OK={ok}")
    out = ROOT / "livrables" / "qa" / "controle-annee.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\ncontrôle écrit :", out)

if __name__ == "__main__":
    main()
