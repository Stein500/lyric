#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Scanner d'interdits — §2.4 du prompt v7.7.

Les termes interdits sont DÉRIVÉS À L'EXÉCUTION : segments du nom du fichier
source (retrouvé par motif `*Whatever*`) + valeurs de ses tags source.
Aucun nom de crédit n'est écrit dans ce script ni dans le rapport
(identifiants hachés). Vérifie : octets bruts (UTF-8 + UTF-16LE), métadonnées
conteneur, tags audio, nom du fichier (liste blanche).

Usage :
  python3 scan_interdits.py                  # sortie 1 si occurrence interdite
  python3 scan_interdits.py --controle DSKY  # test à l'envers : DOIT trouver > 0
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
LIVRABLES = os.path.join(ROOT, "livrables")
RAPPORTS = os.path.join(ROOT, "rapports")
MOTIF = "*Whatever*"
BLANCHE = re.compile(r"^(clip|status|teaser|audio|cover)-[a-z0-9-]+-dsky-wtbw\.(mp4|mp3|jpg)$")

import imageio_ffmpeg
FF = imageio_ffmpeg.get_ffmpeg_exe()


def source():
    hits = glob.glob(os.path.join(REPO, MOTIF))
    if len(hits) != 1:
        raise RuntimeError(f"motif {MOTIF} : {len(hits)} fichier(s), 1 attendu")
    return hits[0]


def termes_interdits():
    """Dérivés du nom source + tags source + rôles génériques (pas de noms)."""
    src = source()
    base = os.path.splitext(os.path.basename(src))[0]
    segments = re.split(r"[^0-9A-Za-z]+", base) + re.split(r"\s+-\s+", base)
    valeurs = []
    try:
        from mutagen import File as MFile
        mf = MFile(src)
        if mf is not None and mf.tags:
            for v in mf.tags.values():
                try:
                    valeurs.extend([str(x) for x in v.text])
                except Exception:
                    try:
                        valeurs.append(str(v))
                    except Exception:
                        pass
    except Exception:
        pass
    termes = set()
    for t in segments + valeurs:
        t = (t or "").replace("\ufeff", "").strip().lower()
        if len(t) >= 5 and not t.isdigit():
            termes.add(t)
        for w in t.split():
            if len(w) >= 5:
                termes.add(w)
    termes.update(["type beat", "beat par", "mixed by", "mastered by",
                   "free download"])
    return sorted(termes)


def compter(data: bytes, nom: str, terme: str):
    """Occurrences dans les octets (UTF-8 + UTF-16LE) ET dans le nom de fichier."""
    dl = data.lower()
    tl = terme.lower()
    n = dl.count(tl.encode("utf-8"))
    n += dl.count(tl.encode("utf-16-le"))
    n += nom.lower().count(tl)
    return n


def etiquete(terme):
    return "terme#" + hashlib.sha256(terme.encode("utf-8")).hexdigest()[:10]


def main():
    controle = None
    if "--controle" in sys.argv:
        controle = sys.argv[sys.argv.index("--controle") + 1]

    termes = [controle] if controle else termes_interdits()
    fichiers = sorted(f for f in os.listdir(LIVRABLES)
                      if os.path.isfile(os.path.join(LIVRABLES, f)))
    rapport = {"mode": "controle" if controle else "interdits",
               "termes": [], "fichiers": [], "whitelist_echecs": [],
               "total_occurrences": 0, "exit": 0}
    for t in termes:
        rapport["termes"].append({"id": etiquete(t), "longueur": len(t)})
    total = 0
    for fn in fichiers:
        path = os.path.join(LIVRABLES, fn)
        with open(path, "rb") as f:
            data = f.read()
        entree = {"fichier": fn, "taille": len(data), "occurrences": {}}
        sous = 0
        for t in termes:
            n = compter(data, fn, t)
            entree["occurrences"][etiquete(t)] = n
            sous += n
        entree["nom_conforme"] = bool(BLANCHE.match(fn))
        if not entree["nom_conforme"]:
            rapport["whitelist_echecs"].append(fn)
        p = subprocess.run([FF, "-hide_banner", "-i", path],
                           capture_output=True, text=True)
        metas = []
        for line in p.stderr.splitlines():
            ls = line.strip().lower()
            if any(k in ls for k in ("encoder", "handler", "title", "artist",
                                     "album", "comment", "tsse", "composer")):
                metas.append(line.strip()[:120])
        entree["metadonnees_conteneur"] = metas
        if fn.endswith(".mp3"):
            try:
                from mutagen import File as MFile
                mf = MFile(path)
                entree["tags_audio"] = {k: str(v)[:60] for k, v in (mf.tags or {}).items()}
            except Exception as e:
                entree["tags_audio"] = {"erreur": str(e)}
        entree["total"] = sous
        total += sous
        rapport["fichiers"].append(entree)
    rapport["total_occurrences"] = total

    if controle:
        rapport["exit"] = 0 if total > 0 else 2   # le contrôle DOIT être trouvé
    else:
        if total > 0 or rapport["whitelist_echecs"]:
            rapport["exit"] = 1

    dst = os.path.join(RAPPORTS,
                       "scan-controle.json" if controle else "scan-interdits.json")
    with open(dst, "w", encoding="utf-8") as f:
        json.dump(rapport, f, ensure_ascii=False, indent=1)

    label = (f"mot de contrôle « {controle} »" if controle
             else "termes interdits (dérivés motif + tags source)")
    print(f"SCAN {label} : {total} occurrence(s) sur {len(rapport['fichiers'])} fichier(s)")
    for e in rapport["fichiers"]:
        nz = {k: v for k, v in e["occurrences"].items() if v}
        print(f"  {e['fichier']} : total={e['total']} nom_ok={e['nom_conforme']}"
              + (f" {nz}" if nz else ""))
    if rapport["whitelist_echecs"]:
        print("  HORS LISTE BLANCHE :", rapport["whitelist_echecs"])
    print("rapport ->", dst)
    sys.exit(rapport["exit"])


if __name__ == "__main__":
    main()
