#!/usr/bin/env python3
"""scan_credits.py — §2.4 : scanner de crédits interdits (octets, métadonnées, tags, nom).

- Compte les occurrences (insensible à la casse ET aux accents) de chaque motif interdit.
- Vérifie les métadonnées conteneur, les tags ID3 et la liste blanche de noms.
- Écrit un rapport JSON et sort en code 1 si une occurrence existe.
- TESTÉ À L'ENVERS : --self-test DSKY <fichiers> doit trouver n>0 occurrences.
"""
import json, os, subprocess, sys, unicodedata
import imageio_ffmpeg

FORBIDDEN = ["TechStein", "Wolof", "beat wê", "beatwe", "beat we"]
WHITELIST = ("clip-", "teaser-", "cover-")   # + tout *.mp3

def strip_acc(s):
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))

def norm(b):
    if isinstance(b, bytes):
        b = b.decode("utf-8", errors="ignore")
    return strip_acc(b).lower()

def meta_text(path):
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    p = subprocess.run([ff, "-hide_banner", "-i", path], capture_output=True, text=True)
    return p.stderr

def id3_text(path):
    try:
        from mutagen.id3 import ID3
        return str({k: str(v) for k, v in ID3(path).items()})
    except Exception:
        return ""

def scan_file(path, words):
    raw = norm(open(path, "rb").read())
    meta = norm(meta_text(path))
    tags = norm(id3_text(path))
    name = strip_acc(os.path.basename(path)).lower()
    res = {}
    for w in words:
        nw = strip_acc(w).lower()
        res[w] = {"octets": raw.count(nw), "metadonnees": meta.count(nw), "tags": tags.count(nw)}
    base = os.path.basename(path)
    ok_name = base.endswith(".mp3") or base.startswith(WHITELIST)
    res["_nom_fichier"] = {"liste_blanche": ok_name}
    return res

def main():
    args = sys.argv[1:]
    selftest = None
    if args and args[0] == "--self-test":
        selftest = args[1]
        args = args[2:]
    words = [selftest] if selftest else FORBIDDEN
    report = {"motifs": words, "self_test": bool(selftest), "fichiers": {}}
    total = 0
    for p in args:
        r = scan_file(p, words)
        report["fichiers"][os.path.basename(p)] = r
        for w in words:
            total += sum(r[w].values())
        print(os.path.basename(p), {w: r[w] for w in words}, "nom OK" if r["_nom_fichier"]["liste_blanche"] else "HORS LISTE BLANCHE")
    report["total_occurrences"] = total
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "SCAN-CREDITS.json")
    json.dump(report, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("rapport:", out, "| total occurrences:", total)
    if selftest:
        sys.exit(0 if total > 0 else 1)      # le test doit TROUVER quelque chose
    sys.exit(1 if total > 0 else 0)

if __name__ == "__main__":
    main()
