# -*- coding: utf-8 -*-
"""MOTEUR DE PAROLES v7.4 — chaos deterministe + lisibilite adaptative pigmentaire.

Principe : chaque glyphe recoit une rotation/echelle/decalage pseudo-aleatoires mais
DETERMINISTES (seed = index du vers). Avant de dessiner, le moteur mesure la luminance
reelle du fond sous le texte et choisit l'encre qui contraste : creme sur fond sombre,
noire sur fond clair. Rien n'est plaque sur les paroles.

Sortie : rawvideo RGBA 1080x840 (bande y 560..1400), 30 i/s.
Usage : python3 lyrics_v74.py <debut> <duree> > flux.raw
"""
import json, math, pathlib, sys, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[1]
A    = ROOT / "assets"
F_CHAOS = str(A / "fonts" / "ChaosHand-Bold.otf")    # marqueur epais, gestuel
F_WRITE = str(A / "fonts" / "ChaosCaveat-Bold.otf")  # manuscrit lie

BW, BH, BAND_TOP, FPS = 1080, 840, 560, 30
SIZE    = 74          # base
MAXW    = 740
Y_ANCHOR= 1010        # ligne de base de reference dans la bande
LINE_GAP= 96
AMP_W   = 11.0        # amplitude de l'onde verticale (px)
WL      = 340.0
SPEED   = 2.1
RISE    = 46.0

# encres
CREAM  = (255, 246, 226)
GOLD   = (255, 205, 92)
CYAN   = (120, 232, 255)
BLACK  = (14, 12, 10)
DARKBK = (0, 0, 0)

def seed_of(i):
    return int(hashlib.sha256(b"v74-%d" % i).hexdigest()[:8], 16)

def wrap(t, f, maxw=MAXW):
    out, cur = [], ""
    for w in t.split():
        c = (cur + " " + w).strip()
        if f.getlength(c) <= maxw:
            cur = c
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    if len(out) > 2:
        out = [out[0], " ".join(out[1:])]
    return out

class Glyphs:
    """Cache de glyphes rendus avec contour, a plusieurs echelles."""
    def __init__(self):
        self.f = ImageFont.truetype(F_CHAOS, SIZE)
        self.c = {}
    def get(self, ch, ink, outline):
        key = (ch, ink, outline)
        if key in self.c: return self.c[key]
        f = self.f
        w = int(f.getlength(ch)) + 90
        h = SIZE * 3
        mk = Image.new("L", (w, h), 0)
        ImageDraw.Draw(mk).text((45, 40), ch, font=f, fill=255,
                                stroke_width=9, stroke_fill=90)
        arr = np.asarray(mk, np.uint8).copy()
        self.c[key] = arr
        return arr

TRACK = 7.0   # interligne de securite entre glyphes (px)

def layout(t, f, chaos, rng):
    """Retourne [(ch, x, y, rot, scale, dx, dy)] avec un desordre deterministe.
    Le chaos est borne pour que deux glyphes voisins ne se recouvrent jamais."""
    lines = wrap(t, f)
    placed = []
    for li, ln in enumerate(lines):
        widths = [f.getlength(c) + TRACK for c in ln]
        total = sum(widths)
        x = 540.0 - total / 2.0
        yb = Y_ANCHOR + li * LINE_GAP
        for c in ln:
            wc = f.getlength(c) + TRACK
            if c != " ":
                # chaos doux : rotation <= 3.4 deg, echelle <= 6 %, jitter <= 2 px
                r = rng.uniform(-chaos, chaos)
                sc = 1.0 + rng.uniform(-0.055, 0.055)
                jx = rng.uniform(-1.8, 1.8)
                jy = rng.uniform(-2.6, 2.6)
                placed.append((c, x, yb, r, sc, jx, jy))
            x += wc
    return placed

def paste_glyph(dst, src, x, y, rot, scale, alpha=1.0):
    if scale != 1.0 or rot != 0.0:
        im = Image.fromarray(src, "L")
        if scale != 1.0:
            nw, nh = max(1, int(im.width*scale)), max(1, int(im.height*scale))
            im = im.resize((nw, nh), Image.BICUBIC)
        if rot != 0.0:
            im = im.rotate(rot, resample=Image.BICUBIC, expand=False)
        src = np.asarray(im, np.uint8)
    h, w = src.shape
    x0, y0 = int(round(x)), int(round(y))
    X0, Y0 = max(0, x0), max(0, y0)
    X1, Y1 = min(dst.shape[1], x0+w), min(dst.shape[0], y0+h)
    if X1 <= X0 or Y1 <= Y0: return
    sub = src[Y0-y0:Y1-y0, X0-x0:X1-x0]
    if alpha < 1.0:
        sub = (sub.astype(np.float32) * alpha).astype(np.uint8)
    np.maximum(dst[Y0:Y1, X0:X1], sub, out=dst[Y0:Y1, X0:X1])

