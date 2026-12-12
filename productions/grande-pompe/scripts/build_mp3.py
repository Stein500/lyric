#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MP3 propre depuis le maître — aucun tag recopié, aucun crédit technique.
Étapes : ffmpeg (-map_metadata -1) puis effacement total des frames ID3 avec mutagen,
réécriture de SEULEMENT titre / artiste / album / pochette carrée APIC.
Relire tous les tags après écriture et consigner la liste exacte.
"""
import glob, json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import imageio_ffmpeg
from mutagen.id3 import ID3, TIT2, TPE1, TALB, APIC, ID3NoHeaderError
from mutagen.mp3 import MP3

FF = imageio_ffmpeg.get_ffmpeg_exe()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIV = os.path.join(ROOT, "livrables")
REPORTS = os.path.join(ROOT, "reports")
os.makedirs(LIV, exist_ok=True)
os.makedirs(REPORTS, exist_ok=True)
OUT = os.path.join(LIV, "mp3-grande-pompe.mp3")
COVER = os.path.join(ROOT, "covers", "cover-square.png")


def master():
    hits = [p for p in glob.glob(os.path.join(ROOT, "..", "..", "Grande Pompe*"))
            if p.lower().endswith((".ogg", ".mp3", ".m4a"))]
    if len(hits) != 1:
        raise SystemExit("motif maître ambigu: %r" % hits)
    return hits[0]


def main():
    if not os.path.exists(COVER):
        raise SystemExit("cover carrée manquante: " + COVER)
    # 1) encodage depuis le maître, métadonnées zapées à la source
    cmd = [FF, "-y", "-hide_banner", "-i", master(), "-vn",
           "-map_metadata", "-1", "-map_chapters", "-1",
           "-c:a", "libmp3lame", "-b:a", "320k", "-ar", "48000", "-ac", "2",
           "-write_xing", "1", OUT]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-2000:], file=sys.stderr)
        raise SystemExit("échec encodage mp3")

    # 2) effacement total des frames ID3 (si un header existe) puis réécriture stricte
    try:
        ID3(OUT).delete()
    except ID3NoHeaderError:
        pass
    tags = ID3()   # table vide en mémoire : l'encodage propre n'a laissé aucun header
    tags.add(TIT2(encoding=3, text="Grande Pompe"))
    tags.add(TPE1(encoding=3, text="DSKY"))
    tags.add(TALB(encoding=3, text="Grande Pompe"))
    with open(COVER, "rb") as f:
        tags.add(APIC(encoding=3, mime="image/png", type=3,
                      desc="Cover", data=f.read()))
    tags.save(OUT, v2_version=3)

    # 3) relire TOUS les tags après écriture et consigner la liste exacte
    t = ID3(OUT)
    frames = {}
    for fr in t.values():
        fid = getattr(fr, "FrameID", None) or fr.__class__.__name__
        val = getattr(fr, "text", None) or getattr(fr, "desc", None) or ""
        frames[fid] = str(val)
    lst = sorted(frames)
    audio = MP3(OUT)
    rapport = {
        "fichier": os.path.basename(OUT),
        "duree_s": round(audio.info.length, 3),
        "bitrate": audio.info.bitrate,
        "sample_rate": audio.info.sample_rate,
        "channels": audio.info.channels,
        "frames_id3_apres_ecriture": lst,
        "valeurs": frames,
        "nb_apic": lst.count("APIC"),
        "apic_poids_octets": len(t.getall("APIC")[0].data) if t.getall("APIC") else 0,
    }
    json.dump(rapport, open(os.path.join(REPORTS, "mp3_tags.json"), "w"),
              ensure_ascii=False, indent=1)
    print("MP3 OK:", OUT)
    print("frames ID3:", lst)
    print("durée: %.3fs, %d b/s, %d Hz, APIC %d octets"
          % (rapport["duree_s"], rapport["bitrate"], rapport["sample_rate"],
             rapport["apic_poids_octets"]))


if __name__ == "__main__":
    main()
