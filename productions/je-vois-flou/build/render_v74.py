# -*- coding: utf-8 -*-
"""RENDU v7.4 en UNE passe : fond anime (mouvement + transitions) + paroles chaotiques
a lisibilite adaptative. Le fond est calcule ici meme, donc la mesure de luminance
sous les glyphes est exacte par construction.

Usage : python3 render_v74.py <debut> <duree>  > flux.rgba
Sortie : RGBA 1080x1920, 30 i/s (alpha=255 partout, le texte est deja composite).
"""
import json, math, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[1]
A = ROOT/"assets"; QC = ROOT/"qc"; QC.mkdir(exist_ok=True)
W, H, FPS = 1080, 1920, 30
BAND_TOP, BAND_H = 560, 840
Y_ANCHOR, LINE_GAP, MAXW = 1010, 96, 740
AMP_W, WL, SPEED, RISE = 11.0, 340.0, 2.1, 46.0
TRACK = 7.0
CREAM, GOLD, BLACK = (255,246,226), (255,205,92), (14,12,10)
CLEARINK = (255,250,238)

F_CHAOS = str(A/"fonts"/"ChaosHand-Bold.otf")

def seed_of(i):
    import hashlib
    return int(hashlib.sha256(b"v74-%d" % i).hexdigest()[:8], 16)

def wlo(ln, f):
    """Largeur reelle d'une ligne, tracking compris."""
    return sum(f.getlength(c)+TRACK for c in ln)

def wrap(t, f, maxw=MAXW):
    out, cur = [], ""
    for w in t.split():
        c = (cur+" "+w).strip()
        if wlo(c, f) <= maxw: cur = c
        else:
            if cur: out.append(cur)
            cur = w
    if cur: out.append(cur)
    if len(out) > 2:
        out = [out[0], " ".join(out[1:])]
    return out

class Glyphs:
    """Cache de glyphes par (caractere, taille)."""
    def __init__(self):
        self.fonts = {}; self.c = {}
    def font(self, size):
        if size not in self.fonts:
            self.fonts[size] = ImageFont.truetype(F_CHAOS, size)
        return self.fonts[size]
    def get(self, ch, size):
        key = (ch, size)
        if key in self.c: return self.c[key]
        f = self.font(size); w = int(f.getlength(ch))+90; h = size*4+40
        mk = Image.new("L", (w,h), 0)
        ImageDraw.Draw(mk).text((45,40), ch, font=f, fill=255, stroke_width=9, stroke_fill=95)
        a = np.asarray(mk, np.uint8).copy(); self.c[key] = a; return a

def layout(t, f, chaos, rng, size):
    out = []
    for li, ln in enumerate(wrap(t, f)):
        ws = [f.getlength(c)+TRACK for c in ln]; x = 540.0-sum(ws)/2.0
        yb = Y_ANCHOR+li*LINE_GAP
        for c in ln:
            if c != " ":
                out.append((c, x, yb,
                            rng.uniform(-chaos, chaos),
                            1.0+rng.uniform(-0.055, 0.055),
                            rng.uniform(-1.8, 1.8),
                            rng.uniform(-2.6, 2.6)))
            x += f.getlength(c)+TRACK
    return out

def fit(t, g):
    """Choisit la plus grande taille qui tient en <=2 lignes sous MAXW."""
    for size in (66, 62, 58, 54, 50, 46):
        f = g.font(size)
        lines = wrap(t, f, MAXW)
        if len(lines) <= 2 and all(wlo(ln, f) <= MAXW for ln in lines):
            return size, f
    f = g.font(46)
    return 46, f

