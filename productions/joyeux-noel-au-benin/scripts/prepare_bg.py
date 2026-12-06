# -*- coding: utf-8 -*-
"""Prépare fonds 16:9 → 1080x1920 (cover crop central) + enlargi 110% pour Ken Burns."""
from PIL import Image

def cover_crop_1080x1920(src_path):
    """Recadre central 9:16 depuis 16:9, sans étirement, puis redimensionne à 1080x1920."""
    im = Image.open(src_path).convert("RGB")
    w, h = im.size
    target_ratio = 1080/1920  # 0.5625
    src_ratio = w/h
    if src_ratio > target_ratio:
        # Trop large (paysage) : crop largeur
        new_w = int(h*target_ratio)
        x0 = (w-new_w)//2
        im = im.crop((x0, 0, x0+new_w, h))
    else:
        new_h = int(w/target_ratio)
        y0 = (h-new_h)//2
        im = im.crop((0, y0, w, y0+new_h))
    im = im.resize((1080, 1920), Image.LANCZOS)
    return im

def enlarge_110(base_1080x1920):
    """Agrandit à 110% (1188x2112) pour travelling sans bord noir. Marge 108px x, 192px y."""
    return base_1080x1920.resize((1188, 2112), Image.LANCZOS)

# 4 trajectoires (ax0,ay0)->(ax1,ay1) normalisées 0..1 sur la marge
TRAJECTORIES = [
    ((0.0, 0.02), (1.0, 0.98)),
    ((1.0, 0.02), (0.0, 0.98)),
    ((0.18, 0.98), (0.82, 0.02)),
    ((0.82, 0.98), (0.18, 0.02)),
]

def kenburns_crop(big_1188x2112, traj_idx, u):
    """u ∈ [0,1] avancement du vers. Retourne fenêtre 1080x1920."""
    (ax0, ay0), (ax1, ay1) = TRAJECTORIES[traj_idx % 4]
    ax = ax0 + (ax1-ax0)*u
    ay = ay0 + (ay1-ay0)*u
    max_x = 1188-1080  # 108
    max_y = 2112-1920  # 192
    x0 = int(ax*max_x)
    y0 = int(ay*max_y)
    return big_1188x2112.crop((x0, y0, x0+1080, y0+1920))
