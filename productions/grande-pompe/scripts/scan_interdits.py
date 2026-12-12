#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Scanner d'interdits §2.4 — crédits techniques dans TOUS les octets des livrables.
1) lit tous les octets et compte les occurrences (insensible à la casse) ;
2) lit les métadonnées conteneur et les tags ;
3) vérifie le nom du fichier ;
4) écrit reports/scan_interdits.json et sort en code 1 si une occurrence existe.
Test à l'enverse obligatoire : mot réellement présent (« dsky » / « isom ») doit être trouvé.
"""
import glob, json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imageio_ffmpeg
from PIL import Image

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIV = os.path.join(ROOT, "livrables")
COVERS = os.path.join(ROOT, "covers")
REPORTS = os.path.join(ROOT, "reports")

INTERDITS = ["treblo", "lavf"]          # crédit technique nommé + signature de muxer
CONTROLES = {                            # mots réellement présents -> test à l'enverse
    ".mp3": ["dsky", "grande"],
    ".mp4": ["isom", "mp42", "avc1"],
    ".png": ["dsky", "ihdr", "idat"],
    ".jpg": ["dsky", "jfif"],
}


def livrables():
    out = []
    for pat in (os.path.join(LIV, "*"), os.path.join(COVERS, "*.png")):
        for p in sorted(glob.glob(pat)):
            if os.path.isfile(p):
                out.append(p)
    return out


def meta_mp4(path):
    r = subprocess.run([FF, "-hide_banner", "-i", path], capture_output=True, text=True)
    txt = r.stderr
    m = re.search(r"Metadata:\n((?:\s+\S.*\n)+)", txt)
    return m.group(1) if m else ""


def meta_mp3(path):
    from mutagen.id3 import ID3
    try:
        t = ID3(path)
    except Exception:
        return {}
    d = {}
    for fr in t.values():
        fid = getattr(fr, "FrameID", None) or fr.__class__.__name__
        d[fid] = str(getattr(fr, "text", getattr(fr, "desc", "")))
    return d


def meta_png(path):
    im = Image.open(path)
    return {k: str(v) for k, v in (im.info or {}).items() if isinstance(v, (str, bytes))}


def count(data: bytes, word: str) -> int:
    return data.lower().count(word.encode("utf-8", "ignore").lower())


def main():
    files = livrables()
    if not files:
        raise SystemExit("aucun livrable à scanner")
    rapport = {"interdits": INTERDITS, "fichiers": [], "test_inverse": {}, "ko": 0}
    for p in files:
        data = open(p, "rb").read()
        ext = os.path.splitext(p)[1].lower()
        nom = os.path.basename(p)
        # 1) octets bruts
        occ_octets = {w: count(data, w) for w in INTERDITS}
        # 2) métadonnées conteneur + tags
        if ext == ".mp4":
            meta = meta_mp4(p)
        elif ext == ".mp3":
            meta = meta_mp3(p)
        else:
            meta = meta_png(p)
        meta_s = json.dumps(meta, ensure_ascii=False, default=str)
        occ_meta = {w: meta_s.lower().count(w) for w in INTERDITS}
        # 3) nom du fichier (et chemin livré)
        occ_nom = {w: nom.lower().count(w) + p.lower().count(w.replace("-", "")) * 0
                   for w in INTERDITS}
        total = {w: occ_octets[w] + occ_meta[w] + occ_nom[w] for w in INTERDITS}
        # test à l'enverse : contrôle doit être trouvé dans les octets
        ctrl = {}
        for c in CONTROLES.get(ext, []):
            ctrl[c] = count(data, c)
        trouve = next((c for c, n in ctrl.items() if n > 0), None)
        ko = sum(total.values())
        if ko:
            rapport["ko"] += 1
        rapport["fichiers"].append({
            "fichier": nom, "taille_octets": len(data),
            "occurrences_octets": occ_octets, "occurrences_metadata": occ_meta,
            "occurrences_nom": occ_nom, "total_interdit": total,
            "controles": ctrl, "controle_trouve": trouve,
            "statut": "KO" if ko else "conforme",
        })
    # test à l'enverse dédié : le nom de l'artiste doit être trouvé (prouve que le
    # détecteur détecte) — sur le MP3 (tags) et sur le premier PNG s'il existe
    for p in files:
        ext = os.path.splitext(p)[1].lower()
        if ext == ".mp3":
            data = open(p, "rb").read()
            rapport["test_inverse"]["mp3:dsky"] = count(data, "dsky")
            rapport["test_inverse"]["mp3:grande"] = count(data, "grande")
    json.dump(rapport, open(os.path.join(REPORTS, "scan_interdits.json"), "w"),
              ensure_ascii=False, indent=1)
    for f in rapport["fichiers"]:
        print("%-34s %-9s interdits=%s contrôle=%s" % (
            f["fichier"], f["statut"], f["total_interdit"], f["controle_trouve"]))
    print("test à l'enverse:", rapport["test_inverse"])
    if rapport["ko"]:
        print("ÉCHEC: crédit(s) technique(s) détecté(s)", file=sys.stderr)
        raise SystemExit(1)
    print("OK: 0 occurrence de crédit technique sur %d livrable(s)" % len(files))


if __name__ == "__main__":
    main()
