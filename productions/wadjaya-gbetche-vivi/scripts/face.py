#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
face.py — détection de visage réelle (YuNet, ONNX) avec repli sur un détecteur
de peau + gradient si le modèle n'est pas disponible.

Sortie : pour chaque scène, le rectangle du visage le plus grand, en coordonnées
RELATIVES de l'image source (4:5), et la zone paroles que le cadrage doit rendre libre.
"""
from __future__ import annotations
import json
from pathlib import Path
import numpy as np

MODEL = Path(__file__).resolve().parent.parent / "models" / "face_detection_yunet_2023mar.onnx"
# cv2 5.x n'embarque pas les cascades : on utilise le paquet 4.10 installé à part si présent.
_CVOLD = "/tmp/cvold"

def detect_yunet(img_bgr):
    import cv2
    det = cv2.FaceDetectorYN.create(str(MODEL), "", (img_bgr.shape[1], img_bgr.shape[0]), 0.6, 0.3, 5000)
    _, faces = det.detect(img_bgr)
    if faces is None:
        return []
    out = []
    for f in faces:
        x, y, w, h = f[:4]
        out.append({"x": float(x), "y": float(y), "w": float(w), "h": float(h), "score": float(f[-1])})
    return out

def detect_skin_fallback(img_rgb: np.ndarray):
    """Repli : plus grande région de peau (YCbCr) — pour preuve de non-usage si besoin."""
    r, g, b = img_rgb[..., 0].astype(np.int16), img_rgb[..., 1].astype(np.int16), img_rgb[..., 2].astype(np.int16)
    cb = 128 - 0.168736 * r - 0.331264 * g + 0.5 * b
    cr = 128 + 0.5 * r - 0.418688 * g - 0.081312 * b
    mask = ((cb > 77) & (cb < 127) & (cr > 133) & (cr < 173) & (r > 60)).astype(np.uint8)
    # filtre grossier : densité par blocs de 32 px
    H, W = mask.shape
    best = None
    for y in range(0, H - 64, 32):
        for x in range(0, W - 64, 32):
            d = mask[y:y+64, x:x+64].mean()
            if best is None or d > best[0]:
                best = (d, x, y)
    if best and best[0] > 0.25:
        return [{"x": best[1], "y": best[2], "w": 64, "h": 64, "score": best[0]}]
    return []

def _charger_cv():
    import sys
    try:
        import cv2
        if not model_ok():raise ImportError
        return cv2
    except Exception:
        sys.path.insert(0, _CVOLD)
        import cv2
        return cv2


def model_ok() -> bool:
    import sys, glob
    try:
        import cv2
        _ = cv2.CascadeClassifier
        return True
    except Exception:
        return False


def detect_cascade(img_gray):
    import cv2
    path = "/tmp/cvold/cv2/data/haarcascade_frontalface_alt2.xml"
    cc = cv2.CascadeClassifier(path)
    H, W = img_gray.shape
    faces = cc.detectMultiScale(img_gray, 1.08, 6, minSize=(int(W*0.07), int(W*0.07)))
    return [{"x": float(x), "y": float(y), "w": float(w), "h": float(h), "score": 1.0} for x, y, w, h in faces]


def main():
    import cv2
    from PIL import Image
    files = ["images/ancre/ancre-01.jpg"] + sorted(str(p) for p in Path("images/scenes").glob("*.jpg"))
    out = {}
    for f in files:
        bgr = cv2.imread(f)
        H, W = bgr.shape[:2]
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
        faces = detect_yunet(bgr) if MODEL.exists() and MODEL.stat().st_size > 10000 else []
        methode = "yunet"
        if not faces:
            faces = detect_cascade(gray)
            methode = "cascade_alt2"
        if not faces:
            faces = detect_skin_fallback(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
            methode = "repli_peau"
        faces = sorted(faces, key=lambda d: d["w"] * d["h"], reverse=True)[:2]
        out[Path(f).stem] = {"methode": methode, "taille": [W, H],
                             "visages": [{"x": round(d["x"]/W, 3), "y": round(d["y"]/H, 3),
                                          "w": round(d["w"]/W, 3), "h": round(d["h"]/H, 3),
                                          "score": round(d["score"], 2)} for d in faces]}
        print(f'{Path(f).stem:10s} {methode:11s} visages={len(faces)} ' +
              " ".join(f'[{d["x"]:.0f},{d["y"]:.0f},{d["w"]:.0f},{d["h"]:.0f}]' for d in faces))
    json.dump(out, open("images/visages.json", "w"), ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
