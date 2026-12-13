#!/usr/bin/env python3
"""lyric_v7.py — moteur de production v7.7 pour TU ES TROP BELLE (§7, §8, §9).

- Écriture chaotique gestuelle (GochiHand) : rotation/échelle/décalage pseudo-aléatoires
  DÉTERMINISTES (graine = crc32(i|texte)), désordre borné (aucun chevauchement, §7.0/7.1).
- Encre adaptative (§7.2) : luminance mesurée SOUS les glyphes réels (onde comprise),
  une seule encre par vers, halo opposé, remplissage posé PAR-DESSUS le halo (alpha-over).
- Animation (§7.3) : onde sinusoïdale lente + dérive douce, fondus 12 %/10 %.
- Mouvement (§3.2/§8) : scènes 4:5 → couverture hauteur 1920, fenêtre glissante 1080,
  4 trajectoires douces, amplitude ≤ 10 %, zoom ≤ 4 %, jamais de bord noir.
- Habillage (§9) : badge DSKY↔WTBW, filet de progression, stickers WTBW, vagues,
  étincelles, clochette vectorielle, pilule de traduction karaoké (INNOVATION.md).
- §2 : aucune ligne masquée `credit_technique` n'est jamais peinte (filtre AU RENDU).
"""
import json, math, os, random, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PROD))
FDIR = os.path.join(ROOT, "fonts")

W, H = 1080, 1920
FPS = 30

F_GEST = os.path.join(FDIR, "GochiHand-Regular.ttf")
F_EB = os.path.join(FDIR, "Montserrat-ExtraBold.ttf")
F_B = os.path.join(FDIR, "Montserrat-Bold.ttf")
F_SB = os.path.join(FDIR, "Montserrat-SemiBold.ttf")

INKS = {"creme": (255, 241, 220), "noir": (14, 14, 14), "or": (255, 232, 168)}
HALOS = {"creme": (8, 8, 8), "noir": (246, 246, 246), "or": (8, 8, 8)}

Y_TOP, Y_BOT = 640, 1340          # bande de paroles (écart consigné §6, fiche)
MAX_W = 740                        # largeur mesurée max (§6/§7.0)
PILULE_Y = 1362                    # pilule sous la bande
STICK_Y = 1452                     # stickers WTBW
FILET_Y = 1560                     # filet (zone sûre < 1574)
HAB_ON = 10.52                     # intro muette : habillage à partir du 1er vers affiché (§9/§2.2)

_fonts = {}
def get_font(path, size):
    k = (path, size)
    if k not in _fonts:
        _fonts[k] = ImageFont.truetype(path, size)
    return _fonts[k]

