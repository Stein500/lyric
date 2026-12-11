#!/usr/bin/env python3
"""Normalize generated scene images to exact 1080x1350 4:5 without stretching."""
from __future__ import annotations
import json
from pathlib import Path
from PIL import Image, ImageOps

PROD = Path(__file__).resolve().parents[1]


def main() -> None:
    plan = json.loads((PROD / "scene_plan.json").read_text(encoding="utf-8"))
    missing = []
    done = []
    for scene in plan["scenes"]:
        path = PROD / scene["image"]
        if not path.is_file():
            missing.append(scene["id"])
            continue
        with Image.open(path) as source:
            image = ImageOps.fit(source.convert("RGB"), (1080, 1350), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
            image.save(path, "JPEG", quality=94, optimize=True, subsampling=0)
        done.append(scene["id"])
    print(f"normalized={len(done)} exact_ratio=4:5 size=1080x1350; missing_scene_ids={missing}")
    if missing:
        raise SystemExit(2)


if __name__ == "__main__":
    main()
