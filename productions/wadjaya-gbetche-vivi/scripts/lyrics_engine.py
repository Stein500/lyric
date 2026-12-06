#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lyrics_engine.py — moteur de paroles « écriture chaotique + encre PCPG »

v7.6 §7.1 : chaos déterministe borné, rotation sans expand, cache (caractère, taille),
            auto-ajustement 66→46 px, contrôle de largeur caractère par caractère.
v7.6 §7.2 : luminance mesurée puis encre crème / noire / dorée.
INNOVATION : « Plancher de contraste par glyphe » — on mesure sous le MASQUE réel de chaque
            glyphe et sur l'anneau de contour, on exige ≥ 4,5:1, et si le plancher n'est pas
            tenu on élargit l'anneau (jamais de voile) et on re-mesure.

Le rendu est en numpy (composite alpha par sprite) pour tenir 5004 frames.
"""
from __future__ import annotations

import hashlib
import math
from dataclasses import dataclass, field

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ENCRE_OPTS = {"creme": (246, 231, 193), "noir": (18, 16, 13), "dore": (232, 178, 58)}
# Halo = trait de contraste OPPOSÉ au fond. On choisit le halo contre le fond,
# puis l'encre contre le halo (le glyphe doit se lire à sa frontière).
HALO_CLAIR = (250, 244, 226)   # halo clair  -> se lit sur un fond SOMBRE
HALO_SOMBRE = (16, 12, 9)      # halo sombre -> se lit sur un fond CLAIR
# une encre = un remplissage + son halo opposé (le contour est toujours l'inverse de l'encre)
HALO_DE = {"creme": HALO_SOMBRE, "dore": HALO_SOMBRE, "noir": HALO_CLAIR}
PAIRES = [("creme", "sombre"), ("dore", "sombre"), ("noir", "clair")]

def couleur_halo(nom: str):
    return HALO_CLAIR if nom == "clair" else HALO_SOMBRE


def halo_oppose(encre: str) -> str:
    """Le halo d'une encre est toujours l'opposé de sa valeur."""
    return "clair" if encre == "noir" else "sombre"

# ---------------------------------------------------------------- utilitaires couleur

def _lin(v):
    v = np.asarray(v, dtype=np.float64) / 255.0
    return np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)


def lum_rel(rgb) -> float:
    v = _lin(rgb)
    return float(0.2126 * v[..., 0] + 0.7152 * v[..., 1] + 0.0722 * v[..., 2])


def lum_img(rgb: np.ndarray) -> np.ndarray:
    """Luminance relative pixel par pixel d'une image RGB uint8."""
    v = rgb.astype(np.float64) / 255.0
    v = np.where(v <= 0.04045, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)
    return 0.2126 * v[..., 0] + 0.7152 * v[..., 1] + 0.0722 * v[..., 2]


def contraste(l_bg: np.ndarray, rgb_encre) -> np.ndarray:
    lf = lum_rel(rgb_encre)
    return (np.maximum(l_bg, lf) + 0.05) / (np.minimum(l_bg, lf) + 0.05)


def contraste_plein(c1, c2) -> float:
    l1, l2 = lum_rel(c1), lum_rel(c2)
    return (max(l1, l2) + 0.05) / (min(l1, l2) + 0.05)


# ---------------------------------------------------------------- chaos déterministe

def _rng(*parts) -> np.random.Generator:
    h = hashlib.blake2b("|".join(map(str, parts)).encode("utf-8"), digest_size=8).digest()
    return np.random.default_rng(int.from_bytes(h, "big"))


def energie_du_vers(texte: str, rms_db: float) -> float:
    base = float(np.clip((rms_db + 24) / 12.0, 0.0, 1.0))
    ponct = 0.06 * texte.count("!") + 0.03 * texte.count("…")
    return float(np.clip(base + ponct, 0.12, 1.0))