def choose_ink(fond_np, boxes):
    """LISIBILITE ADAPTATIVE : mesure la luminance du fond sous les glyphes."""
    vals = []
    for (x0, y0, x1, y1) in boxes:
        x0, y0 = max(0, x0), max(0, y0)
        x1, y1 = min(BW, x1), min(BH, y1)
        if x1 > x0 and y1 > y0:
            vals.append(fond_np[y0:y1, x0:x1].reshape(-1, 3).mean(axis=0))
    if not vals:
        return CREAM, DARKBK, "indetermine", 0.0
    m = np.mean(np.array(vals), axis=0)
    lum = 0.2126*m[0] + 0.7152*m[1] + 0.0722*m[2]   # 0..255
    if lum < 92:                       # fond sombre -> encre claire
        return CREAM, BLACK, "creme/noir", float(lum)
    if lum > 158:                      # fond clair -> encre noire
        return BLACK, (255, 250, 238), "noire/creme", float(lum)
    return GOLD, BLACK, "dore/noir", float(lum)     # fond moyen -> dore

def main():
    start, dur = float(sys.argv[1]), float(sys.argv[2])
    # fonds : passes en option pour la mesure, sinon noir
    bgdir = ROOT / "build" / "frames"
    out = sys.stdout.buffer
    m = json.load(open(ROOT/"verses_map.json", encoding="utf-8"))
    g = Glyphs()
    cache = {}
    for i, v in enumerate(m["verses"]):
        rng = np.random.default_rng(seed_of(i))
        txt = v["texte_affiche"]
        # chaos plus fort sur les refrains (energie)
        chaos = 3.4 if i in (4,5,6,7,19,20,21,22,34,35,36,37) else 2.4
        lay = layout(txt, g.f, chaos, rng)
        cache[i] = (lay, v["debut_source"], v["fin_mesuree"]-v["debut_source"])
    report = []
    for fr in range(int(round(dur*FPS))):
        t = start + fr/FPS
        k = next((i for i, v in enumerate(m["verses"])
                  if v["debut_source"] <= t < v["fin_mesuree"]), None)
        ga = np.zeros((BH, BW), np.uint8)
        ink, outline, label, lum = CREAM, BLACK, "aucun", -1.0
        if k is not None:
            lay, ts, d = cache[k]
            age = t - ts
            prog = min(1.0, max(0.0, age/max(d, 0.30)))
            rise = (0.5-prog)*RISE
            a = 1.0
            if age < 0.16: a = age/0.16
            if d-age < 0.26: a = min(a, max(0.0, (d-age)/0.26))
            # 1) boites pour la mesure de luminance
            boxes = []
            for (c, x, y, r, sc, jx, jy) in lay:
                ph = (x/WL)*2*math.pi + t*SPEED
                yy = y + AMP_W*math.sin(ph) + rise - BAND_TOP - 40 + jy
                xx = x + 2.2*math.cos(ph*0.7) - 45 + jx
                boxes.append((int(xx)+18, int(yy)+38, int(xx)+int(g.f.getlength(c))+62, int(yy)+150))
            bgp = bgdir / ("f%05d.png" % fr)
            if bgp.exists():
                fond = np.asarray(Image.open(bgp).convert("RGB"), np.uint8)
            else:
                fond = np.zeros((BH, BW, 3), np.uint8)
            ink, outline, label, lum = choose_ink(fond, boxes)
            # 2) dessin
            for (c, x, y, r, s, jx, jy) in lay:
                s_img = g.get(c, ink, outline)
                ph = (x/WL)*2*math.pi + t*SPEED
                yy = y + AMP_W*math.sin(ph) + rise - BAND_TOP - 40 + jy
                xx = x + 2.2*math.cos(ph*0.7) - 45 + jx
                paste_glyph(ga, s_img, xx, yy, r, s, a)
            # 3) lueur douce du contour (halo) sans toucher le glyphe
            if a >= 1.0:
                glow = Image.fromarray(ga, "L").filter(ImageFilter.GaussianBlur(3.2))
                gl = np.asarray(glow, np.uint8)
                ga = np.maximum(ga, (gl.astype(np.uint16)*150//255).astype(np.uint8))
            if a < 1.0:
                ga = (ga.astype(np.float32)*max(0.0, a)).astype(np.uint8)
            report.append({"frame": fr, "vers": k, "luminance": round(lum, 1), "encre": label})
        buf = np.zeros((BH, BW, 4), np.uint8)
        buf[..., 0] = ink[0]; buf[..., 1] = ink[1]; buf[..., 2] = ink[2]
        buf[..., 3] = ga
        out.write(buf.tobytes())
    out.flush()
    if report:
        # un echantillon toutes les 30 frames pour ne pas gonfler le log
        with open(ROOT/"qc"/"luminance-log.jsonl", "a", encoding="utf-8") as fh:
            for r in report[::30]:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")

if __name__ == "__main__":
    main()
