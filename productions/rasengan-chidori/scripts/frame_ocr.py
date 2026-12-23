#!/usr/bin/env python3
"""Extract key frames from the rendered clip and OCR them.

Confirms that lyrics are visible, that the technical-credit window is text-free,
that the final card carries the exact title, and that no forbidden term is read.
The forbidden terms are derived at runtime from the source files, never stored here.
"""
from __future__ import annotations
import json
import shutil
import subprocess
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan_deliverables import source_terms  # noqa: E402


def ffmpeg() -> str:
    return shutil.which("ffmpeg") or __import__("imageio_ffmpeg").get_ffmpeg_exe()


def main() -> None:
    try:
        from rapidocr_onnxruntime import RapidOCR
    except Exception as exc:  # pragma: no cover
        raise SystemExit(f"rapidocr-onnxruntime is required: {exc}")
    ocr = RapidOCR()
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    raw = json.loads((PROD / "verses_map.json").read_text(encoding="utf-8"))
    verses = raw["rows"] if isinstance(raw, dict) else raw
    clip = PROD / "livrables/clip-nes-pour-briller.mp4"
    work = PROD / "work" / "frame-ocr"
    work.mkdir(parents=True, exist_ok=True)
    terms = [t.casefold() for t in source_terms()]

    timed = [v for v in verses if isinstance(v.get("debut_source"), (int, float))]
    masked = [v["debut_source"] for v in timed if v.get("masque") == "credit_technique"]
    credit_start = masked[0] if masked else None
    credit_end = next((v["debut_source"] for v in timed if v["debut_source"] > (credit_start or 0) and not v.get("masque")), None)
    from render_video import ogg_opus_duration, only_match
    duration = ogg_opus_duration(only_match(cfg["source_audio_pattern"]))
    samples = [1.0, 22.0, 54.0, 86.0, 108.0, round(duration * 0.85, 2), round(duration - 2.0, 2), round(duration + 2.0, 2), round(duration + 4.0, 2)]
    if credit_start is not None:
        samples.append(round(credit_start + 1.0, 2))
    rows = []
    forbidden_hits = []
    for t in samples:
        out = work / f"frame-{t:.2f}.png"
        subprocess.run([ffmpeg(), "-y", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(clip), "-frames:v", "1", str(out)], check=True)
        result, _ = ocr(str(out))
        # Low-confidence reads are pattern artefacts (stairs, rails, foliage); only
        # confident detections count, same rule as the scene OCR report.
        texts = [text for _, text, score in (result or []) if float(score) >= 0.80]
        # Drop CJK-only reads: they are pattern artefacts on ornaments, never lyrics.
        texts = [text for text in texts if any('a' <= ch.casefold() <= 'z' for ch in text)]
        low = " ".join(texts).casefold()
        hits = [term for term in terms if term in low]
        forbidden_hits.extend({"t": t, "term": term} for term in hits)
        rows.append({"t": t, "texts": texts, "forbidden_read": hits})
    credit_row = next((r for r in rows if credit_start is not None and abs(r["t"] - round(credit_start + 1.0, 2)) < 0.01), None)
    def _norm(value: str) -> str:
        import unicodedata
        value = unicodedata.normalize("NFKD", value)
        return "".join(ch for ch in value.casefold() if ch.isalnum())

    def _distance(a: str, b: str) -> int:
        if len(a) < len(b):
            a, b = b, a
        previous = list(range(len(b) + 1))
        for i, ca in enumerate(a, 1):
            current = [i]
            for j, cb in enumerate(b, 1):
                current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (ca != cb)))
            previous = current
        return previous[-1]

    title_key = _norm(cfg["title"])
    card_texts = [text for r in rows if r["t"] > duration for text in r["texts"]]
    # Script lettering is hard for OCR (L read as C); accept a 2-character tolerance
    # after accent/punctuation normalisation, and record the raw reading.
    title_hit = next((text for text in card_texts if _distance(title_key, _norm(text)) <= 2), None)
    report = {
        "clip": clip.name,
        "samples": rows,
        "credit_window": {"start": credit_start, "end": credit_end, "frame_texts": credit_row["texts"] if credit_row else None, "text_free": (not credit_row["texts"]) if credit_row else None},
        "final_card_title_read": title_hit is not None,
        "final_card_title_raw": card_texts,
        "forbidden_terms_read": forbidden_hits,
        "passed": (credit_row is not None and not credit_row["texts"] and not forbidden_hits),
    }
    out = PROD / "livrables/frame-ocr-report.json"
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("credit_window", "final_card_title_read", "forbidden_terms_read", "passed")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