# ----------------------------------------------------------------- scènes (§3.2/§8)
class Scene:
    def __init__(self, path, idx):
        img = Image.open(path).convert("RGB")
        z = H / img.height                       # 1920/1152 = 1,6667
        self.base = img.resize((round(img.width * z), H), Image.LANCZOS)   # 1547×1920
        self.idx = idx
        self.phi = ((idx * 37) % 100) / 100.0

    def frame(self, t):
        zoom = 1.02 + 0.02 * math.sin(2 * math.pi * (t / 31.0) + self.phi * 6.28)  # ≤ 4 %
        zw, zh = round(self.base.width * zoom), round(H * zoom)
        big = self.base.resize((zw, zh), Image.BILINEAR)
        tr = self.idx % 4
        if tr == 0:
            off = 150 * math.sin(2 * math.pi * (t / 23.0) + self.phi)
        elif tr == 1:
            off = 150 * math.sin(2 * math.pi * (t / 29.0) + 2.1 + self.phi)
        elif tr == 2:
            off = 130 * math.cos(2 * math.pi * (t / 19.0) + self.phi)
        else:
            off = 150 * math.sin(2 * math.pi * (t / 26.0) + 4.2 + self.phi)
        x = int(max(0, min(zw - W, (zw - W) // 2 + off)))
        y = int((zh - H) // 2)
        return big.crop((x, y, x + W, y + H))

# ----------------------------------------------------------------- glyphes (§7.1)
_gcache = {}
def glyph_sprite(ch, size, ink, halo, thick):
    key = (ch, size, ink, halo, thick)
    if key in _gcache:
        return _gcache[key]
    f = get_font(F_GEST, size)
    bb = f.getbbox(ch)
    if bb is None or bb[2] <= bb[0]:
        bb = (0, 0, int(size * 0.4), size)         # glyphe absent → largeur par défaut
    pad = int(size * 0.5) + 4 * thick + 8
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    img = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).text((pad - bb[0], pad - bb[1]), ch, font=f, fill=255)
    if mask.getbbox() is None:                      # glyphe manquant (ex. œ) → « oe »
        ImageDraw.Draw(mask).text((pad - bb[0], pad - bb[1]), ch.replace("œ", "oe").replace("Œ", "OE"),
                                  font=f, fill=255)
    if thick:
        hm = mask.filter(ImageFilter.MaxFilter(2 * thick + 1))
        hi = Image.new("RGBA", img.size, halo + (0,))
        hi.putalpha(hm)
        img = Image.alpha_composite(img, hi)
    fi = Image.new("RGBA", img.size, ink + (0,))   # remplissage PAR-DESSUS le halo (§7.2)
    fi.putalpha(mask)
    img = Image.alpha_composite(img, fi)
    _gcache[key] = img
    return img

def _lcg(seed):
    x = seed & 0xFFFFFFFF
    def nxt():
        nonlocal x
        x = (1103515245 * x + 12345) & 0x7FFFFFFF
        return x / 0x7FFFFFFF
    return nxt

def layout_two_lines(text, size, max_w):
    words = text.split()
    if len(words) == 1:
        return [text]
    best, bestcost = None, 1e18
    f = get_font(F_GEST, size)
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        wa = f.getlength(a) + 8 * max(0, len(a) - 1)
        wb = f.getlength(b) + 8 * max(0, len(b) - 1)
        cost = max(wa, wb) + 0.15 * abs(wa - wb)
        if cost < bestcost:
            bestcost, best = cost, [a, b]
    return best

def fit_size(text):
    for size in range(66, 31, -2):
        lines = layout_two_lines(text, size, MAX_W)
        f = get_font(F_GEST, size)
        ok = all(f.getlength(l) + 6 * max(0, len(l) - 1) + 30 <= MAX_W for l in lines)
        if ok and len(lines) <= 2:
            return size, lines
    return 32, layout_two_lines(text, 32, MAX_W)

class VerseBlock:
    """Un vers : chaos déterministe borné, onde, encre mesurée (§7.1–7.3)."""
    def __init__(self, i, text, energy, t0, t1):
        self.i, self.text, self.energy = i, text, energy
        self.t0, self.t1 = t0, t1
        self.size, self.lines = fit_size(text)
        amp = 1.5 if energy == "refrain" else 1.0
        self.amp = amp
        lh = int(self.size * 1.32)
        total_h = lh * len(self.lines)
        track = 6
        self.layout_ok = False
        for attempt in range(12):
            self.glyphs = []
            f = get_font(F_GEST, self.size)
            laid, self.w_block = [], 0
            for li, ln in enumerate(self.lines):
                widths = []
                for ch in ln:
                    bb = f.getbbox(ch)
                    widths.append((bb[2] - bb[0]) if bb and bb[2] > bb[0] else int(self.size * .4))
                sp = int(self.size * .35) * ln.count(" ")
                tot = sum(widths) + track * max(0, len(ln) - 1) + sp
                self.w_block = max(self.w_block, tot)
                laid.append((li, ln, widths, tot))
            self.w_block = min(self.w_block + 20, MAX_W + 80)
            x0 = (W - self.w_block) / 2
            y0 = Y_TOP + (Y_BOT - Y_TOP - total_h) / 2
            rnd = _lcg(zlib.crc32(f"{i}|{text}|{self.size}".encode()))
            for li, ln, widths, tot in laid:
                pen = x0 + (self.w_block - tot) / 2
                for ch, w in zip(ln, widths):
                    if ch == " ":
                        pen += w + int(self.size * .35)
                        continue
                    rot = (rnd() * 2 - 1) * 5.0 * amp
                    sc = 1.0 + (rnd() * 2 - 1) * 0.08 * amp
                    dx = (rnd() * 2 - 1) * 3.0 * amp
                    dy = (rnd() * 2 - 1) * 7.0 * amp
                    size_g = max(24, int(self.size * sc))
                    self.glyphs.append({"ch": ch, "cx": pen + w / 2 + dx,
                                        "cy": y0 + li * lh + self.size * 0.62 + dy,
                                        "rot": rot, "size": size_g, "w": w})
                    pen += w + track
            ov, wreal = self._real_metrics()
            self.max_overlap, self.width_measured = ov, wreal
            if wreal <= MAX_W and ov <= 0.5:
                self.layout_ok = True
                break
            if ov > 0.5:
                track = min(16, track + 2)     # collision : tracking +2
                if attempt >= 6:
                    amp = max(0.35, amp * 0.7)  # repli : désordre borné qui s'adapte
            elif wreal > MAX_W and self.size > 32:
                self.size -= 2                 # largeur : corps réduit, tracking revient à 6
                track = 6
            else:
                self.size = max(32, self.size - 2)
                track = 6
        self.tracking = track

    def _real_metrics(self):
        """§7.0 : mesures RÉELLES — chevauchement d'encre entre voisins, largeur d'encre."""
        sprites = []
        for g in self.glyphs:
            sp = glyph_sprite(g["ch"], g["size"], (0, 0, 0), (255, 255, 255), 0)
            sp = sp.rotate(g["rot"], resample=Image.BICUBIC, expand=True)
            sprites.append((sp, g, sp.getchannel("A").getbbox()))
        max_ov = 0.0
        for (s1, g1, b1), (s2, g2, b2) in zip(sprites, sprites[1:]):
            x1, y1 = int(g1["cx"] - s1.width / 2), int(g1["cy"] - s1.height / 2)
            x2, y2 = int(g2["cx"] - s2.width / 2), int(g2["cy"] - s2.height / 2)
            ax0, ay0 = max(x1 + b1[0], x2 + b2[0]), max(y1 + b1[1], y2 + b2[1])
            ax1, ay1 = min(x1 + b1[2], x2 + b2[2]), min(y1 + b1[3], y2 + b2[3])
            if ax1 <= ax0 or ay1 <= ay0:
                continue
            m1 = np.asarray(s1.getchannel("A"))[ay0 - y1:ay1 - y1, ax0 - x1:ax1 - x1] > 60
            m2 = np.asarray(s2.getchannel("A"))[ay0 - y2:ay1 - y2, ax0 - x2:ax1 - x2] > 60
            ov = int((m1 & m2).sum())
            if ov > 0:
                max_ov = max(max_ov, float(ov))
        if not sprites:
            return 0.0, 0.0
        xs0 = min(g["cx"] - s.width / 2 + b[0] for s, g, b in sprites)
        xs1 = max(g["cx"] - s.width / 2 + b[2] for s, g, b in sprites)
        return max_ov, xs1 - xs0

    def boxes(self):
        out = []
        for g in self.glyphs:
            hw, hh = g["w"] / 2 + 6, g["size"] * 0.62
            out.append((g["cx"] - hw, g["cy"] - hh, g["cx"] + hw, g["cy"] + hh))
        return out

    def alpha(self, t):
        if t < self.t0 or t > self.t1:
            return 0.0
        win = max(0.6, self.t1 - self.t0)
        return max(0.0, min(1.0, (t - self.t0) / (0.12 * win), (self.t1 - t) / (0.10 * win)))

    def layer(self, t, ink_key):
        """Compose le bloc (halo puis remplissage) avec onde + dérive ; retourne RGBA."""
        ink, halo = INKS[ink_key], HALOS[ink_key]
        thick = max(2, self.size // 22)
        drift = 14 * math.sin(2 * math.pi * (t / 11.0) + self.i)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for g in self.glyphs:
            wave = 7 * math.sin(2 * math.pi * (t / 6.5) + self.i * 0.7 + g["cx"] * 0.035)
            sp = glyph_sprite(g["ch"], g["size"], ink, halo, thick)
            sp = sp.rotate(g["rot"], resample=Image.BICUBIC, expand=True)   # expand=True (§7.1)
            lay.alpha_composite(sp, (int(g["cx"] + drift - sp.width / 2),
                                     int(g["cy"] + wave - sp.height / 2)))
        a = self.alpha(t)
        if a < 1.0:
            lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
        return lay

    def measure_ink(self, bg_lum, t):
        """§7.2 : luminance sous les glyphes réels (onde comprise) → 1 encre par vers."""
        probe = Image.new("L", (W, H), 0)
        d = ImageDraw.Draw(probe)
        drift = 14 * math.sin(2 * math.pi * (t / 11.0) + self.i)
        for g in self.glyphs:
            wave = 7 * math.sin(2 * math.pi * (t / 6.5) + self.i * 0.7 + g["cx"] * 0.035)
            hw, hh = g["w"] / 2, g["size"] * 0.55
            d.ellipse([g["cx"] + drift - hw, g["cy"] + wave - hh,
                       g["cx"] + drift + hw, g["cy"] + wave + hh], fill=255)
        m = np.asarray(probe) > 100
        vals = bg_lum[m]
        lum = float(vals.mean()) if vals.size else 128.0
        p25 = float(np.percentile(vals, 25)) if vals.size else 128.0
        if lum < 92:
            key = "creme"
        elif lum > 150:
            key = "noir"
        else:
            key = "or"
        il = 0.2126 * INKS[key][0] + 0.7152 * INKS[key][1] + 0.0722 * INKS[key][2]
        hl = 0.2126 * HALOS[key][0] + 0.7152 * HALOS[key][1] + 0.0722 * HALOS[key][2]
        def ratio(a, b):
            a, b = (a + 5) / 105.0, (b + 5) / 105.0
            return round(max(a, b) / max(1e-6, min(a, b)), 2)
        return key, {"i": self.i, "luminance_sous_glyphes": round(lum, 1),
                     "p25_fond": round(p25, 1), "encre": key,
                     "halo": "sombre" if key != "noir" else "clair",
                     "contraste_encre_halo": ratio(il, hl),
                     "contraste_glyphes_fond_p25": ratio(il, p25)}

# ----------------------------------------------------------------- habillage (§9)
class Habillage:
    def __init__(self, map_):
        self.duree = map_["duree_clip"]
        self.bell_events = [51.6, 197.2, 205.08]

    def gate(self, t):
        return max(0.0, min(1.0, (t - HAB_ON) / 0.6))

    def badge(self, draw, t, alpha):
        if alpha <= 0:
            return
        rel = t % 8.0
        f = get_font(F_EB, 34)
        def put(txt, a, ul):
            if a <= 0:
                return
            bb = f.getbbox(txt)
            w = bb[2] - bb[0]
            x = (W - w) / 2
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d2 = ImageDraw.Draw(lay)
            d2.text((x - bb[0], 152), txt, font=f, fill=(255, 232, 168, int(255 * 0.72 * a * alpha)))
            d2.rectangle([x + w / 2 - ul / 2, 192, x + w / 2 + ul / 2, 195],
                         fill=(255, 232, 168, int(200 * a * alpha)))
            draw._image.alpha_composite(lay)
        if rel < 3.8:
            put("DSKY", 1.0, 62)
        elif rel < 4.2:
            put("DSKY", 1 - (rel - 3.8) / 0.4, 62)
            put("WTBW", (rel - 3.8) / 0.4, 72)
        elif rel < 7.8:
            put("WTBW", 1.0, 72)
        else:
            put("WTBW", 1 - (rel - 7.8) / 0.4, 72)
            put("DSKY", (rel - 7.8) / 0.4, 62)

    def filet(self, draw, t, alpha):
        if alpha <= 0:
            return
        prog = max(0.0, min(1.0, t / self.duree))
        draw.rectangle([170, FILET_Y, 910, FILET_Y + 4], fill=(70, 62, 48, int(255 * alpha)))
        draw.rectangle([170, FILET_Y, 170 + int(740 * prog), FILET_Y + 4],
                       fill=(255, 222, 140, int(255 * alpha)))

    def stickers(self, draw, t, alpha):
        if alpha <= 0:
            return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d2 = ImageDraw.Draw(lay)
        pulse = 0.82 + 0.18 * math.sin(2 * math.pi * (t / 3.1))
        c = (255, 244, 214, int(235 * alpha * pulse))
        # cœur
        hx, hy, s = 232, STICK_Y + 44, 26
        d2.polygon([(hx, hy + s * 1.35), (hx - s * 1.35, hy - s * 0.15), (hx - s * 1.15, hy - s * 0.85),
                    (hx - s * 0.55, hy - s * 1.15), (hx, hy - s * 0.72), (hx + s * 0.55, hy - s * 1.15),
                    (hx + s * 1.15, hy - s * 0.85), (hx + s * 1.35, hy - s * 0.15)], outline=c, width=3)
        # éclair
        ex, ey = 320, STICK_Y + 44
        d2.polygon([(ex + 6, ey - 30), (ex - 14, ey + 2), (ex - 2, ey + 2), (ex - 8, ey + 32),
                    (ex + 14, ey - 4), (ex + 2, ey - 4)], outline=c, width=3)
        # filet ondulé entre les deux
        pts = [(262 + i * 2, STICK_Y + 44 + 5 * math.sin(i / 2.2 + t)) for i in range(22)]
        d2.line(pts, fill=(255, 244, 214, int(180 * alpha)), width=2)
        # signature WTBW (la signature convenue §7)
        f = get_font(F_GEST, 30)
        d2.text((388, STICK_Y + 26), "WTBW", font=f, fill=(255, 232, 168, int(225 * alpha)))
        lay = lay.filter(ImageFilter.GaussianBlur(0.6))
        glow = lay.filter(ImageFilter.GaussianBlur(7))
        draw._image.alpha_composite(glow)
        draw._image.alpha_composite(lay)

    def waves(self, draw, t, alpha):
        if alpha <= 0:
            return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d2 = ImageDraw.Draw(lay)
        for y, ph in ((612, 0.0), (1352, 2.1)):
            pts = [(60 + i * 9.6, y + 9 * math.sin(i / 7.0 + t * 0.7 + ph)) for i in range(100)]
            d2.line(pts, fill=(240, 248, 255, int(46 * alpha)), width=2)
        draw._image.alpha_composite(lay)

    def sparkles(self, draw, t, alpha, energy):
        if alpha <= 0 or energy == "couplet":
            return
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d2 = ImageDraw.Draw(lay)
        rnd = _lcg(int(t * 2) + 77)
        for k in range(7):
            x = 120 + rnd() * 840
            y = Y_TOP + rnd() * (Y_BOT - Y_TOP)
            r = 4 + 6 * abs(math.sin(t * 2.2 + k))
            a = int(120 * alpha * abs(math.sin(t * 1.7 + k * 1.3)))
            if a <= 6:
                continue
            d2.line([(x - r, y), (x + r, y)], fill=(255, 240, 200, a), width=2)
            d2.line([(x, y - r), (x, y + r)], fill=(255, 240, 200, a), width=2)
        draw._image.alpha_composite(lay.filter(ImageFilter.GaussianBlur(0.8)))

    def bell(self, draw, t, alpha):
        if alpha <= 0:
            return
        for ev in self.bell_events:
            dt = t - ev
            if 0 <= dt < 0.42:
                k = dt / 0.42
                sc = min(1.0, dt / 0.12) * (1.0 if dt < 0.3 else 1 - (dt - 0.3) / 0.12)
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d2 = ImageDraw.Draw(lay)
                cx, cy, s = 958, 342, 26 * sc
                c = (255, 236, 190, int(230 * sc * alpha))
                d2.arc([cx - s, cy - s, cx + s, cy + s * 0.4], 180, 360, fill=c, width=3)
                d2.line([(cx - s, cy - s * 0.3), (cx - s * 1.12, cy + s * 0.25)], fill=c, width=3)
                d2.line([(cx + s, cy - s * 0.3), (cx + s * 1.12, cy + s * 0.25)], fill=c, width=3)
                d2.ellipse([cx - 4, cy + s * 0.28, cx + 4, cy + s * 0.28 + 8], fill=c)
                d2.ellipse([cx - 3, cy - s * 1.12, cx + 3, cy - s * 1.12 + 6], fill=c)
                draw._image.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.2)))

# ----------------------------------------------------------------- pilule (INNOVATION)
class Pilule:
    def __init__(self, words):
        self.words = words
        self.f = get_font(F_GEST, 34)
        self.ws = [self.f.getlength(w) + 14 for w in words]
        self.total = sum(self.ws) + 48
        assert self.total <= MAX_W, f"pilule trop large {self.total}"

    def layer(self, t, t0, t1):
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        win = max(0.6, t1 - t0)
        a = max(0.0, min(1.0, (t - t0) / (0.12 * win), (t1 - t) / (0.10 * win)))
        if a <= 0:
            return lay
        x0 = (W - self.total) / 2
        d.rounded_rectangle([x0, PILULE_Y, x0 + self.total, PILULE_Y + 72], radius=24,
                            fill=(11, 15, 22, int(232 * a)))
        act = max(0, min(len(self.words) - 1, int((t - t0) / max(0.01, t1 - t0) * len(self.words))))
        pen = x0 + 24
        for k, (w, ww) in enumerate(zip(self.words, self.ws)):
            if k == act:
                d.text((pen, PILULE_Y + 16), w, font=self.f, fill=(255, 224, 122, int(255 * a)))
                d.rectangle([pen, PILULE_Y + 58, pen + ww - 14, PILULE_Y + 62],
                            fill=(255, 224, 122, int(230 * a)))
            else:
                d.text((pen, PILULE_Y + 16), w, font=self.f, fill=(214, 224, 236, int(190 * a)))
            pen += ww
        return lay

# ----------------------------------------------------------------- cartes (§6/§9)
class CardBG:
    """Fond de carte sombre à zoom lent (§8), grain facultatif = non (mots propres)."""
    def __init__(self):
        self.base = Image.new("RGB", (W, H), (6, 10, 16))
        d = ImageDraw.Draw(self.base)
        for y in range(0, H, 3):
            v = int(10 + 14 * (y / H))
            d.line([(0, y), (W, y)], fill=(v // 2, v, v + 4))

    def frame(self, t):
        z = 1.04 + 0.035 * math.sin(2 * math.pi * (t / 7.7))
        zw, zh = round(W * z), round(H * z)
        big = self.base.resize((zw, zh), Image.BILINEAR)
        return big.crop(((zw - W) // 2, (zh - H) // 2, (zw - W) // 2 + W, (zh - H) // 2 + H))

def draw_cta(img, t):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([140, 310, 940, 1200], radius=28, fill=(6, 10, 16, 235))
    f1 = get_font(F_EB, 84)
    txt = "CLIQUE SUR +"
    bb = f1.getbbox(txt)
    d.text(((W - bb[2] + bb[0]) / 2 - bb[0], 470), txt, font=f1, fill=(255, 232, 168))
    f2 = get_font(F_B, 40)
    t2 = "LIKE & PARTAGE"
    bb2 = f2.getbbox(t2)
    w2 = bb2[2] - bb2[0]
    d.rounded_rectangle([(W - w2) / 2 - 34, 700, (W + w2) / 2 + 34, 784], radius=42,
                        outline=(255, 232, 168, 255), width=3)
    d.text(((W - w2) / 2 - bb2[0], 718), t2, font=f2, fill=(255, 232, 168))
    f3 = get_font(F_SB, 30)
    t3 = "Commente si tu aimes · WTBW"
    bb3 = f3.getbbox(t3)
    d.text(((W - bb3[2] + bb3[0]) / 2 - bb3[0], 880), t3, font=f3, fill=(240, 244, 250))

def draw_finale(img):
    d = ImageDraw.Draw(img, "RGBA")
    f1 = get_font(F_EB, 96)
    t1 = "MERCI · WTBW"
    bb1 = f1.getbbox(t1)
    d.text(((W - bb1[2] + bb1[0]) / 2 - bb1[0], 660), t1, font=f1, fill=(255, 232, 168))
    f2 = get_font(F_EB, 54)
    t2 = "TU ES TROP BELLE"
    bb2 = f2.getbbox(t2)
    d.text(((W - bb2[2] + bb2[0]) / 2 - bb2[0], 850), t2, font=f2, fill=(255, 241, 220))
    f3 = get_font(F_B, 44)
    bb3 = f3.getbbox("DSKY")
    d.text(((W - bb3[2] + bb3[0]) / 2 - bb3[0], 950), "DSKY", font=f3, fill=(240, 244, 250))

# ----------------------------------------------------------------- moteur
class Engine:
    def __init__(self, map_path=None):
        map_path = map_path or os.path.join(PROD, "verses_map.json")
        self.map = json.load(open(map_path, encoding="utf-8"))
        self.scenes = {}
        for name in sorted({v["image"] for v in self.map["verses"]}):
            idx = int(name.split("-")[1])
            self.scenes[name] = Scene(os.path.join(PROD, "art", name + ".png"), idx)
        self.hab = Habillage(self.map)
        self.cardbg = CardBG()
        self.blocks = {}
        self.pilules = {}
        self.ink_reports = {}
        self._ink_done = set()
        for v in self.map["verses"]:
            if v["texte_affiche"] is None:            # §2.2 : filtre AU RENDU
                continue
            t0, t1 = v["fenetre_affichage"]
            self.blocks[v["i"]] = VerseBlock(v["i"], v["texte_affiche"], v["energie"], t0, t1)
            if v["pilule"]:
                self.pilules[v["i"]] = Pilule(v["pilule"])
        self._bg_cache = {}

    def seg(self, t):
        """Segment de fond : le vers (même masqué) dont la fenêtre source contient t."""
        vs = self.map["verses"]
        cur = vs[0]
        for v in vs:
            if v["debut_source"] <= t + 1e-6:
                cur = v
            else:
                break
        return cur

    def active_verse(self, t):
        for v in self.map["verses"]:
            if v["fenetre_affichage"]:
                a, b = v["fenetre_affichage"]
                if a - 0.05 <= t <= b + 0.02:
                    return v
        return None

    def is_cta(self, t):
        for a, b in self.map["cta_windows"]:
            if a <= t < b:
                return True
        return False

    def is_en(self, t):
        v = self.active_verse(t)
        return bool(v and v["pilule"])

    def frame(self, t):
        # --- fond (§8) : crossfade 5 frames entre scènes, avant tout calque ---
        if self.is_cta(t) or t >= self.map["duree_master"]:
            bg = self.cardbg.frame(t)
        else:
            seg = self.seg(t)
            cur = self.scenes[seg["image"]]
            bg = cur.frame(t)
            # crossfade sur les ~0,17 s suivant un changement de segment
            vs = self.map["verses"]
            idx = seg["i"] - 1
            if idx > 0 and (t - seg["debut_source"]) < 0.17 and vs[idx - 1]["image"] != seg["image"]:
                prev = self.scenes[vs[idx - 1]["image"]]
                a = (t - seg["debut_source"]) / 0.17
                bg = Image.blend(prev.frame(t), bg, max(0.0, min(1.0, a)))
        img = bg.convert("RGBA")
        # extinction guidée : art seulement (INNOVATION.md), jamais les lettres
        if self.is_en(t):
            img = Image.eval(img, lambda v: int(v * 0.72)).convert("RGBA")

        d = ImageDraw.Draw(img, "RGBA")
        gate = self.hab.gate(t)
        self.hab.waves(d, t, gate)
        av = self.active_verse(t)
        energy = av["energie"] if av else "couplet"
        self.hab.sparkles(d, t, gate, energy)

        # --- paroles (§7) ---
        if av and av["i"] in self.blocks:
            blk = self.blocks[av["i"]]
            t0, t1 = av["fenetre_affichage"]
            tm = (t0 + t1) / 2
            if av["i"] not in self._ink_done:
                lum = np.asarray(bg.convert("L")).astype(np.float32)
                key, rep = blk.measure_ink(lum, tm)
                self.ink_reports[av["i"]] = (key, rep)
                self._ink_done.add(av["i"])
            key = self.ink_reports[av["i"]][0]
            img.alpha_composite(blk.layer(t, key))
            if av["pilule"]:
                img.alpha_composite(self.pilules[av["i"]].layer(t, t0, t1))

        # --- habillage ---
        self.hab.badge(d, t, gate)
        self.hab.filet(d, t, gate)
        self.hab.stickers(d, t, gate)
        self.hab.bell(d, t, gate)

        # --- cartes ---
        if self.is_cta(t):
            draw_cta(img, t)
        elif t >= self.map["duree_master"]:
            draw_finale(img)
        return img.convert("RGB")

    def ink_table(self):
        return [v for _, v in sorted(self.ink_reports.items())]

# ----------------------------------------------------------------- planche (§11)
def planche(engine, out_path, y0=Y_TOP - 40, y1=1500):
    tiles = []
    for v in engine.map["verses"]:
        if not v["fenetre_affichage"]:
            continue
        t = (v["fenetre_affichage"][0] + v["fenetre_affichage"][1]) / 2
        tiles.append(engine.frame(t).crop((0, y0, W, y1)))
    h = y1 - y0
    sheet = Image.new("RGB", (W, h * len(tiles)), (0, 0, 0))
    for k, tl in enumerate(tiles):
        sheet.paste(tl, (0, k * h))
    sheet.save(out_path, quality=90)
    return sheet.size