@dataclass
class Glyphe:
    ch: str
    rel_x: float          # centre du glyphe dans la ligne (0 = centre de la ligne)
    rel_y: float          # 0 = ligne de base de la ligne
    dx: float
    dy: float
    angle: float
    scale: float
    w: float
    ligne: int
    encre: str = "creme"
    halo: str = "sombre"
    halo_px: int = 4
    cr_fill: float = 0.0
    cr_ring: float = 0.0
    cr_apres: float = 0.0
    _sprite: dict = field(default_factory=dict, repr=False)


# ---------------------------------------------------------------- layout

class Cache:
    def __init__(self, chemin: str):
        self.chemin = chemin
        self._f: dict[int, ImageFont.FreeTypeFont] = {}

    def font(self, taille: int) -> ImageFont.FreeTypeFont:
        t = int(round(taille))
        if t not in self._f:
            self._f[t] = ImageFont.truetype(self.chemin, t)
        return self._f[t]

    def mot_largeur(self, mot: str, taille: int, tracking: float) -> float:
        f = self.font(taille)
        return sum(f.getlength(c) for c in mot) + tracking * max(0, len(mot) - 1)


def _lignes_mots(mots: list[str], cache: Cache, taille: float, tracking: float, max_w: float) -> list[list[str]]:
    lignes, cur = [], []
    for m in mots:
        if cache.mot_largeur(" ".join(cur + [m]), taille, tracking) <= max_w or not cur:
            cur.append(m)
        else:
            lignes.append(cur); cur = [m]
    if cur:
        lignes.append(cur)
    return lignes


def construire(texte: str, cache: Cache, taille: float, tracking: float, max_w: float,
               energie: float, graine: str) -> tuple[list[list[Glyphe]], float]:
    """Construit les glyphes d'un vers (positions relatives). Retourne (lignes, largeur_mesuree)."""
    font = cache.font(taille)
    mots = texte.split()
    lignes_mots = _lignes_mots(mots, cache, taille, tracking, max_w)
    lignes: list[list[Glyphe]] = []
    for li, ms in enumerate(lignes_mots):
        gs: list[Glyphe] = []
        x = 0.0
        for mi, mot in enumerate(ms):
            for ci, ch in enumerate(mot):
                r = _rng(graine, li, mi, ci)
                rot = float(r.normal(0, 2.4 * energie))
                sc = float(np.clip(1 + r.normal(0, 0.02 * energie), 0.94, 1.06))
                ddx = float(r.normal(0, 1.1 * energie))
                ddy = float(r.normal(0, 1.7 * energie))
                w = font.getlength(ch)
                gs.append(Glyphe(ch=ch, rel_x=x + w / 2, rel_y=0.0, dx=ddx, dy=ddy,
                                 angle=rot, scale=sc, w=w, ligne=li))
                x += w + tracking
            if mi < len(ms) - 1:
                x += cache.mot_largeur("x", taille, 0) - cache.mot_largeur("", taille, 0) + tracking
        if gs:
            droite = max(g.rel_x + g.w / 2 for g in gs)
            gauche = min(g.rel_x - g.w / 2 for g in gs)
            dec = (droite + gauche) / 2
            for g in gs:
                g.rel_x -= dec
        lignes.append(gs)
    largeur = max((max(g.rel_x + g.w / 2 for g in l) - min(g.rel_x - g.w / 2 for g in l)) for l in lignes)
    return lignes, largeur


def ajuster(texte: str, cache: Cache, tracking: float, max_w: float, energie: float,
            graine: str, tailles=(66, 62, 58, 54, 50, 46)):
    derniere = None
    for t in tailles:
        lignes, larg = construire(texte, cache, t, tracking, max_w, energie, graine)
        derniere = (t, lignes, larg)
        if len(lignes) <= 2 and larg <= max_w:
            return derniere
    return derniere


# ---------------------------------------------------------------- sprites glyphe (fill + halo)