def paste(dst, src, x, y, rot, sc, alpha=1.0):
    if sc != 1.0:
        im = Image.fromarray(src, "L")
        im = im.resize((max(1,int(im.width*sc)), max(1,int(im.height*sc))), Image.BICUBIC)
        src = np.asarray(im, np.uint8)
    if rot != 0.0:
        src = np.asarray(Image.fromarray(src,"L").rotate(rot, resample=Image.BICUBIC, expand=False), np.uint8)
    h, w = src.shape; x0, y0 = int(round(x)), int(round(y))
    X0, Y0, X1, Y1 = max(0,x0), max(0,y0), min(dst.shape[1], x0+w), min(dst.shape[0], y0+h)
    if X1 <= X0 or Y1 <= Y0: return
    sub = src[Y0-y0:Y1-y0, X0-x0:X1-x0]
    if alpha < 1.0: sub = (sub.astype(np.float32)*alpha).astype(np.uint8)
    np.maximum(dst[Y0:Y1, X0:X1], sub, out=dst[Y0:Y1, X0:X1])

SCENES = {k: None for k in []}
def scene_img(name):
    if name not in SCENES or SCENES[name] is None:
        SCENES[name] = Image.open(A/f"{name}-1080x1920.jpg").convert("RGB")
    return SCENES[name]

def bg_frame(name, t, global_t):
    """Fond anime : glissement lent (Ken Burns) + legere pulsation lumineuse."""
    im = scene_img(name)
    # 4 trajectoires alternees, amplitude <= 10 %
    idx = sum(ord(c) for c in name) % 4
    k = 1.085 + 0.012*math.sin(global_t*0.7)
    nw, nh = int(W*k), int(H*k)
    r = im.resize((nw, nh), Image.LANCZOS)
    amp = (nw-W)/2.0
    ph = t*0.22 + idx*1.7
    dx = amp*(0.55*math.sin(ph) + 0.25*math.sin(ph*0.63+1.1))
    dy = (nh-H)/2.0*0.75 + 0.35*(nh-H)/2.0*math.cos(ph*0.81+idx)
    box = (int((nw-W)/2+dx), int((nh-H)/2+dy), int((nw-W)/2+dx)+W, int((nh-H)/2+dy)+H)
    box = (max(0,box[0]), max(0,box[1]), min(nw,box[2]), min(nh,box[3]))
    f = r.crop(box).resize((W,H), Image.BILINEAR)
    # pulsation tres douce de la lumiere
    arr = np.asarray(f, np.int16)
    g = 1.0 + 0.035*math.sin(global_t*1.6)
    arr = np.clip(arr*g, 0, 255).astype(np.uint8)
    return arr

def choose_ink(fond_band, boxes):
    vals = []
    for (x0,y0,x1,y1) in boxes:
        x0,y0 = max(0,x0), max(0,y0); x1,y1 = min(W,x1), min(BAND_H,y1)
        if x1 > x0 and y1 > y0:
            vals.append(fond_band[y0:y1, x0:x1].reshape(-1,3).mean(axis=0))
    if not vals: return CREAM, "indetermine", 0.0
    m = np.mean(np.array(vals), axis=0)
    lum = 0.2126*m[0]+0.7152*m[1]+0.0722*m[2]
    if lum < 92:  return CREAM, "creme", float(lum)
    if lum > 150: return CLEARINK if lum < 200 else BLACK, "inversee", float(lum)
    return GOLD, "doree", float(lum)

