#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
06_verif_interdits.py — vérifie qu'un mot interdit n'apparaît nulle part dans les livrables.

Demande de l'artiste (2026-12-06) : le nom de fichier technique du maître contient un crédit
qui ne doit JAMAIS sortir dans un clip. Ce script le vérifie pour de vrai, au lieu de le
déclarer :

  1. chaînes BRUTES dans les octets de chaque fichier livré (mp4, mp3, jpg) ;
  2. MÉTADONNÉES conteneur (ffmpeg -i : encoder, handler, tags) ;
  3. tags ID3 du MP3, y compris le texte de l'image APIC ;
  4. NOMS de fichiers livrés.

Sortie : verif-interdits.json + code de retour 1 si une seule occurrence est trouvée.
Le mot interdit n'est pas écrit ici : il est passé par --mot ou lu dans la variable
d'environnement MOT_INTERDIT, pour ne pas le recopier dans la documentation.
"""
from __future__ import annotations

import argparse
import io
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROD, RENDERS, COVERS, dump_json, ffmpeg

CIBLES = [
    RENDERS / "clip-gbetche-vivi-1080x1920.mp4",
    RENDERS / "teaser-10s-1080x1920.mp4",
    RENDERS / "wadjaya-gbetche-vivi.mp3",
    COVERS / "cover-01-vertical.jpg",
    COVERS / "cover-02-vertical.jpg",
    COVERS / "cover-03-carree-mp3.jpg",
]


def brut(path: Path, motif: bytes) -> int:
    return len(re.findall(motif, path.read_bytes(), flags=re.I))


def metadonnees(path: Path, motif: re.Pattern) -> list[str]:
    p = subprocess.run([ffmpeg(), "-hide_banner", "-i", str(path)],
                       capture_output=True, text=True)
    txt = p.stderr
    return [l.strip() for l in txt.splitlines() if motif.search(l)]


def tags_mp3(path: Path, motif: re.Pattern) -> list[str]:
    from mutagen.mp3 import MP3
    a = MP3(str(path))
    out = []
    for k, v in (a.tags or {}).items():
        if k.startswith("APIC"):
            # le binaire de l'image peut contenir du texte EXIF : on le scanne aussi
            if motif.search(v.data.decode("latin-1", "ignore")):
                out.append(f"{k} (octets image)")
            continue
        if motif.search(str(v)) or motif.search(k):
            out.append(f"{k}={v}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mot", default=os.environ.get("MOT_INTERDIT", ""))
    ap.add_argument("--sortie", default=str(PROD / "verif-interdits.json"))
    args = ap.parse_args()
    if not args.mot:
        print("ERREUR : aucun mot à vérifier (--mot ou MOT_INTERDIT)", file=sys.stderr)
        return 2

    motif_s = re.compile(re.escape(args.mot), re.I)
    motif_b = re.escape(args.mot.encode("utf-8"))

    rapport = {"mot_verifie": "(masqué — voir variable MOT_INTERDIT)", "date": "2026-12-06",
               "fichiers": [], "noms_interdits": [], "verdict": "conforme"}

    for f in CIBLES:
        if not f.exists():
            rapport["fichiers"].append({"fichier": f.name, "present": False})
            continue
        entree = {
            "fichier": f.name,
            "present": True,
            "taille_octets": f.stat().st_size,
            "occurrences_brutes": brut(f, motif_b),
            "metadonnees_suspectes": metadonnees(f, motif_s),
        }
        if f.suffix == ".mp3":
            entree["tags_suspects"] = tags_mp3(f, motif_s)
        rapport["fichiers"].append(entree)

    rapport["noms_interdits"] = [f.name for f in CIBLES if motif_s.search(f.name)]

    total = sum(e.get("occurrences_brutes", 0) for e in rapport["fichiers"])
    total += sum(len(e.get("metadonnees_suspectes", [])) for e in rapport["fichiers"])
    total += sum(len(e.get("tags_suspects", [])) for e in rapport["fichiers"])
    total += len(rapport["noms_interdits"])
    rapport["total_occurrences"] = total
    rapport["verdict"] = "conforme" if total == 0 else "NON conforme"

    dump_json(Path(args.sortie), rapport)
    for e in rapport["fichiers"]:
        if not e.get("present"):
            print(f"  MANQUANT   {e['fichier']}")
            continue
        print(f"  {e['fichier']:34s} brut={e['occurrences_brutes']}  "
              f"meta={len(e['metadonnees_suspectes'])}  "
              f"tags={len(e.get('tags_suspects', []))}")
    print(f"\nVERDICT : {rapport['verdict']} ({total} occurrence(s))")
    return 0 if total == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
