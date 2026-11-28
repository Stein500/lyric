#!/usr/bin/env python3
"""
Génère le MP3 livrable (48 kHz, stéréo, CBR 320 kb/s, loudnorm 2 passes linéaires I=-14 TP=-1.5 LRA=11)
avec suppression totale des métadonnées Suno/source, écriture de tags ID3 propres confirmés et APIC 1080x1080.
"""
import json
import os
import re
import subprocess
import imageio_ffmpeg
from mutagen.id3 import ID3, TIT2, TPE1, TPE2, TALB, TRCK, TCON, TDRC, USLT, APIC, error as ID3Error

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
PROD = os.path.join(ROOT, "productions/je-suis-une-bete")
AUDIO_MASTER = os.path.join(ROOT, "Bête - Daïsky.mp3")
LRC_PATH = os.path.join(ROOT, "Je suis une bête.txt")
LIVRABLES_DIR = os.path.join(PROD, "livrables")
COVER_SQ = os.path.join(LIVRABLES_DIR, "cover_square_1080x1080.jpg")
OUT_MP3 = os.path.join(LIVRABLES_DIR, "Je_suis_une_bete_Daïsky_WTBW.mp3")


def clean_lyrics_from_lrc(path):
    lines = []
    with open(path, "r", encoding="utf-8") as f:
        for raw in f:
            s = raw.strip()
            if not s or s.startswith("[length:"):
                continue
            s = re.sub(r"^\[\d+:\d+\.\d+\]", "", s).strip()
            if s:
                lines.append(s)
    return "\n".join(lines)


def main():
    if not os.path.isfile(COVER_SQ):
        raise FileNotFoundError(f"Pochette carrée manquante: {COVER_SQ} (générer les covers d'abord)")

    ff = imageio_ffmpeg.get_ffmpeg_exe()
    # Passe 1 loudnorm
    p1 = subprocess.run([
        ff, "-i", AUDIO_MASTER,
        "-vn", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", "-"
    ], capture_output=True, text=True, check=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S)
    if not m:
        raise RuntimeError("Impossible de parser le JSON loudnorm passe 1")
    stats = json.loads(m.group(0))
    print("Loudnorm pass 1:", json.dumps(stats))

    # Passe 2 loudnorm linéaire -> MP3 48kHz stéréo CBR 320k, -vn, -map_metadata -1
    af2 = (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:linear=true:print_format=json"
    )
    p2 = subprocess.run([
        ff, "-y", "-i", AUDIO_MASTER,
        "-vn", "-map_metadata", "-1",
        "-af", af2,
        "-ar", "48000", "-ac", "2",
        "-c:a", "libmp3lame", "-b:a", "320k", "-write_id3v2", "0",
        OUT_MP3
    ], capture_output=True, text=True, check=True)
    m2 = re.search(r"\{[^{}]*\"output_i\"[^{}]*\}", p2.stderr, re.S)
    if m2:
        print("Loudnorm pass 2:", m2.group(0))

    # Écriture propre des tags ID3v2.3 confirmés + APIC 1080x1080
    tags = ID3()
    tags.add(TIT2(encoding=3, text="Je suis une bête"))
    tags.add(TPE1(encoding=3, text="Daïsky"))
    tags.add(TPE2(encoding=3, text="Daïsky Prod"))
    tags.add(TALB(encoding=3, text="Succeed"))
    tags.add(TRCK(encoding=3, text="20"))
    tags.add(TCON(encoding=3, text="Pop"))
    tags.add(TDRC(encoding=3, text="2026"))
    tags.add(USLT(encoding=3, lang="fra", desc="Paroles", text=clean_lyrics_from_lrc(LRC_PATH)))
    with open(COVER_SQ, "rb") as imgf:
        tags.add(APIC(encoding=3, mime="image/jpeg", type=3, desc="Cover", data=imgf.read()))
    tags.save(OUT_MP3, v2_version=3)

    # Relecture stricte de tous les tags
    verify = ID3(OUT_MP3)
    print("ID3 keys written:", list(verify.keys()))
    for k in verify.keys():
        if k.startswith("APIC"):
            ap = verify[k]
            print(f"  {k}: mime={ap.mime} bytes={len(ap.data)}")
        elif k.startswith("USLT"):
            print(f"  {k}: {len(verify[k].text.splitlines())} lignes")
        else:
            print(f"  {k}: {verify[k].text}")


if __name__ == "__main__":
    main()
