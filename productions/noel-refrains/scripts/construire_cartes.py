#!/usr/bin/env python3
"""Construit les cartes des deux chansons depuis leurs LRC Windows-1252.

- le crédit parlé est masqué au rendu et son texte n'est pas recopié dans les livrables ;
- les accents sont corrigés après décodage Windows-1252 ;
- les mots béninois non confirmés restent tels que chantés ;
- chaque chanson reçoit 10 plans couvrant son refrain complet.
"""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
CFG = json.loads((BASE / "production.json").read_text(encoding="utf-8"))

CORR = {"cSur": "cœur"}
TRAD = {
    "La fête est à nous, yeah": "La fête est pour nous, oui",
}
SENS_A_CONFIRMER = ("Gbètché", "Wanyiyi", "Nonvi konou", "Dagbé", "Dokpè", "Zé démin")


def source(pattern: str) -> Path:
    found = list(RACINE.glob(pattern))
    if len(found) != 1:
        raise RuntimeError(f"Motif source non unique : {pattern} -> {len(found)} fichiers")
    return found[0]


def parse_song(song: dict) -> list[dict]:
    lrc = source(song["source_lrc_pattern"])
    text = lrc.read_bytes().decode(song.get("source_lrc_encoding", "Windows-1252"))
    rows = []
    for match in re.finditer(r"\[(\d+):([\d.]+)\](.*)", text):
        minutes, seconds, raw = match.groups()
        t = round(int(minutes) * 60 + float(seconds), 2)
        raw = raw.strip()
        # Seule la phrase de crédit « ... beat wê » est masquée ; « Le beat tape fort » est une parole chantée.
        credit = bool(re.search(r"\bbeat\s+w(?:ê|e)?\b", raw, re.I))
        if credit:
            rows.append({
                "lrc": t,
                "debut": t,
                "fin": None,
                "disponible": True,
                "texte_source": None,
                "texte_affiche": None,
                "traduction": None,
                "masque": "credit_technique",
            })
            continue
        aff = raw
        for old, new in CORR.items():
            aff = aff.replace(old, new)
        row = {
            "lrc": t,
            "debut": t,
            "fin": None,
            "disponible": True,
            "texte_source": raw,
            "texte_affiche": aff,
            "traduction": TRAD.get(aff),
            "masque": None,
        }
        if aff.startswith("Merry Christmas") and "joyeux Noël" in aff:
            row["traduction_note"] = "équivalent français déjà présent dans le vers"
        if any(word in aff for word in SENS_A_CONFIRMER):
            row["sens_non_confirme"] = True
        rows.append(row)
    for i, row in enumerate(rows):
        row["fin"] = rows[i + 1]["debut"] if i + 1 < len(rows) else row["debut"] + 3
        row["id"] = f"{song['slug']}-v{i + 1:02d}"
        row["debut_source"] = row["lrc"]
        row["refrain"] = song["refrain"]["debut"] <= row["debut"] < song["refrain"]["fin"]
    return rows


def make_plans(song: dict) -> list[dict]:
    start, end = song["refrain"]["debut"], song["refrain"]["fin"]
    count = song["scenes"]["count"]
    movements = ["avance", "recule", "gauche", "droite", "monte", "descend", "diagonale"]
    transitions = ["fondu", "iris", "diagonale"]
    plans = []
    for i in range(count):
        plans.append({
            "debut": round(start + (end - start) * i / count, 3),
            "fin": round(start + (end - start) * (i + 1) / count, 3),
            "scene": f"{i + 1:02d}",
            "mouvement": movements[i % len(movements)],
            "transition": transitions[i % len(transitions)],
        })
    return plans


def main() -> int:
    verses, plans = {}, {}
    lines = []
    for song in CFG["songs"]:
        slug = song["slug"]
        verses[slug] = parse_song(song)
        plans[slug] = make_plans(song)
        chorus = [v for v in verses[slug] if v["refrain"]]
        lines += [f"# {song['title']}", "", f"Refrain source : {song['refrain']['debut']:.2f} → {song['refrain']['fin']:.2f} s", ""]
        lines += ["| # | Début | Fin | À l’écran | Traduction |", "|---|---:|---:|---|---|"]
        for v in chorus:
            shown = v["texte_affiche"] or "— rien (crédit technique masqué) —"
            lines.append(f"| {v['id']} | {v['debut']:.2f} | {v['fin']:.2f} | {shown} | {v.get('traduction') or ''} |")
        lines += ["", f"{len(chorus)} vers dans le refrain ; {song['scenes']['count']} plans.", ""]
        print(f"{slug}: {len(chorus)} vers de refrain, {len(plans[slug])} plans")
    (BASE / "verses_map.json").write_text(json.dumps(verses, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (BASE / "plans.json").write_text(json.dumps(plans, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (BASE / "CARTE-VERS.md").write_text("\n".join(lines), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
