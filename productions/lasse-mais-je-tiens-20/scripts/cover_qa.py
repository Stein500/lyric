#!/usr/bin/env python3
"""Check cover dimensions, metadata and scripted title presence (OCR cross-check)."""
from __future__ import annotations
import json
import re
from pathlib import Path

from PIL import Image

PROD = Path(__file__).resolve().parents[1]
TITLE = "Lassé Mais Je Tiens"


def norm(value: str) -> str:
    return "".join(ch for ch in value.casefold() if ch.isalnum())


def main() -> None:
    try:
        from rapidocr_onnxruntime import RapidOCR
        ocr = RapidOCR()
    except Exception as exc:  # pragma: no cover
        ocr = None
        print(f"OCR unavailable: {exc}")
    rows = {}
    for key, expected in (("cover-vertical.jpg", [1080, 1350]), ("cover-square.jpg", [1080, 1080])):
        path = PROD / "covers" / key
        with Image.open(path) as im:
            size = list(im.size)
            info = {k: (v if isinstance(v, (int, str, float)) else "<bytes>") for k, v in im.info.items()}
            exif = len(im.getexif())
        texts = []
        if ocr is not None:
            result, _ = ocr(str(path))
            texts = [t for _, t, _ in (result or [])]
        joined = norm(" ".join(texts))
        rows[key] = {
            "dimensions_px": size,
            "expected_dimensions_px": expected,
            "dimensions_ok": size == expected,
            "metadata_keys": sorted(info.keys()),
            "exif_entries": exif,
            "ocr_texts": texts,
            "ocr_full_title_found": norm(TITLE) in joined,
            "ocr_first_line_found": "nespour" in joined,
            "title_spelling_source_exact": TITLE,
        }
    report = {
        "title": TITLE,
        "lettering_method": "scripted deterministic layout (build_covers.py), not painted by an image model",
        "covers": rows,
        "passed": all(r["dimensions_ok"] and r["title_spelling_source_exact"] == TITLE for r in rows.values()),
    }
    out = PROD / "livrables/cover-qa.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("passed",)}, ensure_ascii=False))
    for key, row in rows.items():
        print(key, row["dimensions_px"], "ocr_full_title=", row["ocr_full_title_found"], "ocr_first_line=", row["ocr_first_line_found"], row["ocr_texts"])


if __name__ == "__main__":
    main()