def main():
    start, dur = float(sys.argv[1]), float(sys.argv[2])
    m = json.load(open(ROOT/"verses_map.json", encoding="utf-8"))
    V = m["verses"]
    g = Glyphs()
    REFRAIN = {4,5,6,7,19,20,21,22,34,35,36,37,38,39,40,41}
    lay = {}
    sizes = {}
    for i, v in enumerate(V):
        rng = np.random.default_rng(seed_of(i))
        size, f = fit(v["texte_affiche"], g)
        sizes[i] = size
        lay[i] = layout(v["texte_affiche"], f, 3.4 if i in REFRAIN else 2.4, rng, size)
    out = sys.stdout.buffer
    logf = open(QC/"luminance-log.jsonl", "w", encoding="utf-8")
    for fr in range(int(round(dur*FPS))):
        t = start+fr/FPS
        glob = t
        k = next((i for i,v in enumerate(V) if v["debut_source"] <= t < v["fin_mesuree"]), None)
        # transition : fondu entre la scene precedente et la courante sur les 0.35 s
        TRANS = 0.35
        if k is None:
            # carte d'intro / fin : derniere image connue
            prev = next((i for i in range(len(V)-1,-1,-1) if V[i]["debut_source"] <= t), 0)
            name = V[prev].get("scene") or "s1-00"
            fond = bg_frame(name, t, glob)
        else:
            name = V[k].get("scene") or "s1-00"
            fond = bg_frame(name, t, glob)
            if k > 0:
                prevn = V[k-1].get("scene")
                age = t - V[k]["debut_source"]
                if prevn and prevn != name and age < TRANS:
                    a = age/TRANS
                    pv = bg_frame(prevn, t, glob)
                    fond = (pv.astype(np.float32)*(1-a) + fond.astype(np.float32)*a).astype(np.uint8)
        img = fond.copy()
        band = img[BAND_TOP:BAND_TOP+BAND_H]
        ink, label, lum = CREAM, "aucun", -1.0
        ga = np.zeros((BAND_H, W), np.uint8)
        if k is not None:
            ts, d = V[k]["debut_source"], V[k]["fin_mesuree"]-V[k]["debut_source"]
            age = t-ts; prog = min(1.0, max(0.0, age/max(d,0.30)))
            rise = (0.5-prog)*RISE
            al = 1.0
            if age < 0.16: al = age/0.16
            if d-age < 0.26: al = min(al, max(0.0,(d-age)/0.26))
            boxes = []
            for (c,x,y,r,sc,jx,jy) in lay[k]:
                ph = (x/WL)*2*math.pi + t*SPEED
                yy = y+AMP_W*math.sin(ph)+rise-BAND_TOP-40+jy
                xx = x+2.2*math.cos(ph*0.7)-45+jx
                boxes.append((int(xx)+18, int(yy)+38, int(xx)+int(g.font(sizes[k]).getlength(c))+64, int(yy)+152))
            ink, label, lum = choose_ink(band, boxes)
            for (c,x,y,r,sc,jx,jy) in lay[k]:
                s_img = g.get(c, sizes[k])
                ph = (x/WL)*2*math.pi + t*SPEED
                yy = y+AMP_W*math.sin(ph)+rise-BAND_TOP-40+jy
                xx = x+2.2*math.cos(ph*0.7)-45+jx
                paste(ga, s_img, xx, yy, r, sc, al)
            if al >= 1.0:
                glow = np.asarray(Image.fromarray(ga,"L").filter(ImageFilter.GaussianBlur(3.4)), np.uint8)
                ga = np.maximum(ga, (glow.astype(np.uint16)*150//255).astype(np.uint8))
            if al < 1.0:
                ga = (ga.astype(np.float32)*max(0.0,al)).astype(np.uint8)
            logf.write(json.dumps({"frame":fr,"vers":k,"lum":round(lum,1),"encre":label})+"\n")
        # composite des paroles : couleur choisie, contour sombre deja dans alpha
        if ga.any():
            band_f = band.astype(np.float32)
            # contour : les pixels d'alpha moyen deviennent sombres (separateur)
            a = (ga.astype(np.float32)/255.0)[...,None]
            stroke = (ga < 210) & (ga > 40)
            target = np.zeros_like(band_f); target[...] = ink
            band_f = band_f*(1-a) + target*a
            if label in ("creme","doree","inversee"):
                band_f[stroke] = band_f[stroke]*0.35
            img[BAND_TOP:BAND_TOP+BAND_H] = np.clip(band_f,0,255).astype(np.uint8)
        buf = np.zeros((H,W,4), np.uint8)
        buf[...,:3] = img; buf[...,3] = 255
        out.write(buf.tobytes())
        if fr % 150 == 0:
            import time as _t
            sys.stderr.write("PROG fr=%d t=%.1f/%.1f %s\n" % (fr, t, start+dur, _t.strftime("%H:%M:%S")))
            sys.stderr.flush()
    out.flush(); logf.close()

if __name__ == "__main__": main()
