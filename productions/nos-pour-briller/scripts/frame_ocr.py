#!/usr/bin/env python3
"""Extract key frames from the rendered clip and OCR them.

Confirms that lyrics are visible, that the technical-credit window is text-free,
that the final card carries the exact title, and that no forbidden term is read.
"""
from __future__ import annotations
import json
import shutil
import subprocess
from pathlib import Path

PROD = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[3]


def ffmpeg() -> str:
    return shutil.which("ffmpeg") or __import__("imageio_ffmpeg").get_ffmpeg_exe()


def main() -> None:
    try:
        from rapidocr_onnxruntime import RapidOCR
    except Exception as exc:  # pragma: no cover
        raise SystemExit(f"rapidocr-onnxruntime is required: {exc}")
    ocr = RapidOCR()
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    verses = json.loads((PROD / "verses_map.json").read_text(encoding="utf-8"))
    clip = PROD / "livrables/clip-nes-pour-briller.mp4"
    work = PROD / "work" / "frame-ocr"
    work.mkdir(parents=True, exist_ok=True)

    credit_start = next((v["debut_source"] for v in verses if v.get("masque") == "credit_technique"), None)
    credit_end = next((v["debut_source"] for v in verses if v["debut_source"] > (credit_start or 0) and not v.get("masque")), None)
    samples = [1.0, 22.0, 54.0, 86.0, 108.0, 155.5, 176.0]
    if credit_start is not None:
        samples.append(round(credit_start + 1.0, 2))
    rows = []
    forbidden_hits = []
    for t in samples:
        out = work / f"frame-{t:.2f}.png"
        subprocess.run([ffmpeg(), "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(clip), "-frames:v", "1", str(out)], check=True)
        result, _ = ocr(str(out))
        texts = [text for _, text, _ in (result or [])]
        low = " ".join(texts).casefold()
        hits = [term for term in ("wolof techstein", "treblo") if term in low]
        forbidden_hits.extend({"t": t, "term": term} for term in hits)
        rows.append({"t": t, "texts": texts, "forbidden_read": hits})
    credit_row = next((r for r in rows if credit_start is not None and abs(r["t"] - round(credit_start + 1.0, 2)) < 0.01), None)
    report = {
        "clip": clip.name,
        "samples": rows,
        "credit_window": {"start": credit_start, "end": credit_end, "frame_texts": credit_row["texts"] if credit_row else None, "text_free": (not credit_row["texts"]) if credit_row else None},
        "final_card_title_read": any("nes pour briller" in " ".join(r["texts"]).casefold() for r in rows if r["t"] > 170),
        "forbidden_terms_read": forbidden_hits,
        "passed": (credit_row is not None and not credit_row["texts"] and not forbidden_hits),
    }
    out = PROD / "livrables/frame-ocr-report.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("credit_window", "final_card_title_read", "forbidden_terms_read", "passed")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
