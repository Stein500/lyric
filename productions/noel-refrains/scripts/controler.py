#!/usr/bin/env python3
"""Contrôle réel des refrains ou des clips complets livrés.

--mode clips contrôle les fichiers clip-*.mp4 ; le mode refrains reste le défaut.
Sort en code 1 si un écart est détecté. OCR et écoute humaine restent non mesurés.
"""
import argparse
import json
import math
import re
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np

import moteur

BASE = Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
CFG = json.loads((BASE / "production.json").read_text(encoding="utf-8"))
FF = moteur.FF
W, H = CFG["formats"]["5x9"]
FPS = CFG["fps"]
F = dict(W=W, H=H, med=(900, 236), R=64)
QA_SR = 2000


def source(pattern: str) -> Path:
    found = list(RACINE.glob(pattern))
    if len(found) != 1:
        raise RuntimeError(f"Motif source non unique : {pattern}")
    return found[0]


def ff(*args: str) -> str:
    result = subprocess.run([FF, "-hide_banner", *args], capture_output=True, text=True, errors="replace")
    return result.stderr


def image(path: Path, t: float) -> np.ndarray:
    result = subprocess.run(
        [FF, "-v", "error", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        capture_output=True,
    )
    expected = W * H * 3
    if len(result.stdout) != expected:
        raise RuntimeError(f"Frame illisible à {t:.3f} s dans {path.name}")
    return np.frombuffer(result.stdout, np.uint8).reshape(H, W, 3).astype(int)


def angle_cercle(im: np.ndarray) -> float:
    """Mesure la tête de lecture dans la médaille gauche ou droite, sans indice sur l'angle."""
    best_overall = (-1.0, float("nan"))
    for cx, cy in ((900, 236), (180, 236)):
        k = F["R"] + 40
        z = im[cy - k:cy + k, cx - k:cx + k]
        red = ((z[..., 0] - z[..., 1] > 90) & (z[..., 0] - z[..., 2] > 40)).astype(np.float32)
        best = (-1.0, 0.0, 0.0)
        for size in range(42, 66, 2):
            template = np.pad(moteur.masque_coeur(size).astype(np.float32), 6)
            template /= template.max()
            _, value, _, (x, y) = cv2.minMaxLoc(cv2.matchTemplate(red, template, cv2.TM_CCOEFF_NORMED))
            candidate = (value, x + template.shape[1] / 2 - k, y + template.shape[0] / 2 - k)
            best = max(best, candidate)
        if best[0] > best_overall[0]:
            angle = (math.atan2(best[1], -best[2]) / (2 * math.pi)) % 1
            best_overall = (best[0], angle)
    return best_overall[1] if best_overall[0] > .6 else float("nan")


def lire_pcm(path: Path) -> np.ndarray:
    result = subprocess.run(
        [FF, "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(QA_SR), "-f", "s16le", "-"],
        capture_output=True, check=True,
    )
    return np.frombuffer(result.stdout, np.int16).astype(float)


def decoded_duration(song: dict) -> float:
    """Durée du maître décodé à 48 kHz, sans lire les tags du conteneur."""
    result = subprocess.run(
        [FF, "-v", "error", "-i", str(source(song["source_audio_pattern"])),
         "-ar", "48000", "-ac", "2", "-f", "s16le", "-"],
        capture_output=True, check=True,
    )
    return len(result.stdout) / (4 * 48000)


def comparer_son(song: dict, video: Path, duration: float, start: float | None = None,
                 audio_duration: float | None = None) -> dict:
    master = lire_pcm(source(song["source_audio_pattern"]))
    clip = lire_pcm(video)
    refrain_mode = start is None
    if refrain_mode:
        start = song["refrain"]["debut"]
        audio_duration = song["refrain"]["fin"] - song["refrain"]["debut"]
    master = master[round(start * QA_SR):]
    if audio_duration is None:
        audio_duration = duration
    if refrain_mode:
        times = [1.0, 5.0] if duration > 10 else [.5, 2.0]
    else:
        candidates = [1.0, 5.0, 30.0, 60.0, 90.0, 120.0]
        times = sorted({t for t in candidates if t + 2 <= audio_duration})
    worst = (2.0, 0)
    valid = 0
    for t in times:
        x = clip[int(t * QA_SR):int((t + 2) * QA_SR)]
        if len(x) != 2 * QA_SR or float(np.std(x)) < 1e-5:
            continue
        best = (-1.0, 0)
        for delta in range(-200, 201):
            i = int(t * QA_SR) + delta
            y = master[i:i + len(x)]
            if len(y) != len(x) or float(np.std(y)) < 1e-5:
                continue
            value = float(np.corrcoef(x, y)[0, 1])
            if math.isfinite(value) and value > best[0]:
                best = (value, delta)
        if best[0] >= 0:
            valid += 1
            worst = min(worst, best)
    return {
        "correlation": round(worst[0], 4) if valid else 0.0,
        "decalage_ms": round(-worst[1] / QA_SR * 1000, 2) if valid else None,
        "fenetres_valides": valid,
        "methode": f"corrélation à {QA_SR} Hz, fenêtres de 2 s, décalage ±100 ms",
    }


def number(pattern: str, text: str, default=None):
    match = re.search(pattern, text)
    return float(match.group(1)) if match else default


def control_video(song: dict, mode: str = "refrains") -> dict:
    slug = song["slug"]
    is_full = mode == "clips"
    prefix = "clip" if is_full else "refrain"
    path = BASE / "livrables" / f"{prefix}-{slug}-5x9.mp4"
    if not path.exists():
        return {"fichier": path.name, "conforme": False, "erreur": "livrable absent"}
    data = path.read_bytes()
    info = ff("-i", str(path))
    dimensions = re.search(r", (\d{3,4})x(\d{3,4})", info)
    w, h = map(int, dimensions.groups()) if dimensions else (0, 0)
    audio_duration = decoded_duration(song) if is_full else song["refrain"]["fin"] - song["refrain"]["debut"]
    expected_duration = audio_duration + (float(CFG.get("clip_outro_seconds", 5.0)) if is_full else 0)
    expected_n = math.ceil(expected_duration * FPS - 1e-6)
    full = ff("-i", str(path), "-vf", "blackdetect=d=0.05:pix_th=0.10,freezedetect=n=-70dB:d=0.5", "-af", "ebur128=peak=true", "-f", "null", "-")
    strict = ff("-i", str(path), "-an", "-vf", "blackdetect=d=0.05:pic_th=0.98:pix_th=0.10,freezedetect", "-f", "null", "-")
    frames = re.findall(r"frame=\s*(\d+)", full)
    n = int(frames[-1]) if frames else 0
    summary = full[full.rfind("Summary:"):]
    metadata = [line.strip() for line in info.splitlines() if re.match(r"\s+(encoder|title|artist|album|comment|handler_name)\s*:", line)]
    duration = n / FPS
    circle = []
    if is_full:
        circle_times = [5.0, 30.0, 60.0, 90.0, 120.0]
    else:
        circle_times = [2.5, 5.0, 10.0, 15.0] if duration > 16 else [1.0, 3.0, 5.0, 8.0]
    for t in circle_times:
        if t >= duration:
            continue
        expected = min(1.0, t / duration)
        measured = angle_cercle(image(path, t))
        circle.append({"t": t, "attendu": round(expected, 3), "mesure": round(measured, 3) if math.isfinite(measured) else None})
    sound = comparer_son(song, path, duration, start=0.0 if is_full else None, audio_duration=audio_duration)
    readability_path = BASE / (f"qa/lisibilite-clip-{slug}.json" if is_full else f"qa/lisibilite-{slug}.json")
    readability = json.loads(readability_path.read_text(encoding="utf-8")) if readability_path.exists() else {}
    collisions = readability.get("medaille_touche_visage", [])
    row = {
        "fichier": path.name,
        "kind": "clip_complet" if is_full else "refrain_seul",
        "audio_duree_decodee": round(audio_duration, 6),
        "duree_attendue": round(expected_duration, 6),
        "octets": len(data),
        "dimensions": f"{w}x{h}",
        "images": n,
        "images_attendues": expected_n,
        "duree": round(duration, 3),
        "codec": re.findall(r"(?:Video|Audio): (\w+)", info)[:2],
        "cadence": number(r"([\d.]+) fps", info),
        "couleur_bt709": bool(re.search(r"\(tv, bt709[,)]", info)),
        "metadonnees": metadata,
        "faststart": data.find(b"moov") < data.find(b"mdat"),
        "noir_pix010": full.count("black_start"),
        "noir_pic098": strict.count("black_start"),
        "gels_70dB": full.count("freeze_start"),
        "gels_defaut": strict.count("freeze_start"),
        "lufs": number(r"I:\s+(-?[\d.]+)", summary),
        "lra": number(r"LRA:\s+([\d.]+)", summary),
        "crete_vraie": number(r"Peak:\s+(-?[\d.]+)", summary),
        "cercle": circle,
        "son": sound,
        "medaille_touche_visage": collisions,
        "ocr": "non mesuré",
        "ecoute_humaine": "non mesurée",
    }
    circle_ok = bool(circle) and all(
        item["mesure"] is not None and abs((item["attendu"] - item["mesure"] + .5) % 1 - .5) <= .025
        for item in circle
    )
    row["conforme"] = bool(
        (w, h, n) == (W, H, expected_n)
        and row["cadence"] == FPS
        and row["codec"] == ["h264", "aac"]
        and row["couleur_bt709"]
        and row["faststart"]
        and not metadata
        and not row["noir_pix010"]
        and not row["noir_pic098"]
        and not row["gels_70dB"]
        and circle_ok
        and sound["correlation"] > .95
        and sound["decalage_ms"] is not None
        and abs(sound["decalage_ms"]) <= 50
        and not collisions
    )
    return row


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["refrains", "clips"], default="refrains")
    args = parser.parse_args()
    report = {song["slug"]: control_video(song, args.mode) for song in CFG["songs"]}
    (BASE / "qa").mkdir(exist_ok=True)
    output = BASE / "qa" / ("controle-clips.json" if args.mode == "clips" else "controle.json")
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    failed = any(not row.get("conforme") for row in report.values())
    print("CONTROLE", "ECHEC" if failed else "REUSSI")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
