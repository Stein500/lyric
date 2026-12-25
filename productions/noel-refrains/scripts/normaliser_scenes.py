#!/usr/bin/env python3
"""Normalise les scènes IA au 5:9 exact (1080 x 1944), sans étirement.

Usage :
  python scripts/normaliser_scenes.py            # exige 10 scènes par chanson
  python scripts/normaliser_scenes.py --qa-partial  # normalise aussi les salves incomplètes pour contrôle

Les images brutes sont conservées. Les versions normalisées sont écrites dans scenes_5x9/.
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageFilter

BASE = Path(__file__).resolve().parents[1]
CFG = json.loads((BASE / "production.json").read_text(encoding="utf-8"))
OUT_W, OUT_H = CFG["formats"]["5x9"]
RATIO = 5 / 9


def crop_5x9(im: Image.Image) -> tuple[Image.Image, tuple[int, int, int, int]]:
    w, h = im.size
    if w * 9 > h * 5:  # trop large : on rogne les côtés
        nw = round(h * 5 / 9)
        x = (w - nw) // 2
        box = (x, 0, x + nw, h)
    else:  # trop haut : on rogne le haut et le bas, centré
        nh = round(w * 9 / 5)
        y = (h - nh) // 2
        box = (0, y, w, y + nh)
    return im.crop(box), box


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--qa-partial", action="store_true")
    args = parser.parse_args()
    report = {"format": "5:9", "output": [OUT_W, OUT_H], "songs": {}, "partial_allowed": args.qa_partial}
    failed = False
    for song in CFG["songs"]:
        slug = song["slug"]
        raw_dir = BASE / song["scenes"]["raw_folder"]
        out_dir = BASE / song["scenes"]["normalized_folder"]
        out_dir.mkdir(parents=True, exist_ok=True)
        files = sorted(raw_dir.glob("scene-*.jpg"))
        expected = song["scenes"]["count"]
        rows = []
        for path in files:
            number = int(path.name.split("-")[1])
            with Image.open(path) as src:
                im = src.convert("RGB")
                original = im.size
                cropped, box = crop_5x9(im)
                out = cropped.resize((OUT_W, OUT_H), Image.Resampling.LANCZOS)
                if min(original) < OUT_H:
                    out = out.filter(ImageFilter.UnsharpMask(1.2, 50, 2))
                target = out_dir / f"scene-{number:02d}.jpg"
                out.save(target, quality=94, subsampling=0, exif=Image.Exif())
                rows.append({
                    "file": target.name,
                    "source_size": list(original),
                    "crop_box": list(box),
                    "output_size": list(out.size),
                    "ratio_error": abs(out.size[0] / out.size[1] - RATIO),
                })
        count = len(files)
        ok = count == expected
        failed |= not ok and not args.qa_partial
        report["songs"][slug] = {
            "expected": expected,
            "found": count,
            "complete": ok,
            "images": rows,
        }
        print(f"{slug}: {count}/{expected} images normalisées")
    (BASE / "qa").mkdir(exist_ok=True)
    (BASE / "qa/normalisation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if failed:
        print("Salve incomplète : aucun rendu final ne doit être lancé.", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
