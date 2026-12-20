#!/usr/bin/env python3
"""Build the deterministic lyric map from the supplied Windows-1252 LRC.

The file has no offsets and no fin markers. Ends are provisional. The producer
signature line (the middle token of the source audio filename) is masked and
never rendered or stored in clear; it is a technical credit under the v7.7 rule.
"""
from __future__ import annotations
import hashlib
import json
import re
from pathlib import Path

PROD = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[3]
CREDIT_WORD = re.compile(r"\s+(?:beat|beatmaker|producer|produced|prod)\b", re.I)


def parse_lrc(path: Path):
    rows = []
    for raw in path.read_text(encoding="cp1252").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        mm = re.match(r"\[(\d{1,2}):(\d{2}(?:\.\d{1,2})?)\]\s*(.*)$", line)
        if mm:
            rows.append({"debut_source": round(int(mm.group(1)) * 60 + float(mm.group(2)), 3),
                         "texte_source": mm.group(3).strip(), "texte_affiche": mm.group(3).strip()})
        elif line.startswith("["):
            rows.append({"tag": line, "debut_source": None, "texte_source": "", "texte_affiche": ""})
    return rows


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.casefold())


def producer_tag() -> str:
    """Middle token of 'Title - Producer - Platform.ogg' is the beatmaker signature."""
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    matches = sorted(REPO.glob(cfg["source_audio_pattern"]))
    if len(matches) != 1:
        raise SystemExit(f"Expected one source audio; found {len(matches)}")
    stem = matches[0].stem
    parts = [part.strip() for part in stem.split(" - ")]
    return parts[1] if len(parts) >= 3 else ""


def main():
    cfg = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    source = sorted(REPO.glob(cfg["source_lrc_pattern"]))
    if len(source) != 1:
        raise SystemExit(f"Expected one LRC source; found {len(source)}")
    rows = parse_lrc(source[0])
    tag = producer_tag()
    masked = 0
    for row in rows:
        text = row.get("texte_source") or ""
        if not text:
            continue
        is_tag = bool(tag) and norm(text) == norm(tag)
        is_credit = bool(CREDIT_WORD.search(text)) and len(text) < 60
        if is_tag or is_credit:
            row["masque"] = "credit_technique"
            row["texte_source"] = None
            row["texte_affiche"] = ""
            masked += 1
        else:
            row["masque"] = None
    out = PROD / "verses_map.json"
    out.write_text(json.dumps({
        "source_lrc_sha256": hashlib.sha256(source[0].read_bytes()).hexdigest(),
        "source_lrc_ref": "repository root, see production.json source_lrc_pattern",
        "timing_status": "unheard; fin de vers non disponible -> bornes provisoires",
        "rows": rows,
        "credit_lines_masked": masked,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"verses={len(rows)} masked={masked}")


def map_verses():
    data = json.loads((PROD / "verses_map.json").read_text(encoding="utf-8"))
    result = []
    for i, row in enumerate(data["rows"], start=1):
        if row.get("debut_source") is None:
            continue
        result.append({"i": i, "debut_source": row["debut_source"],
                       "texte_affiche": row.get("texte_affiche") or "", "masque": row.get("masque")})
    return result


if __name__ == "__main__":
    main()
