#!/usr/bin/env python3
"""Scanner des credits techniques §3.4 : lit TOUS les octets des livrables,
compte les occurrences (insensible a la casse), verifie le nom du fichier
(liste blanche clip-*/teaser-*/cover-*), ecrit un rapport JSON et sort en
code 1 si une occurrence existe. Test a l'envers inclut."""
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
BUILD = BASE / "build"

MOTS_INTERDITS = [
    "techstein",
    "wolof techstein",
    "beat wê",
    "beat w",
    "prod. techstein",
    "producteur",
    "beatmaker",
    "daisky",  # nom d'artiste remplace : l'ecran porte « DSKY WTBW »
]
NOMS_AUTORISES = ("clip-", "teaser-", "cover-")


def scan_bytes(data: bytes):
    low = data.lower()
    occurrences = {}
    for mot in MOTS_INTERDITS:
        n = low.count(mot.lower().encode("utf-8", errors="ignore"))
        if n:
            occurrences[mot] = n
    return occurrences


def scan_file(path: Path):
    data = path.read_bytes()
    occ = scan_bytes(data)
    ok_nom = path.name.startswith(NOMS_AUTORISES)
    return {
        "fichier": path.name,
        "taille_octets": len(data),
        "occurrences": occ,
        "nom_fichier_autorise": ok_nom,
    }


def main():
    fichiers = [p for p in BUILD.glob("*") if p.suffix in (".mp4", ".png", ".mp3", ".gif")]
    livrables = [p for p in fichiers if p.name.startswith(NOMS_AUTORISES)]
    rapport = {"livrables": [], "test_inverse": None, "statut": "CONFORME"}
    fail = False
    for p in livrables:
        r = scan_file(p)
        rapport["livrables"].append(r)
        if r["occurrences"] or not r["nom_fichier_autorise"]:
            fail = True
    # test a l'envers : un mot REELLEMENT present doit etre trouve
    test = BUILD / "_scan_test_inverse.txt"
    test.write_text("Daïsky WTBW I'm not afraid — mot de controle techstein")
    r = scan_file(test)
    rapport["test_inverse"] = {
        "fichier": test.name,
        "occurrences_trouves": r["occurrences"],
        "fonctionne": "techstein" in r["occurrences"] and r["occurrences"]["techstein"] >= 1,
    }
    test.unlink()
    if not rapport["test_inverse"]["fonctionne"]:
        fail = True
    rapport["statut"] = "CONFORME" if not fail else "INTERDIT TROUVE"
    (BUILD / "scanner_rapport.json").write_text(json.dumps(rapport, indent=1, ensure_ascii=False))
    print(json.dumps(rapport, indent=1, ensure_ascii=False))
    sys.exit(1 if fail else 0)


if __name__ == "__main__":
    main()
