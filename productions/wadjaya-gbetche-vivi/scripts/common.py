#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
common.py — socle partagé pour la production « Wadjaya · Gbètché Vivi » (v7.6)

Contient :
  - chemins du dossier de production ;
  - ffmpeg/ffprobe fournis par imageio-ffmpeg ;
  - décodage du maître en WAV float 48 kHz (une seule fois, mis en cache) ;
  - mesure RMS / silence par fenêtre ;
  - utilitaires de mesure de luminance et de contraste WCAG ;
  - chargement des polices gestuelles.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]      # .../productions/wadjaya-gbetche-vivi
assert (ROOT / "FICHE-PRODUCTION.md").exists(), f"mauvais ROOT: {ROOT}"
REPO = ROOT.parents[1]
# Les fichiers source sont retrouvés par motif, pas par leur nom complet :
# le nom de fichier fourni contient un crédit technique qui ne doit pas circuler
# dans les livrables ni dans la documentation de production.
def _source(suffixe: str):
    cands = sorted(REPO.glob(f"Wadjaya - Gbètché Vivi*{suffixe}"))
    if not cands:
        raise FileNotFoundError(f"aucune source *{suffixe}")
    return cands[0]

MASTER = _source(".ogg")
LRC = _source(".lrc")

PROD = ROOT
AUDIO = PROD / "audio"
IMG = PROD / "images"
COVERS = PROD / "covers"
RENDERS = PROD / "renders"
SALVES = PROD / "salves"
FONTS = PROD / "fonts"

FPS = 30
W, H = 1080, 1920

# zones sûres (v7.6 §5)
SAFE_TOP = 144
SAFE_BOTTOM = 1574
LYRICS_TOP, LYRICS_BOTTOM = 620, 1340
LYRICS_MAX_W = 740
FACE_ZONE_TOP = 560

# ---------------------------------------------------------------- ffmpeg

def ffmpeg() -> str:
    import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def probe(path: Path) -> dict:
    """ffprobe minimal : durée, taille, flux."""
    ff = ffmpeg().replace("ffmpeg-", "ffprobe-")
    if not os.path.exists(ff):
        # imageio-ffmpeg ne livre pas ffprobe : on retombe sur ffmpeg -i
        p = run([ffmpeg(), "-hide_banner", "-i", str(path)])
        return {"raw": p.stderr}
    p = run([ff, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)])
    return json.loads(p.stdout or "{}")


# ---------------------------------------------------------------- audio

def master_wav(cache: bool = True) -> Path:
    """Décode le maître en WAV PCM float 48 kHz stéréo (source intacte, dérivé local)."""
    out = AUDIO / "master-48k-s16.wav"
    if cache and out.exists():
        return out
    AUDIO.mkdir(parents=True, exist_ok=True)
    p = run([ffmpeg(), "-y", "-v", "error", "-i", str(MASTER), "-vn",
             "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(out)])
    if p.returncode != 0:
        raise RuntimeError(p.stderr[-2000:])
    return out


def load_audio() -> tuple[np.ndarray, int]:
    """Retourne (mono float32, sr) depuis le WAV mis en cache."""
    wav = master_wav()
    with wave.open(str(wav), "rb") as w:
        sr = w.getframerate()
        n = w.getnframes()
        ch = w.getnchannels()
        raw = w.readframes(n)
    a = np.frombuffer(raw, dtype=np.int16).reshape(-1, ch).astype(np.float32) / 32768.0
    return a.mean(axis=1), sr


def rms_db(x: np.ndarray, sr: int, t0: float, t1: float) -> float:
    i0, i1 = int(t0 * sr), int(min(t1, len(x) / sr) * sr)
    seg = x[max(0, i0):max(1, i1)]
    if seg.size == 0:
        return -120.0
    return float(20 * np.log10(max(1e-9, np.sqrt(np.mean(seg.astype(np.float64) ** 2)))))


# ---------------------------------------------------------------- couleur

def srgb_to_lin(v: np.ndarray | float) -> np.ndarray:
    v = np.asarray(v, dtype=np.float64) / 255.0
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)


def rel_luminance(rgb: np.ndarray) -> np.ndarray:
    """rgb: (...,3) en 0-255 -> luminance relative WCAG 0-1."""
    lin = srgb_to_lin(rgb)
    return 0.2126 * lin[..., 0] + 0.7152 * lin[..., 1] + 0.0722 * lin[..., 2]


def contrast_ratio(rgb_bg: np.ndarray, rgb_fg=np.array([246, 231, 193])) -> np.ndarray:
    l1 = rel_luminance(rgb_bg)
    l2 = float(rel_luminance(np.asarray(rgb_fg, dtype=np.float64)))
    hi = np.maximum(l1, l2)
    lo = np.minimum(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def luminance_0_255(rgb: np.ndarray) -> np.ndarray:
    """Luminance perceptuelle 0-255 (Rec.709) pour la règle de seuil du §7.2."""
    rgb = np.asarray(rgb, dtype=np.float64)
    return 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]


# ---------------------------------------------------------------- divers

def load_json(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def dump_json(p: Path, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")


def log(*a):
    print(*a, flush=True)


if __name__ == "__main__":
    print("REPO :", REPO)
    print("MASTER:", MASTER, MASTER.exists())
    print("FFMPEG:", ffmpeg())
