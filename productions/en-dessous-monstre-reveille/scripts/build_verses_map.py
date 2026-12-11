#!/usr/bin/env python3
"""Build the provisional, credit-safe lyric map from the source LRC."""
from __future__ import annotations
import json
import re
from pathlib import Path

PROD = Path(__file__).resolve().parents[1]
REPO = Path(__file__).resolve().parents[3]
STAMP = re.compile(r"^\[(\d{2}):(\d{2}\.\d{2})\](.*)$")
TECHNICAL_CREDIT = re.compile(r"\b(?:beat|beatmaker|producer|produced|prod)\b", re.I)


def source_file(pattern: str) -> Path:
    matches = sorted(REPO.glob(pattern))
    if len(matches) != 1:
        raise SystemExit(f"Expected one source matching the configured motif; found {len(matches)}")
    return matches[0]


def main() -> None:
    config = json.loads((PROD / "production.json").read_text(encoding="utf-8"))
    plan = json.loads((PROD / "scene_plan.json").read_text(encoding="utf-8"))
    src = source_file(config["source_lrc_pattern"])
    raw = src.read_bytes().decode("cp1252")
    scenes = plan["scenes"]
    entries = []
    seen: set[str] = set()

    for line in raw.splitlines():
        match = STAMP.match(line.strip())
        if not match:
            continue
        minutes = int(match.group(1))
        seconds = float(match.group(2))
        start = round(minutes * 60 + seconds, 2)
        source_text = match.group(3).strip()
        is_credit = bool(TECHNICAL_CREDIT.search(source_text))
        scene = next((s for s in scenes if s["from"] <= start < s["to"]), scenes[-1])
        image_rel = scene["image"]
        image_exists = (PROD / image_rel).is_file()
        key = " ".join(source_text.casefold().split())
        reprise = (not is_credit) and key in seen
        if not is_credit:
            seen.add(key)

        entries.append({
            "i": len(entries) + 1,
            "debut_source": start,
            "fin": None,
            # The exact credit phrase is intentionally not copied into any deliverable.
            "texte_source": None if is_credit else source_text,
            "texte_affiche": None if is_credit else source_text,
            "masque": "credit_technique" if is_credit else None,
            "image": image_rel,
            "scene": f"scene-{scene['id']:02d}",
            "disponible": True,
            "image_disponible": image_exists,
            "reprise": reprise,
            "statut_controle": "credit_masque" if is_credit else "provisoire_non_ecoute",
        })

    out_json = PROD / "verses_map.json"
    out_json.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    gaps = []
    for left, right in zip(entries, entries[1:]):
        if right["debut_source"] - left["debut_source"] >= 8:
            gaps.append((left["debut_source"], right["debut_source"]))
    lines = [
        "# Carte des vers — En Dessous - Le Monstre Réveillé",
        "",
        "Les débuts reproduisent le LRC source. Les fins restent `null` : aucune écoute humaine n'a contrôlé les syllabes tenues ou respirations. Le calage et l'affichage sont provisoires.",
        "",
        "| i | Début source | Fin | Texte affiché | Scène | Disponible | Contrôle |",
        "|--:|--:|--:|---|---|:--:|---|",
    ]
    for item in entries:
        text = "[crédit technique masqué]" if item["masque"] else item["texte_affiche"]
        text = (text or "").replace("|", "\\|")
        lines.append(
            f"| {item['i']} | {item['debut_source']:.2f} s | inconnue | {text} | {item['scene']} | oui | {item['statut_controle']} |"
        )
    lines += ["", "## Trous du LRC", "", "Les passages sans ligne sont signalés, pas complétés."]
    for start, end in gaps:
        lines.append(f"- {start:.2f} → {end:.2f} s : aucun vers source entre ces horodatages.")
    lines += [
        "",
        "## Crédit d'intro",
        "",
        "La ligne source correspondante est conservée comme entrée disponible, mais son texte n'est pas recopié dans le dossier livré; `texte_affiche` est `null`, `masque` vaut `credit_technique`. Le rendu doit rester sans texte pendant cette fenêtre.",
        "",
        "**État :** carte reconstruite depuis le fichier présent; fins non mesurées; paroles non écoutées.",
    ]
    (PROD / "CARTE-VERS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {len(entries)} lyric entries; {sum(e['masque'] is not None for e in entries)} technical-credit entries masked.")


if __name__ == "__main__":
    main()
