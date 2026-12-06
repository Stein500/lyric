#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01_audio_analyse.py — mesure réelle du maître + carte des vers.

Sorties :
  audio/mesures.json         durées, LUFS, LRA, crête vraie, silences
  audio/rms-fenetres.json    RMS par fenêtre de 0,5 s (énergie réelle)
  verses_map.json            contrat des vers (§4)
  lrc/lrc-lignes.json        LRC brut décodé correctement
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (AUDIO, LRC, MASTER, PROD, dump_json, ffmpeg, load_audio, master_wav,
                    rms_db, run)

# Le LRC fourni est encodé en latin-1 (accents en octets uniques), pas en UTF-8.
def read_lrc() -> list[dict]:
    txt = LRC.read_bytes().decode("latin-1")
    out = []
    for ln in txt.splitlines():
        m = re.match(r"\[(\d+):(\d+\.\d+)\](.*)", ln)
        if m:
            t = int(m.group(1)) * 60 + float(m.group(2))
            out.append({"t": round(t, 3), "txt": m.group(3)})
    out.sort(key=lambda r: r["t"])
    return out


def ebur128(path: Path) -> dict:
    p = run([ffmpeg(), "-hide_banner", "-nostats", "-i", str(path),
             "-filter_complex", "ebur128=peak=true", "-f", "null", "-"])
    tail = p.stderr[-3000:]
    def grab(label, key="I"):
        m = re.search(label + r".*?\n\s*" + key + r":\s*(-?[\d.]+)", tail, re.S)
        return float(m.group(1)) if m else None
    return {
        "lufs_integrated": grab(r"Integrated loudness"),
        "lra": grab(r"Loudness range", "LRA"),
        "true_peak_dbfs": grab(r"True peak", "Peak"),
    }


def silences(path: Path) -> list[dict]:
    p = run([ffmpeg(), "-hide_banner", "-nostats", "-i", str(path),
             "-af", "silencedetect=n=-45dB:d=0.7", "-f", "null", "-"])
    out, cur = [], None
    for ln in p.stderr.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", ln)
        if m:
            cur = {"debut": float(m.group(1))}
        m = re.search(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", ln)
        if m and cur is not None:
            cur["fin"] = float(m.group(1))
            cur["duree"] = float(m.group(2))
            out.append(cur); cur = None
    return out


def main():
    lrc = read_lrc()
    dump_json(PROD / "lrc" / "lrc-lignes.json", lrc)

    wav = master_wav()
    x, sr = load_audio()
    dur = len(x) / sr

    rms = []
    step = 0.5
    t = 0.0
    while t < dur:
        rms.append({"t": round(t, 2), "rms_db": round(rms_db(x, sr, t, t + step), 2)})
        t += step
    dump_json(AUDIO / "rms-fenetres.json", rms)

    loud = ebur128(MASTER)
    sil = silences(MASTER)

    # RMS moyen dans la fenêtre de chaque vers
    for i, row in enumerate(lrc):
        end = lrc[i + 1]["t"] if i + 1 < len(lrc) else dur
        row["fin_suivante"] = round(end, 3)
        row["rms_db"] = round(rms_db(x, sr, row["t"], min(end, row["t"] + 4.0)), 1)
        row["rms_plein_vers"] = round(rms_db(x, sr, row["t"], min(end, dur)), 1)

    mesures = {
        "fichier": str(LRC.parent.name and Path("Wadjaya - Gbètché Vivi - Treblo.ogg")),
        "duree_decodee_s": round(dur, 3),
        "echantillons": len(x),
        "sr": sr,
        "wav_cache": str(wav.relative_to(PROD)),
        "lrc_fourni_length": "02:41",
        "lrc_dernier_horodatage_s": lrc[-1]["t"],
        "silences_-45dB_0.7s": sil,
        **loud,
        "nb_vers": len(lrc),
    }
    dump_json(AUDIO / "mesures.json", mesures)
    dump_json(AUDIO / "lrc-avec-rms.json", lrc)

    # ------------------------------------------------ carte des vers
    verses = []
    for i, row in enumerate(lrc):
        end = row["fin_suivante"] if i + 1 < len(lrc) else round(dur, 3)
        verses.append({
            "i": i,
            "debut_source": row["t"],
            "fin": end if end > row["t"] else None,
            "texte_source": row["txt"],
            "texte_affiche": row["txt"].replace("cSur", "cœur"),
            "image": None,
            "scene": None,
            "disponible": row["t"] < dur,
            "reprise": False,
            "statut_controle": "a_controler",
            "rms_db_fenetre": row["rms_db"],
        })
    dump_json(PROD / "verses_map.json", verses)

    print(f"durée décodée      : {dur:.3f} s")
    print(f"LUFS intégré       : {loud['lufs_integrated']} | LRA {loud['lra']} LU | crête vraie {loud['true_peak_dbfs']} dBFS")
    print(f"silences (-45 dB)  : {len(sil)}")
    print(f"vers LRC           : {len(lrc)} (dernier à {lrc[-1]['t']} s)")


if __name__ == "__main__":
    main()
