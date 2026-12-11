#!/usr/bin/env python3
"""Byte, filename, image, audio-tag and container-metadata scan.

The restricted name is derived at runtime from the source LRC's technical-credit
line; its literal value is never embedded in this script or written to the report.
"""
from __future__ import annotations
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[3]
STAMP = re.compile(r"^\[\d{2}:\d{2}\.\d{2}\](.*)$")
CREDIT_WORD = re.compile(r"\s+(?:beat|beatmaker|producer|produced|prod)\b", re.I)
EXCLUDED_DIRS = {"work", "__pycache__"}
REPORT_REL = Path("livrables/scan-report.json")


def get_ffmpeg() -> str:
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception as exc:
        raise RuntimeError("imageio-ffmpeg is required for container metadata checks") from exc


def get_source_credit_term() -> str:
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    matches = list(REPO.glob(cfg["source_lrc_pattern"]))
    if len(matches) != 1:
        raise RuntimeError("Could not uniquely locate the source LRC using its motif")
    for line in matches[0].read_bytes().decode("cp1252").splitlines():
        match = STAMP.match(line.strip())
        if not match:
            continue
        text = match.group(1).strip()
        credit = CREDIT_WORD.search(text)
        if credit:
            term = text[:credit.start()].strip(" .!,:;—-\t")
            if term:
                return term
    raise RuntimeError("No technical-credit name found in the source LRC")


def count_bytes(haystack: bytes, needle: bytes) -> int:
    return haystack.lower().count(needle.lower()) if needle else 0


def metadata_strings(path: Path) -> tuple[list[str], str]:
    """Return metadata text plus a check status for audio, image, or container."""
    values: list[str] = []
    status = "not_applicable"
    suffix = path.suffix.lower()
    try:
        if suffix in {".mp3", ".ogg", ".m4a", ".flac", ".opus", ".wav"}:
            from mutagen import File as MutagenFile
            audio = MutagenFile(path, easy=False)
            if audio is None:
                return [], "mutagen_unreadable"
            status = "checked_mutagen"
            tags = getattr(audio, "tags", None)
            if tags:
                for key, value in tags.items():
                    values.append(str(key))
                    if isinstance(value, (list, tuple)):
                        values.extend(str(item) for item in value)
                    else:
                        values.append(str(value))
                    # Explicitly include text ID3 frames; APIC image bytes are handled by raw scan.
                    if hasattr(value, "text"):
                        values.extend(str(item) for item in value.text)
                    for attr in ("desc", "mime", "data"):
                        if hasattr(value, attr) and attr != "data":
                            values.append(str(getattr(value, attr)))
        elif suffix in {".jpg", ".jpeg", ".png", ".webp"}:
            from PIL import Image
            with Image.open(path) as image:
                values.extend(str(k) + "=" + str(v) for k, v in image.info.items() if not isinstance(v, bytes))
                values.extend(str(k) + "=" + str(v) for k, v in image.getexif().items())
            status = "checked_image_info_exif"
        elif suffix in {".mp4", ".mov", ".m4v"}:
            proc = subprocess.run(
                [get_ffmpeg(), "-hide_banner", "-i", str(path), "-f", "null", "-"],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False, text=True,
            )
            text = proc.stderr
            in_metadata = False
            for line in text.splitlines():
                if "Metadata:" in line:
                    in_metadata = True
                    values.append(line.strip())
                    continue
                if in_metadata:
                    if re.match(r"\s{4,}\S", line) and ":" in line:
                        values.append(line.strip())
                    elif line.strip().startswith("Stream #") or not line.strip():
                        in_metadata = False
            status = "checked_ffmpeg_container_metadata" if "Input #" in text else "ffmpeg_probe_failed"
    except Exception as exc:
        return values, f"metadata_check_error:{type(exc).__name__}"
    return values, status


def all_files() -> list[Path]:
    files = []
    for path in PROD.rglob("*"):
        if not path.is_file():
            continue
        if any(part in EXCLUDED_DIRS for part in path.relative_to(PROD).parts):
            continue
        if path.name == REPORT_REL.name:
            continue
        files.append(path)
    return sorted(files)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=PROD / REPORT_REL)
    args = parser.parse_args()
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    forbidden = get_source_credit_term().encode("utf-8")
    control = cfg["artist"].encode("utf-8")
    files = all_files()
    rows = []
    forbidden_total = 0
    control_total = 0

    for path in files:
        rel = path.relative_to(PROD).as_posix()
        raw = path.read_bytes()
        byte_hits = count_bytes(raw, forbidden)
        name_hits = count_bytes(path.name.encode("utf-8"), forbidden)
        meta_values, meta_status = metadata_strings(path)
        metadata_hits = sum(count_bytes(value.encode("utf-8", errors="ignore"), forbidden) for value in meta_values)
        control_bytes = count_bytes(raw, control)
        control_name = count_bytes(path.name.encode("utf-8"), control)
        control_meta = sum(count_bytes(value.encode("utf-8", errors="ignore"), control) for value in meta_values)
        hits = byte_hits + name_hits + metadata_hits
        forbidden_total += hits
        control_total += control_bytes + control_name + control_meta
        rows.append({
            "file": rel,
            "size_bytes": len(raw),
            "forbidden_rule": "technical_credit_name_from_source",
            "byte_occurrences": byte_hits,
            "metadata_occurrences": metadata_hits,
            "filename_occurrences": name_hits,
            "total_occurrences": hits,
            "metadata_status": meta_status,
        })

    report = {
        "scan_scope": "all production-folder files except this generated report and work caches",
        "forbidden_rule_id": "technical_credit_name_from_source",
        "forbidden_total_occurrences": forbidden_total,
        "control_test": {
            "term_label": "artist_name_present_in_deliverables",
            "file_occurrences": control_total,
            "passed": control_total > 0,
        },
        "files": rows,
        "passed": forbidden_total == 0 and control_total > 0,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("forbidden_total_occurrences", "control_test", "passed")}, ensure_ascii=False))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