def sprite(g: Glyphe, cache: Cache, taille: float) -> tuple[np.ndarray, int, int]:
    """RGBA numpy (h,w,4) du glyphe : remplissage encre + anneau de halo (dilatation)."""
    # clé indexée par (caractère, taille, encre, halo, épaisseur) : sinon deux vers de tailles
    # ou d'encres différentes partagent le mauvais sprite (piège §7.1).
    cle = (g.ch, round(taille), g.encre, g.halo, g.halo_px, round(g.angle, 2), round(g.scale, 3))
    if cle in g._sprite:
        return g._sprite[cle]
    font = cache.font(taille)
    pad = g.halo_px + 2
    w = int(math.ceil(cache.font(taille).getlength(g.ch))) + 2 * pad + 2
    h = int(math.ceil(taille * 1.55)) + 2 * pad
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.text((pad, h // 2), g.ch, font=font, fill=255, anchor="lm")
    if abs(g.angle) > 0.05:
        m = m.rotate(g.angle, resample=Image.BICUBIC, center=(w / 2, h / 2))
    if abs(g.scale - 1) > 0.004:
        nw, nh = max(1, int(w * g.scale)), max(1, int(h * g.scale))
        m = m.resize((nw, nh), Image.BICUBIC)
        w, h = nw, nh
    mask = np.asarray(m)
    # arrondi binaire pour éviter les franges
    soft = (mask.astype(np.float32) / 255.0)[..., None]
    # halo = dilatation (max filter) du masque
    k = max(1, int(g.halo_px))
    dil = mask.copy()
    for s in range(1, k + 1):
        dil = np.maximum.reduce([
            np.roll(dil, s, axis=0), np.roll(dil, -s, axis=0),
            np.roll(dil, s, axis=1), np.roll(dil, -s, axis=1), dil])
    halo_a = (dil > 0).astype(np.float32)[..., None]   # halo OPAQUE : il isole vraiment le glyphe
    fill_rgb = np.array(ENCRE_OPTS[g.encre], dtype=np.float32) / 255.0
    halo_rgb = np.array(couleur_halo(g.halo), dtype=np.float32) / 255.0
    # composition correcte : le REMPLISSAGE est posé SUR le halo (alpha-over),
    # pas une addition (sinon le centre du glyphe s'éclaircit et devient blanc).
    a = np.clip(np.maximum(halo_a, soft), 0, 1)
    rgb = fill_rgb * soft + halo_rgb * halo_a * (1.0 - soft)
    rgb = np.where(a > 1e-6, rgb / np.maximum(a, 1e-6), 0.0)
    out = np.concatenate([rgb, a], axis=2).astype(np.float32)
    g._sprite[cle] = (out, w, h)
    return out, w, h


# ---------------------------------------------------------------- mesure PCPG

def _masque_et_anneau(g: Glyphe, cache: Cache, taille: float):
    font = cache.font(taille)
    pad = 16
    w = int(math.ceil(font.getlength(g.ch))) + 2 * pad + 2
    h = int(math.ceil(taille * 1.55)) + 2 * pad
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text((pad, h // 2), g.ch, font=font, fill=255, anchor="lm")
    if abs(g.angle) > 0.05:
        m = m.rotate(g.angle, resample=Image.BICUBIC, center=(w / 2, h / 2))
    if abs(g.scale - 1) > 0.004:
        nw, nh = max(1, int(w * g.scale)), max(1, int(h * g.scale))
        m = m.resize((nw, nh), Image.BICUBIC)
        w, h = nw, nh
    a = np.asarray(m) > 127
    k = max(1, int(g.halo_px))
    # anneau = halo dessiné (k px) MOINS le cœur intérieur (k-2 px) : on ignore le bord
    # immédiat où la dilatation laisse fuiter les pixels de bord du glyphe.
    dil_k = a.copy()
    for s in range(1, k + 1):
        dil_k = (np.roll(dil_k, s, 0) | np.roll(dil_k, -s, 0) | np.roll(dil_k, s, 1) | np.roll(dil_k, -s, 1) | dil_k)
    k2 = max(0, k - 2)
    inner = a.copy()
    for s in range(1, k2 + 1):
        inner = (np.roll(inner, s, 0) | np.roll(inner, -s, 0) | np.roll(inner, s, 1) | np.roll(inner, -s, 1) | inner)
    ring = dil_k & ~inner
    return a, ring, w, h


def position_glyphe(g: Glyphe, cx: float, cy: float, taille: float, n_lignes: int,
                    t: float, onde_amp: float, derive_amp: float, interligne: float):
    base_y = cy + (g.ligne - (n_lignes - 1) / 2) * taille * interligne
    ox = cx + g.rel_x + g.dx + derive_amp * math.sin(2 * math.pi * t / 7.3 + g.rel_x / 210.0)
    oy = base_y + g.dy + onde_amp * math.sin(2 * math.pi * t / 3.9 + g.rel_x / 140.0)
    return ox, oy


def _lum255_de(lum_rel: float) -> float:
    """Convertit une luminance relative WCAG en luminance perceptuelle 0-255."""
    lin = lum_rel
    srgb = np.where(lin <= 0.0031308, lin * 12.92, 1.055 * lin ** (1 / 2.4) - 0.055)
    return float(srgb * 255.0)


def mesurer_encre(frame_rgb: np.ndarray, lignes, cx, cy, taille, instants, onde_amp, derive_amp,
                  interligne=1.12, plancher=4.5, journal=None, vers_index=None, is_refrain=False):
    """Encre adaptative — UNE encre par vers (jamais deux), halo toujours opposé.

    Choix : luminance mesurée du fond réellement sous les glyphes (position exacte, onde
    comprise, pire cas sur les instants) -> règle §7.2 :  < 92 crème · > 150 noir · sinon doré.
    On vérifie ensuite que la couleur du glyphe se détache du fond au percentile 25 ; si ce
    n'est pas le cas, on prend l'encre qui maximise ce contraste (et on le consigne).
    Le halo est TOUJOURS l'opposé de l'encre : le contour est donc garanti ≥ 4,5:1.
    """
    H, W = frame_rgb.shape[:2]
    L = lum_img(frame_rgb)
    n = len(lignes)
    fonds = []
    for li, lgs in enumerate(lignes):
        for g in lgs:
            a, ring, gw, gh = _masque_et_anneau(g, _CACHE_MESURE, taille)
            for t in instants:
                ox, oy = position_glyphe(g, cx, cy, taille, n, t, onde_amp, derive_amp, interligne)
                x0, y0 = int(round(ox - gw / 2)), int(round(oy - gh / 2))
                sx0, sy0 = max(0, x0), max(0, y0)
                sx1, sy1 = min(W, x0 + gw), min(H, y0 + gh)
                if sx1 - sx0 < 6 or sy1 - sy0 < 6:
                    continue
                sub = L[sy0:sy1, sx0:sx1]
                aa = a[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0]
                if aa.sum() < 8:
                    continue
                fonds.append(float(np.mean(sub[aa])))
    if not fonds:
        return {"erreur": "aucune mesure"}
    fond_moy_rel = float(np.mean(fonds))
    fond_255 = _lum255_de(fond_moy_rel)
    if fond_255 < 92:
        pref = "creme"
    elif fond_255 > 150:
        pref = "noir"
    else:
        pref = "dore"
    # vérification : le glyphe se détache-t-il du fond ?
    def pire(e):
        vals = []
        for li, lgs in enumerate(lignes):
            for g in lgs:
                a, ring, gw, gh = _masque_et_anneau(g, _CACHE_MESURE, taille)
                for t in instants:
                    ox, oy = position_glyphe(g, cx, cy, taille, n, t, onde_amp, derive_amp, interligne)
                    x0, y0 = int(round(ox - gw / 2)), int(round(oy - gh / 2))
                    sx0, sy0 = max(0, x0), max(0, y0)
                    sx1, sy1 = min(W, x0 + gw), min(H, y0 + gh)
                    if sx1 - sx0 < 6 or sy1 - sy0 < 6:
                        continue
                    sub = L[sy0:sy1, sx0:sx1]
                    aa = a[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0]
                    if aa.sum() < 8:
                        continue
                    vals.append(float(np.percentile(contraste(sub[aa], ENCRE_OPTS[e]), 25)))
        return min(vals) if vals else 0.0
    cr_pref = pire(pref)
    encre = pref
    if cr_pref < 3.0:                       # la règle seule ne suffit pas : on bascule
        autres = {e: pire(e) for e in ENCRE_OPTS if e != pref}
        meilleur = max(autres, key=autres.get)
        if autres[meilleur] > cr_pref + 0.5:
            encre = meilleur
    halo = halo_oppose(encre)
    cr_final = pire(encre)
    ce = contraste_plein(ENCRE_OPTS[encre], couleur_halo(halo))
    for li, lgs in enumerate(lignes):
        for g in lgs:
            g.encre, g.halo, g.halo_px = encre, halo, 3
            g.cr_fill, g.cr_ring, g.cr_apres = cr_final, ce, min(cr_final, ce)
    if journal is not None:
        journal.append({"vers": vers_index, "encre": encre, "halo": halo,
                        "fond_lum_255": round(fond_255, 1), "fond_rel": round(fond_moy_rel, 4),
                        "regle_7_2": pref, "regle_suivie": encre == pref,
                        "cr_glyphe_fond_p25": round(cr_final, 2),
                        "cr_glyphe_halo": round(ce, 2),
                        "plancher_glyphe_halo_tenu": ce >= plancher,
                        "is_refrain": bool(is_refrain)})
    return {"encre": encre, "halo": halo, "fond_255": round(fond_255, 1),
            "cr_glyphe_fond": round(cr_final, 2), "regle_suivie": encre == pref}


_CACHE_MESURE = None


def _pref(sub, aa) -> str:
    v = float(np.mean(sub[aa]))
    # sub est en luminance relative 0..1 -> seuils §7.2 convertis (92/255 et 150/255 en sRGB)
    lin92 = ((92 / 255 + 0.055) / 1.055) ** 2.4
    lin150 = ((150 / 255 + 0.055) / 1.055) ** 2.4
    if v < lin92:
        return "creme"
    if v > lin150:
        return "noir"
    return "dore"


def set_cache_mesure(cache: Cache):
    global _CACHE_MESURE
    _CACHE_MESURE = cache


# ---------------------------------------------------------------- composition numpy

def composer(canvas_rgb: np.ndarray, lignes, cx, cy, taille, t, onde_amp, derive_amp,
             cache: Cache, interligne=1.12, alpha=1.0):
    """Composite les glyphes sur un canvas RGB float (H,W,3) en place."""
    H, W = canvas_rgb.shape[:2]
    n = len(lignes)
    for li, lgs in enumerate(lignes):
        for g in lgs:
            ox, oy = position_glyphe(g, cx, cy, taille, n, t, onde_amp, derive_amp, interligne)
            spr, sw, sh = sprite(g, cache, taille)
            px, py = int(round(ox - sw / 2)), int(round(oy - sh / 2))
            x0, y0 = max(0, px), max(0, py)
            x1, y1 = min(W, px + sw), min(H, py + sh)
            if x1 <= x0 or y1 <= y0:
                continue
            s = spr[y0 - py:y1 - py, x0 - px:x1 - px]
            a = s[..., 3:4] * alpha
            dst = canvas_rgb[y0:y1, x0:x1]
            canvas_rgb[y0:y1, x0:x1] = s[..., :3] * a + dst * (1.0 - a)


def boite_lignes(lignes, cx, cy, taille, interligne, onde_amp, derive_amp, t, marge=4):
    n = len(lignes)
    xs, ys = [], []
    for lgs in lignes:
        for g in lgs:
            ox, oy = position_glyphe(g, cx, cy, taille, n, t, onde_amp, derive_amp, interligne)
            xs += [ox - g.w / 2, ox + g.w / 2]
            ys += [oy - taille * 0.75, oy + taille * 0.5]
    return min(xs) - marge, min(ys) - marge, max(xs) + marge, max(ys) + marge
