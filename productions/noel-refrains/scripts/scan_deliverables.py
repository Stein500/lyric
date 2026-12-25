#!/usr/bin/env python3
"""Scan production files for technical-credit terms derived from the source files.

The forbidden terms are NOT stored in this folder: they are derived at runtime from
the source LRC credit line and from the trailing token of the source audio filename,
both of which live at the repository root. Checks raw bytes, filenames, and readable
media metadata. A synthetic reverse test exercises the same counters in memory; the
test terms are never written to disk or to the report.
"""
from __future__ import annotations
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

PROD = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[3]
STAMP = re.compile(r"^\[\d{2}:\d{2}\.\d{2}](.*)$")
CREDIT_WORD = re.compile(r"\s+(?:beat|beatmaker|producer|produced|prod)\b", re.I)
EXCLUDED_DIRS = {"work", "__pycache__"}
REPORT_REL = Path("livrables/scan-report.json")


def get_ffmpeg() -> str:
    try:
        system_ffmpeg = shutil.which("ffmpeg")
        if system_ffmpeg:
            return system_ffmpeg
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception as exc:
        raise RuntimeError("imageio-ffmpeg is required for container metadata checks") from exc


def source_terms() -> list[str]:
    """Dérive les termes interdits depuis chaque source, sans les recopier ici.

    On teste le nom complet, chaque mot suffisamment long, et le jeton technique final
    du nom de fichier audio. Les motifs configurés ne contiennent aucun de ces termes.
    """
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    terms: list[str] = []
    for song in cfg["songs"]:
        lrc_matches = list(REPO.glob(song["source_lrc_pattern"]))
        audio_matches = list(REPO.glob(song["source_audio_pattern"]))
        if len(lrc_matches) != 1 or len(audio_matches) != 1:
            raise RuntimeError("Could not uniquely locate a source LRC/audio using the configured motifs")
        for line in lrc_matches[0].read_bytes().decode("cp1252").splitlines():
            match = STAMP.match(line.strip())
            if not match:
                continue
            text = match.group(1).strip()
            # Ne pas confondre la parole chantée « Le beat tape fort » avec le crédit parlé.
            credit = re.search(r"\bbeat\s+w(?:ê|e)?\b", text, re.I)
            if credit:
                name = text[:credit.start()].strip(" .!,:;—-\t")
                if name:
                    terms.append(name)
                    terms.extend(re.findall(r"\w{4,}", name))
                break
        stem = audio_matches[0].stem
        tail = stem.split(" - ")[-1].strip()
        if tail:
            terms.append(tail)
            terms.extend(re.findall(r"\w{4,}", tail))
    # Les termes les plus longs d'abord rendent les rapports plus lisibles.
    return sorted(set(terms), key=lambda term: (-len(term), term.lower()))


def count_bytes(haystack: bytes, needle: bytes) -> int:
    return haystack.lower().count(needle.lower()) if needle else 0


def occurrence_counts(file_name: str, raw: bytes, meta_values: list[str], forbidden: bytes) -> int:
    return (
        count_bytes(raw, forbidden)
        + count_bytes(file_name.encode("utf-8", errors="ignore"), forbidden)
        + sum(count_bytes(value.encode("utf-8", errors="ignore"), forbidden) for value in meta_values)
    )


def reverse_test(forbidden: bytes) -> dict:
    token = forbidden.decode("utf-8")
    count = occurrence_counts(
        f"reverse-test-{token}.bin",
        f"synthetic-byte-marker:{token}:end".encode("utf-8"),
        [f"synthetic-metadata-marker:{token}:end"],
        forbidden,
    )
    return {
        "method": "synthetic in-memory insertion through the same byte/filename/metadata counter; nothing persisted",
        "detected_occurrences": count,
        "expected": 3,
        "passed": count == 3,
    }


def metadata_strings(path: Path) -> tuple[list[str], str]:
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
                    if hasattr(value, "text"):
                        values.extend(str(item) for item in value.text)
                    for attr in ("desc", "mime"):
                        if hasattr(value, attr):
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
        if path == PROD / REPORT_REL:
            continue
        files.append(path)
    return sorted(files)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=PROD / REPORT_REL)
    args = parser.parse_args()
    terms = source_terms()
    reverses = {f"term_{i+1}": reverse_test(term.encode("utf-8")) for i, term in enumerate(terms)}
    files = all_files()
    rows = []
    total = 0
    metadata_errors = 0
    for path in files:
        rel = path.relative_to(PROD).as_posix()
        raw = path.read_bytes()
        meta_values, meta_status = metadata_strings(path)
        per_term = {f"term_{i+1}": occurrence_counts(path.name, raw, meta_values, term.encode("utf-8")) for i, term in enumerate(terms)}
        hits = sum(per_term.values())
        total += hits
        if meta_status.startswith(("mutagen_unreadable", "ffmpeg_probe_failed", "metadata_check_error")):
            metadata_errors += 1
        rows.append({
            "file": rel,
            "size_bytes": len(raw),
            "forbidden_rule": "technical_credit_terms_from_source",
            "term_occurrences": per_term,
            "total_occurrences": hits,
            "metadata_status": meta_status,
        })
    passed = total == 0 and all(r["passed"] for r in reverses.values()) and metadata_errors == 0
    report = {
        "scan_scope": "all production-folder files except this generated report and work caches",
        "forbidden_rule_id": "technical_credit_terms_from_source",
        "term_count": len(terms),
        "terms_redacted_from_report": True,
        "scanned_file_count": len(files),
        "forbidden_total_occurrences": total,
        "metadata_check_errors": metadata_errors,
        "synthetic_reverse_tests": reverses,
        "files": rows,
        "passed": passed,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("scanned_file_count", "forbidden_total_occurrences", "metadata_check_errors", "synthetic_reverse_tests", "passed")}, ensure_ascii=False))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
