"""Moteur lyrics WTBW — Entre tes mains (TechStein).

Calques, du fond vers l'avant : scène en mouvement -> transition -> pétales, lucioles, vagues
-> médaille (ensō de progression + badge) -> paroles et traduction.
Tout est déterministe : même graine, même image.
"""
import glob, json, math, pathlib, subprocess
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

cv2.setNumThreads(1)
FF = imageio_ffmpeg.get_ffmpeg_exe()
BASE = pathlib.Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
POLICE = str(BASE / 'assets/fonts/Caveat-700.ttf')
FPS, OUTRO, SR = 30, 5.0, 48000
SRC_W, SRC_H = 1540, 1960  # scenes 5.5:7 exact (11:14 x140)

FORMATS = {
    # haut/bas : zones sûres ; med : centre de la médaille ; R : rayon du cercle ; zoom : bornes
    '9x16': dict(W=1080, H=1920, haut=144, bas=1574, med=(192, 292), R=112, zoom=(1.06, 1.10), vise=1090),
    '5x7': dict(W=1100, H=1400, haut=100, bas=1300, med=(175, 226), R=100, zoom=(1.00, 1.04), vise=913),  # 5.5:7 demande explicite (remplace le 4:5)
}
LARGEUR_MAX = 740
ECHELLE = [176, 160, 146, 132, 116, 100, 86, 74, 64, 56, 48]   # base demandée : 132 ; plus grand si ça tient

CREME, NOIR, DORE = (255, 243, 218), (10, 8, 13), (255, 197, 66)
HALO_SOMBRE, HALO_CLAIR = (4, 4, 8), (255, 250, 229)
VERMILLON = (178, 24, 50)
OPACITE_HALO, OPACITE_BADGE = 1.0, 0.78      # halo 100 % opaque, recette « Nés Pour Briller »
DEFILEMENT = 110                              # px : les paroles montent pendant le vers


# ---------------------------------------------------------------- couleurs et contrastes
def lum(c):
    c = np.asarray(c, np.float64) / 255
    c = np.where(c <= .03928, c / 12.92, ((c + .055) / 1.055) ** 2.4)
    return c[..., 0] * .2126 + c[..., 1] * .7152 + c[..., 2] * .0722

def contraste(a, b):
    return (max(a, b) + .05) / (min(a, b) + .05)

def choisir_encre(pixels):
    """Une encre par vers, décidée sur les extrémités P10/P90 du fond situé sous les glyphes."""
    L = lum(pixels.reshape(-1, 3)); p10, p25, p90 = np.percentile(L, [10, 25, 90]); moy = float(L.mean())
    essais = []
    for nom, encre, halo in (('creme', CREME, HALO_SOMBRE), ('noir', NOIR, HALO_CLAIR)):
        le, lh = float(lum(encre)), float(lum(halo))
        sep = [max(contraste(le, f), contraste(lh, f)) for f in (p10, p90)]
        essais.append(dict(nom=nom, encre=encre, halo=halo, sep_p10=sep[0], sep_p90=sep[1], score=min(sep),
                           c_encre_halo=contraste(le, lh), c_encre_fond_p25=contraste(le, p25),
                           c_encre_fond_moy=contraste(le, moy)))
    mieux = max(e['score'] for e in essais)
    # À séparation équivalente (10 %), on garde l'encre qui contraste aussi avec le décor moyen.
    r = max((e for e in essais if e['score'] >= .90 * mieux), key=lambda e: e['c_encre_fond_moy'])
    r.update(l_moy=moy, l_p10=float(p10), l_p25=float(p25), l_p90=float(p90),
             trad=DORE if r['nom'] == 'creme' else VERMILLON)
    r['c_trad_halo'] = contraste(float(lum(r['trad'])), float(lum(r['halo'])))
    return r


# ---------------------------------------------------------------- petits outils
def lisse(x, a=0., b=1.):
    x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)

def poser(img, masque, couleur, x, y, alpha=1.):
    """Alpha-over d'une couleur unie, bornée à l'image."""
    h, w = masque.shape; H, W = img.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x0 >= x1 or y0 >= y1 or alpha <= 0: return
    m = masque[y0 - y:y1 - y, x0 - x:x1 - x]
    if m.dtype == np.uint8: m = m.astype(np.float32) / 255
    m = cv2.merge([m * alpha] * 3); r = img[y0:y1, x0:x1].astype(np.float32)
    r += (np.array(couleur, np.float32) - r) * m
    img[y0:y1, x0:x1] = cv2.convertScaleAbs(r)

def ajouter(img, sprite, x, y, gain=1.):
    h, w = sprite.shape[:2]; H, W = img.shape[:2]
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x0 >= x1 or y0 >= y1: return
    s = sprite[y0 - y:y1 - y, x0 - x:x1 - x] * gain
    img[y0:y1, x0:x1] = np.clip(img[y0:y1, x0:x1] + s, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- texte : écriture chaotique + halo solide
_polices, _glyphes = {}, {}
def police(t):
    if t not in _polices: _polices[t] = ImageFont.truetype(POLICE, t)
    return _polices[t]

def glyphe(c, t):
    """Cache indexé par (caractère, taille) : jamais un sprite de la mauvaise taille."""
    if (c, t) not in _glyphes:
        p = int(t * .45); f = police(t); w = int(f.getlength(c)) + 2 * p; h = int(t * 1.5) + 2 * p
        im = Image.new('L', (w, h)); oy = p + int(t * 1.0)
        ImageDraw.Draw(im).text((p, oy), c, font=f, fill=255, anchor='ls')
        _glyphes[c, t] = (np.array(im), p, oy)
    return _glyphes[c, t]

def halo_solide(masque, taille):
    """Dilatation ~15 px, flou large max(14, 0,24 x taille), seuil dur à 12/255. Calcul à demi-résolution."""
    h, w = masque.shape
    m = cv2.resize(masque, (w // 2, h // 2), interpolation=cv2.INTER_AREA)
    m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    s = max(14, .24 * taille) / 2
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), s, borderType=cv2.BORDER_CONSTANT)
    m = np.clip((m - 11.2) / 1.6, 0, 1)               # seuil dur, bord lissé sur moins d'un pixel
    return cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR)

class Bloc:
    """Un vers et, s'il est japonais, sa traduction, dans un même halo."""
    def __init__(self, lignes, taille, desordre=1., graine=0, onde=1.):
        # lignes : [(texte, taille, role)] ; role 0 = paroles, 1 = traduction
        self.taille, self.onde, self.items = taille, onde, []
        rng = np.random.default_rng(graine)
        larg = [police(t).getlength(s) * 1.02 for s, t, _ in lignes]
        y, pas = 0., []
        for i, (s, t, r) in enumerate(lignes):
            if i: y += t * (.86 if r == lignes[i - 1][2] else 1.06)
            pas.append(y)
        n = 0
        for (s, t, r), L, yl in zip(lignes, larg, pas):
            f = police(t); k = desordre * (1 if r == 0 else .55); prec = 0
            for j, c in enumerate(s):
                x = f.getlength(s[:j]) * 1.02 if j else 0.
                if c in ' \xa0': continue
                a = float(np.clip(rng.normal(0, 2.6 * k), -5.5, 5.5)); e = 1 + float(rng.uniform(-.045, .05)) * k
                dy = float(rng.uniform(-.035, .035)) * t * k
                self.items.append(dict(c=c, t=t, r=r, x=x - L / 2, y=yl + dy, a=a, e=e, adv=f.getlength(c), n=n)); n += 1
        self.n = n; self.marge = int(max(14, .24 * taille) * 1.9 + 34)
        x0 = min(i['x'] for i in self.items) - 30; x1 = max(i['x'] + i['adv'] for i in self.items) + 30
        y0 = -max(i['t'] for i in self.items if i['y'] < 40) * .95; y1 = max(i['y'] + i['t'] * .42 for i in self.items)
        self.ox, self.oy = int(-x0) + self.marge, int(-y0) + self.marge
        self.w = (int(x1 - x0) + 2 * self.marge) // 2 * 2; self.h = (int(y1 - y0) + 2 * self.marge) // 2 * 2
        m = self.masques(None); u = np.maximum(m[0], m[1]) > 60
        ys, xs = np.where(u.any(1))[0], np.where(u.any(0))[0]
        self.bx0, self.bx1, self.by0, self.by1 = xs[0], xs[-1] + 1, ys[0], ys[-1] + 1   # glyphes au repos
        self.largeur, self.hauteur = int(self.bx1 - self.bx0), int(self.by1 - self.by0)

    def masques(self, t, entree=1., echelle=1., rot=0., fx=0., fy=0.):
        """t=None : au repos. entree 0->1 : les lettres montent l'une après l'autre."""
        out = [np.zeros((self.h, self.w), np.uint8) for _ in range(2)]
        ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        for i in self.items:
            sp, p, oy = glyphe(i['c'], i['t'])
            wx = wy = wa = 0.
            if t is not None:
                ph = i['n'] * .42 + i['r'] * 1.3
                wy = math.sin(2 * math.pi * .32 * t + ph) * .030 * i['t'] * self.onde
                wa = math.sin(2 * math.pi * .23 * t + ph * 1.3) * .8 * self.onde
                q = float(lisse(entree * 1.6 - .6 * i['n'] / max(1, self.n - 1)))
                wy += (1 - q) * .34 * i['t']; wa += (1 - q) * 7
            cx, cy = i['adv'] / 2, -.27 * i['t']                     # centre de rotation du glyphe
            X, Y = i['x'] + cx + wx, i['y'] + cy + wy
            X, Y = (X * ca - Y * sa) * echelle, (X * sa + Y * ca) * echelle
            X, Y = X + self.ox + fx, Y + self.oy + fy
            a = math.radians(i['a'] + wa + rot); e = i['e'] * echelle; c_, s_ = math.cos(a) * e, math.sin(a) * e
            H, W = sp.shape; ray = int(math.hypot(W, H) / 2 * e) + 2
            x0, y0 = int(X) - ray, int(Y) - ray
            u, v = p + cx, oy + cy
            M = np.float32([[c_, -s_, X - x0 - c_ * u + s_ * v], [s_, c_, Y - y0 - s_ * u - c_ * v]])
            g = cv2.warpAffine(sp, M, (2 * ray, 2 * ray), flags=cv2.INTER_LINEAR)
            a0, b0, a1, b1 = max(x0, 0), max(y0, 0), min(x0 + 2 * ray, self.w), min(y0 + 2 * ray, self.h)
            if a0 >= a1 or b0 >= b1: continue
            d = out[i['r']][b0:b1, a0:a1]; np.maximum(d, g[b0 - y0:b1 - y0, a0 - x0:a1 - x0], out=d)
        return out

    def peindre(self, img, cx, cy, ink, t, alpha=1., entree=1., echelle=1., rot=0., halo=True, op=OPACITE_HALO):
        """(cx, cy) : centre des glyphes au repos."""
        if alpha <= .004: return
        x = cx - self.ox - ((self.bx0 + self.bx1) / 2 - self.ox) * echelle; y = cy - self.oy - ((self.by0 + self.by1) / 2 - self.oy) * echelle
        fx, fy = x - math.floor(x), y - math.floor(y); x, y = math.floor(x), math.floor(y)   # sous-pixel : défilement sans saccade
        m = self.masques(t, entree, echelle, rot, fx, fy)
        if halo: poser(img, halo_solide(np.maximum(*m), self.taille * echelle), ink['halo'], x, y, alpha * op)
        poser(img, m[0], ink['encre'], x, y, alpha)            # remplissage PAR-DESSUS le halo
        if any(i['r'] for i in self.items): poser(img, m[1], ink['trad'], x, y, alpha)

def couper(txt, taille, n):
    """Coupe équilibrée en n lignes ; None si un vers ne tient pas en largeur."""
    mots = txt.split(' '); f = police(taille); lim = LARGEUR_MAX - 16   # la largeur réelle des lettres tournées est re-mesurée ensuite (<= 740 px)
    best = None
    def rec(i, reste, acc):
        nonlocal best
        if reste == 1:
            l = acc + [' '.join(mots[i:])]; w = [f.getlength(s) for s in l]
            if max(w) <= lim:
                # équilibre, avec préférence pour une coupe juste après une virgule
                s = max(w) - 260 * sum(a.endswith(',') for a in l[:-1])
                if best is None or s < best[0]: best = (s, l)
            return
        for j in range(i + 1, len(mots) - reste + 2): rec(j, reste - 1, acc + [' '.join(mots[i:j])])
    if n <= len(mots): rec(0, n, [])
    return best and best[1]

def composer(txt, trad, hauteur, refrain, graine):
    """Plus grande taille qui tient dans la largeur ET la hauteur libres, sans dépasser 2 lignes si possible."""
    for nmax in (2, 3, 5):
        for t in ECHELLE:
            if t < {2: 116, 3: 116}.get(nmax, 0): break
            l1 = next((r for n in range(1, nmax + 1) if (r := couper(txt, t, n))), None)
            if not l1: continue
            lignes = [(s, t, 0) for s in l1]
            if trad:
                l2 = None
                for t2 in [x for x in (112, 104, 96, 88, 80, 74, 66, 60) if x <= t * .68]:
                    l2 = next((r for n in (1, 2) if (r := couper(trad, t2, n))), None)
                    if l2: break
                if not l2: continue
                lignes += [(s, t2, 1) for s in l2]
            b = Bloc(lignes, t, 1.25 if refrain else 1., graine, 1.2 if refrain else 1.)
            if b.largeur <= LARGEUR_MAX and b.hauteur <= hauteur: return b
    raise ValueError(f'vers trop long : {txt}')


# ---------------------------------------------------------------- audio
def lire_audio():
    src = glob.glob(str(BASE / 'audio/master-entre-tes-mains*.wav'))[0]   # master mixé (prière + instrumental), par motif
    r = subprocess.run([FF, '-v', 'error', '-i', src, '-ar', str(SR), '-ac', '2', '-f', 's16le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.int16).reshape(-1, 2)

def enveloppe(pcm, n):
    x = pcm.astype(np.float32).mean(1) / 32768; pas = SR // FPS
    r = np.array([np.sqrt((x[i * pas:(i + 1) * pas] ** 2).mean() + 1e-9) if (i + 1) * pas <= len(x) else 0 for i in range(n)])
    niveau = np.clip(r / np.percentile(r[r > 1e-3], 95), 0, 1)
    att = np.clip(np.diff(niveau, prepend=0), 0, None); att = np.clip(att / np.percentile(att, 97), 0, 1)
    coup = np.zeros(n); c = 0.
    for i in range(n): c = max(c * .82, att[i]); coup[i] = c
    return cv2.GaussianBlur(niveau.astype(np.float32).reshape(1, -1), (0, 0), 4).ravel(), coup


# ---------------------------------------------------------------- scènes
class Scenes:
    def __init__(self, F):
        self.F = F; self.vis = json.load(open(BASE / 'visages.json')); self.cache = {}
        self.fichiers = {pathlib.Path(p).name[6:8]: p for p in glob.glob(str(BASE / 'scenes/*/scene-*.jpg'))}

    def plans(self, fin):
        """Lit plans.json ; une scène pas encore générée est remplacée, jamais deux fois la même d'affilée."""
        P = json.load(open(BASE / 'plans.json')); dispo = sorted(self.fichiers); k = 0; self.substituts = 0
        for i, p in enumerate(P):
            p['fin'] = P[i + 1]['debut'] if i + 1 < len(P) else fin
            p['prevue'] = p['scene']
        for i, p in enumerate(P):
            if p['scene'] in self.fichiers: continue
            self.substituts += 1
            evite = {P[j]['scene'] for j in range(max(0, i - 2), min(len(P), i + 3)) if j != i}
            for _ in range(len(dispo)):
                c = dispo[(k * 3 + 1) % len(dispo)]; k += 1
                if c not in evite: break
            p['scene'] = c
        return P

    def image(self, s):
        if s not in self.cache:
            if len(self.cache) > 5: self.cache.pop(next(iter(self.cache)))
            self.cache[s] = cv2.cvtColor(cv2.imread(self.fichiers[s]), cv2.COLOR_BGR2RGB)
        return self.cache[s]

    def camera(self, p, t):
        """Matrice source -> écran. Échelle uniforme : on recadre, on ne déforme jamais."""
        W, H = self.F['W'], self.F['H']; z0, z1 = self.F['zoom']
        u = float(np.clip((t - p['debut'] + .3) / (p['fin'] - p['debut'] + .6), 0, 1)); m = p['mouvement']
        base = max(W / SRC_W, H / SRC_H)
        z = {'avance': z0 + (z1 - z0) * u, 'recule': z1 - (z1 - z0) * u}.get(m, (z0 + z1) / 2)
        e = base * z; lw, lh = W / e, H / e                           # fenêtre dans la source
        v = self.vis.get(p['scene'], [])
        c = (min(b[0] for b in v) + max(b[2] for b in v)) / 2 if v else .5
        c = c * SRC_W
        amp = min(.05 * lw, (SRC_W - lw) / 2)
        c = float(np.clip(c, lw / 2 + amp, SRC_W - lw / 2 - amp))
        c += {'gauche': amp * (1 - 2 * u), 'droite': amp * (2 * u - 1)}.get(m, amp * .25 * (2 * u - 1))
        # la médaille ne mord jamais sur une tête placée haut dans l'image (visage + cheveux)
        mx, my, R = *self.F['med'], self.F['R'] + 28
        for b in v:
            if e * (b[1] - .07) * SRC_H - e * .9 * (SRC_H - lh) < my + R:
                c = max(lw / 2, min(c, (b[0] - .055) * SRC_W - (mx + R) / e + lw / 2 - amp * .3))
        by = SRC_H - lh; hy = by * ({'monte': 1 - .55 * u}.get(m, .90))  # cadre bas : visages remontés
        return np.float32([[e, 0, -e * (c - lw / 2)], [0, e, -e * hy]])

    def fond(self, p, t):
        return cv2.warpAffine(self.image(p['scene']), self.camera(p, t), (self.F['W'], self.F['H']),
                              flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    def visages(self, p, t):
        M = self.camera(p, t); r = []
        for x0, y0, x1, y1 in self.vis.get(p['scene'], []):
            r.append((M[0, 0] * x0 * SRC_W + M[0, 2], M[1, 1] * y0 * SRC_H + M[1, 2],
                      M[0, 0] * x1 * SRC_W + M[0, 2], M[1, 1] * y1 * SRC_H + M[1, 2]))
        return r


# ---------------------------------------------------------------- habillage
def sprite_petale():
    base = Image.new('L', (240, 240)); d = ImageDraw.Draw(base); pts = []
    for k in range(200):
        a = k / 200 * 2 * math.pi
        r = 92 * (1 - .20 * math.cos(a)) * (1 - .26 * math.exp(-((a - math.pi) / .17) ** 2))
        pts.append((120 + r * math.cos(a), 120 + .62 * r * math.sin(a)))
    d.polygon(pts, fill=255)
    b = np.array(base); out = []
    for tail in (15, 22, 32, 48):
        serie = []
        for k in range(24):
            sq = .45 + .55 * abs(math.cos(k / 24 * 2 * math.pi)); M = cv2.getRotationMatrix2D((120, 120), k * 15, tail / 200)
            M[:, 2] += tail / 2 - 120 + 4; S = np.float32([[1, 0, 0], [0, sq, 120 * (1 - sq)], [0, 0, 1]])
            serie.append(cv2.warpAffine(b, (np.vstack([M, [0, 0, 1]]) @ S)[:2], (tail + 8, tail + 8), flags=cv2.INTER_AREA))
        out.append(serie)
    return out

def masque_coeur(t):
    n = t * 4; im = Image.new('L', (n, n)); a = np.linspace(0, 2 * math.pi, 120)
    x = 16 * np.sin(a) ** 3; y = -(13 * np.cos(a) - 5 * np.cos(2 * a) - 2 * np.cos(3 * a) - np.cos(4 * a))
    ImageDraw.Draw(im).polygon([(n / 2 + u * n / 40, n / 2 + v * n / 40 - n * .03) for u, v in zip(x, y)], fill=255)
    return np.array(im.resize((t, t), Image.LANCZOS))

class Decor:
    def __init__(self, F, graine=7, decor='normal'):
        self.F = F; self.decor = decor
        r = np.random.default_rng(graine); self.pet = sprite_petale(); W, H = F['W'], F['H']
        self.p = [dict(x=r.uniform(-60, W + 60), y=r.uniform(0, H + 120), v=r.uniform(46, 120), d=r.uniform(-34, 22), t=int(r.choice([0, 0, 1, 1, 2, 2, 3])),
                       f=r.uniform(0, 6.3), w=r.uniform(.25, .6), r=r.uniform(3, 8) * r.choice([-1, 1]),
                       c=[(255, 214, 226), (255, 188, 208), (250, 160, 190)][r.integers(3)]) for _ in range(30)]
        self.l = [dict(x=r.uniform(0, W), y=r.uniform(H * .15, H), a=r.uniform(12, 50), f=r.uniform(0, 6.3), w=r.uniform(.08, .22),
                       s=r.uniform(.5, 1.6), t=int(r.choice([0, 0, 1, 2]))) for _ in range(38)]
        self.lum = []
        for s in (13, 23, 41):
            g = np.exp(-((np.mgrid[:s, :s] - s // 2) ** 2).sum(0) / (2 * (s / 6.5) ** 2))[..., None]
            self.lum.append((g * np.array([255, 205, 120])).astype(np.float32))
        # éclats « oufff » : flashs de lumière synchronisés au coup (éclats ponctuels)
        self.eclats = [dict(x=r.uniform(.2, .8) * W, y=r.uniform(.2, .8) * H, f=r.uniform(0, 6.3),
                            w=r.uniform(.06, .14), r=int(r.integers(80, 160))) for _ in range(12)] if decor == 'oufff' else []

    def dessiner(self, img, t, niveau, coup, visages=()):
        W, H = self.F['W'], self.F['H']
        # vagues : trois filets de lumière au ras du bas de l'image, portés par le volume
        y0 = int(H * .90); xs = np.arange(-10, W + 20, 12); c = np.zeros((H - y0, W), np.uint8)
        for k, (f, v, g) in enumerate(((1.1, .12, 170), (1.6, -.16, 125), (2.1, .21, 90))):
            y = (H - y0) * (.42 + .20 * k) + (15 + 30 * niveau) * np.sin(2 * math.pi * (f * xs / W + v * t) + k) * (.65 + .35 * np.sin(2 * math.pi * (xs / W * .7 - .05 * t) + 2 * k))
            cv2.polylines(c, [np.stack([xs, y], 1).round().astype(np.int32)], False, g, 4, cv2.LINE_AA)
        c = cv2.max(c, cv2.GaussianBlur(c, (0, 0), 7)).astype(np.float32)[..., None] / 255
        z = img[y0:]; img[y0:] = np.clip(z + c * np.array([255, 190, 110]) * (.62 * (1.45 if self.decor == 'oufff' else 1.0)), 0, 255).astype(np.uint8)
        for l in self.l:                                             # étincelles
            b = max(0., math.sin(2 * math.pi * l['w'] * 3 * t + l['f'])) ** 2 * (.45 + .55 * coup)
            b *= 1.7 if self.decor == 'oufff' else 1.0
            if b < .02: continue
            x = l['x'] + l['a'] * math.sin(2 * math.pi * l['w'] * t + l['f']); y = (l['y'] - 18 * l['s'] * t) % H
            s = self.lum[l['t']]; ajouter(img, s, int(x) - s.shape[0] // 2, int(y) - s.shape[0] // 2, b)
        if self.decor == 'oufff':                                     # éclats « oufff » : flashs de lumière synchronisés au coup
            for e in self.eclats:
                q = max(0., math.sin(2 * math.pi * e['w'] * t + e['f'])) ** 2 * coup
                if q < .12: continue
                s = cv2.resize(self.lum[1], (e['r'], e['r']), interpolation=cv2.INTER_LINEAR)
                ajouter(img, s * 1.5, int(e['x'] - e['r'] / 2), int(e['y'] - e['r'] / 2), q)
        for p in self.p:                                             # pétales
            y = (p['y'] + p['v'] * t) % (H + 160) - 80
            x = (p['x'] + p['d'] * t + 38 * math.sin(2 * math.pi * p['w'] * t + p['f'])) % (W + 160) - 80
            m = self.pet[p['t']][int(p['f'] * 4 + p['r'] * t) % 24]; q = m.shape[0] / 2; al = .90
            for v in visages:                                        # un pétale s'efface devant un visage
                dx = max(v[0] - x - q, 0, x + q - v[2]); dy = max(v[1] - y - q, 0, y + q - v[3])
                al = min(al, .90 * float(lisse(math.hypot(dx, dy), q + 4, q + 50)))
            if al > .02: poser(img, m, p['c'], int(x), int(y), al)


class Medaille:
    """Barre de progression circulaire : ensō tracé au pinceau + badge WTBW <-> artiste, même halo que les paroles.
    muet : fin (en s) du crédit parlé au début — pendant ce délai, l'intro reste muette, badge compris (§10)."""
    def __init__(self, F, noms=('WTBW', 'TechStein'), muet=0.):
        self.muet = muet
        self.R, (self.cx, self.cy) = F['R'], F['med']; R = self.R; self.n = n = 2 * (R + 42)
        yy, xx = np.mgrid[:n, :n].astype(np.float32); yy -= n / 2 - .5; xx -= n / 2 - .5
        self.r = np.hypot(xx, yy); self.a = (np.arctan2(xx, -yy) / (2 * math.pi)) % 1.0; a = self.a; T = 2 * math.pi
        bord = R + 27 + 1.8 * np.sin(T * 5 * a + 1) + 1.2 * np.sin(T * 9 * a)
        self.disque = np.clip(bord - self.r + .5, 0, 1)                         # halo solide, plein
        rc = R - 2 + 1.8 * np.sin(T * 2 * a + .6); hw = 13.0 + 2.2 * np.sin(T * 3 * a + 2) - 4.2 * a
        hw *= np.sqrt(np.clip(a / .022, 0, 1))
        rng = np.random.default_rng(3); poils = cv2.GaussianBlur(rng.random((64, 1)).astype(np.float32), (1, 0), .1, sigmaY=1.1).ravel()
        k = np.clip(((self.r - rc) / 15 + 1) * 31.5, 0, 63).astype(int); sec = lisse(poils[k], .30, .52)
        self.trait = np.clip(hw - abs(self.r - rc) + .5, 0, 1) * (1 - (1 - sec) * .55 * lisse(a, .45, 1.0))
        self.piste = np.clip(2.0 - abs(self.r - R) + .5, 0, 1) * .38
        def deg(c0, c1, c2):
            u = a[..., None]; c0, c1, c2 = (np.array(c, np.float32) for c in (c0, c1, c2))
            return np.where(u < .5, c0 + (c1 - c0) * u * 2, c1 + (c2 - c1) * (u * 2 - 1)).astype(np.float32)
        self.coul = {'creme': deg((255, 138, 176), (255, 92, 84), (255, 197, 66)), 'noir': deg((222, 44, 104), (196, 26, 44), (178, 96, 0))}
        self.coeur = {s: masque_coeur(s) for s in range(40, 74, 2)}
        self.blocs = []
        for i, nom in enumerate(noms):
            mots = nom.split()
            cible = max(mots, key=len) if len(mots) > 1 else nom   # titre long : deux lignes dans la medaille, lisible
            t = next(t for t in range(96, 10, -2) if police(t).getlength(cible) <= 1.36 * R)
            self.blocs.append(Bloc([(m, t, 0) for m in mots], t, .9, 40 + i, 1.1))
        self.boite = (self.cx - R - 28, self.cy - R - 28, self.cx + R + 28, self.cy + R + 28)

    def dessiner(self, img, prog, t, ink, coup):
        n, x, y = self.n, self.cx - self.n // 2, self.cy - self.n // 2
        poser(img, self.disque.astype(np.float32), ink['halo'], x, y, OPACITE_HALO)
        poser(img, self.piste.astype(np.float32), ink['encre'], x, y)
        circ = 2 * math.pi * self.R; m = self.trait * np.clip((prog - self.a) * circ + .5, 0, 1) if prog < 1 else self.trait
        r = img[y:y + n, x:x + n].astype(np.float32); m3 = m[..., None].astype(np.float32)
        img[y:y + n, x:x + n] = (r + (self.coul[ink['nom']] - r) * m3).astype(np.uint8)
        # badge au centre : un seul nom visible à la fois, fondu, jamais superposé
        per = 4.0; k = int(t // per); u = t % per; al = min(lisse(u, .05, .55), 1 - lisse(u, per - .55, per - .05))
        al *= float(np.clip((t - (self.muet - .6)) / .6, 0, 1))      # intro muette jusqu'au premier vers (§10)
        b = self.blocs[k % len(self.blocs)]
        b.peindre(img, self.cx + 2.5 * math.sin(2 * math.pi * .11 * t), self.cy + 2, ink, t, alpha=float(al) * OPACITE_BADGE, halo=False)
        # tête de lecture : un cœur qui bat avec la musique
        s = int(44 + 18 * coup) // 2 * 2; a = 2 * math.pi * min(prog, 1.)
        hx, hy = self.cx + self.R * math.sin(a), self.cy - self.R * math.cos(a)
        g = self.coeur[min(s + 8, 72)]; poser(img, g, ink['halo'], int(hx - g.shape[0] / 2), int(hy - g.shape[0] / 2))
        g = self.coeur[s]; poser(img, g, (255, 70, 110) if ink['nom'] == 'creme' else (214, 20, 70), int(hx - s / 2), int(hy - s / 2))


def cloche(n=120):
    """Clochette vectorielle (silencieuse)."""
    k = 4; im = Image.new('L', (n * k, n * k)); d = ImageDraw.Draw(im); c = n * k / 2; u = n * k / 120
    pts = [(c - 40 * u + 80 * u * i / 40, c + 26 * u - 62 * u * (1 - abs(i / 20 - 1) ** 3.2)) for i in range(41)]
    d.polygon(pts, fill=255); d.rounded_rectangle([c - 47 * u, c + 22 * u, c + 47 * u, c + 33 * u], 6 * u, fill=255)
    d.ellipse([c - 10 * u, c + 33 * u, c + 10 * u, c + 50 * u], fill=255); d.ellipse([c - 8 * u, c - 48 * u, c + 8 * u, c - 32 * u], fill=255)
    return np.array(im.resize((n, n), Image.LANCZOS))


# ---------------------------------------------------------------- film
class Film:
    def __init__(self, fmt, t0=0., duree=None, teaser=False, verses_fichier=None, decor='normal',
                 titre_intro=None, titre_outro=None, muet=5.14):
        self.F = F = FORMATS[fmt]; self.fmt = fmt; self.teaser = teaser
        self.pcm = lire_audio(); self.dur_audio = len(self.pcm) / SR
        self.t0 = t0; self.duree = duree or self.dur_audio + OUTRO
        self.n = math.ceil(self.duree * FPS - 1e-6)
        self.niveau, self.coup = enveloppe(self.pcm, math.ceil((self.dur_audio + OUTRO + 1) * FPS))
        self.S = Scenes(F); self.plans = self.S.plans(self.dur_audio + OUTRO)
        self.D = Decor(F, decor=decor); self.M = Medaille(F, muet=muet)
        self.titre_intro, self.titre_outro = titre_intro, titre_outro
        yy, xx = np.mgrid[:F['H'] // 4, :F['W'] // 4].astype(np.float32)
        self.iris = np.hypot(xx - F['W'] / 8, yy - F['H'] * .36 / 4) * 4; self.diag = (xx * .8 + yy) * 4 / (F['W'] * .8 + F['H'])
        self.vers = [v for v in json.load(open(verses_fichier or BASE / 'verses_map.json')) if v['texte_affiche']]   # crédit filtré AU RENDU
        self.preparer()

    def plan(self, t):
        i = max(k for k, p in enumerate(self.plans) if p['debut'] <= t + 1e-6); return i, self.plans[i]

    def scene(self, t, transitions=True):
        i, p = self.plan(t); D = .24
        a = b = None
        if transitions and i + 1 < len(self.plans) and p['fin'] - t < D: a, b, u = p, self.plans[i + 1], (t - p['fin'] + D) / (2 * D)
        elif transitions and i and t - p['debut'] < D: a, b, u = self.plans[i - 1], p, (t - p['debut'] + D) / (2 * D)
        if a is None: return self.S.fond(p, t)
        A, B = self.S.fond(a, t), self.S.fond(b, t); k = b['transition']; W, H = self.F['W'], self.F['H']
        if k == 'fondu': return cv2.addWeighted(A, 1 - lisse(u), B, float(lisse(u)), 0)
        if k == 'iris': R = float(lisse(u)) * self.iris.max() * 1.15; m = np.clip((R - self.iris) / 90 + .0, 0, 1)
        else: m = np.clip((u * 1.35 - self.diag) / .22, 0, 1)
        m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
        return cv2.blendLinear(B, A, m, 1 - m)

    def visages_a_lecran(self, t):
        return [v for p in self.plans if p['debut'] - .3 <= t < p['fin'] + .3 for v in self.S.visages(p, t)]

    def bas_visages(self, a, b):
        """Menton le plus bas et boîtes visages rencontrées entre a et b."""
        r = []
        for t in np.linspace(a + .02, b - .02, 7):
            for k, p in enumerate(self.plans):
                g = 0 if p['scene'] == '10' else .24                 # 10 : mains, pas de visage
                if p['debut'] - g <= t < p['fin'] + g: r += self.S.visages(p, t)
        return max([v[3] for v in r], default=0), r

    def placer(self, b, bas_vis, bas):
        """Bloc sous les visages, jamais au-dessus du menton, au plus près de la bande visée."""
        garde = 46; h = b.hauteur; return min(max(bas_vis + garde + h / 2, self.F['vise']), bas - h / 2)

    def mesurer(self, b, cx, cy, ts):
        m = np.maximum(*b.masques(None)) > 128; ys, xs = np.nonzero(m); pix = []
        X = np.clip(xs + int(cx - (b.bx0 + b.bx1) / 2), 0, self.F['W'] - 1); Y = np.clip(ys + int(cy - (b.by0 + b.by1) / 2), 0, self.F['H'] - 1)
        for t in ts: pix.append(self.scene(t, False)[Y, X])
        return choisir_encre(np.concatenate(pix))

    def preparer(self):
        F = self.F; self.rapport = []; self.textes = []
        for i, v in enumerate(self.vers):
            a, b = v['debut'], v['fin']
            if self.teaser and (a < self.t0 or a > self.t0 + self.duree - .6): continue
            menton, boites = self.bas_visages(a, b); bas = F['bas'] - 52
            bl = composer(v['texte_affiche'], v['traduction'], bas - menton - 46, v['refrain'], 1000 + i)
            cy = self.placer(bl, menton, bas); ink = self.mesurer(bl, 540, cy + min(DEFILEMENT, max(0, bas - cy - bl.hauteur / 2)) / 2, np.linspace(a + .1, b - .1, 3))
            defil = float(np.clip(bas - (cy + bl.hauteur / 2), 0, DEFILEMENT))
            self.textes.append(dict(v=v, a=a, b=b, bl=bl, cx=540, cy=cy, ink=ink, defil=defil))
            self.rapport.append(dict(id=v['id'], texte=v['texte_affiche'], traduction=v['traduction'], taille=bl.taille,
                taille_trad=max([k['t'] for k in bl.items if k['r']], default=None), largeur=bl.largeur, haut=round(cy - bl.hauteur / 2),
                bas=round(cy + bl.hauteur / 2 + defil), defilement=round(defil), menton=round(menton), encre=ink['nom'],
                **{k: round(ink[k], 3) for k in ('l_moy', 'l_p10', 'l_p25', 'l_p90', 'c_encre_halo', 'c_trad_halo', 'sep_p10', 'sep_p90', 'c_encre_fond_p25')}))
        # encre de la médaille, par plan
        d = self.M.disque > .5; ys, xs = np.nonzero(d); x0, y0 = self.M.cx - self.M.n // 2, self.M.cy - self.M.n // 2
        for p in self.plans:
            im = self.S.fond(p, (p['debut'] + p['fin']) / 2); p['ink'] = choisir_encre(im[ys[::7] + y0, xs[::7] + x0])
            for t in np.linspace(p['debut'], p['fin'], 5):
                for v in self.S.visages(p, t):
                    c = self.M.boite
                    p['touche'] = p.get('touche', False) or (v[0] < c[2] and v[2] > c[0] and v[1] < c[3] and v[3] > c[1])
        if self.teaser: self.cartes = []; self.stickers = []; return
        fin = self.dur_audio
        cartes = [self.carte([('MERCI', 176, 0), ('· WTBW ·', 150, 0), (self.titre_outro or 'Entre tes mains', 92, 1)], fin + .15, fin + OUTRO + 1, 72)]
        if self.titre_intro:
            cartes.insert(0, self.carte(self.titre_intro, .4, 5.6, 71))
        self.cartes = cartes
        self.stickers = [self.carte([('WTBW', 190, 0)], a, b, 80 + i) for i, (a, b) in enumerate(((53.05, 56.05), (85.02, 88.02)))]
        self.cloche = cloche(); self.dcl = halo_solide(np.pad(self.cloche, 40), 60)

    def carte(self, lignes, a, b, g):
        bl = Bloc(lignes, lignes[0][1], 1.2, g, 1.); menton, _ = self.bas_visages(a, min(b, self.dur_audio + OUTRO)); cy = self.placer(bl, menton, self.F['bas'] - 52)
        return dict(a=a, b=b, bl=bl, cx=540, cy=cy, ink=self.mesurer(bl, 540, cy, [a + .1, min(b, self.dur_audio + OUTRO) - .1]))

    def poser_texte(self, img, x, t):
        d = x['b'] - x['a']; e, s = np.clip(.12 * d, .16, .38), np.clip(.10 * d, .12, .30)
        a = x['a'] - .10; b = x['b'] - .10
        if not a <= t < b: return
        u = float(np.clip((t - a) / e, 0, 1)); al = float(lisse(u)) * float(1 - lisse((t - (b - s)) / s))
        monte = x.get('defil', 0) * (1 - (t - a) / (b - a))         # défilement ascendant, sans jamais toucher le visage
        x['bl'].peindre(img, x['cx'] + 7 * math.sin(2 * math.pi * .09 * t), x['cy'] + monte, x['ink'], t, alpha=al, entree=float(np.clip((t - a) / (e * 1.5), 0, 1)))

    def image(self, i):
        t = self.t0 + i / FPS; k = min(int(round(t * FPS)), len(self.coup) - 1)
        img = self.scene(t); self.D.dessiner(img, t, float(self.niveau[k]), float(self.coup[k]), self.visages_a_lecran(t))
        prog = (i / FPS) / (self.duree - 1 / FPS) if self.teaser else t / self.dur_audio
        self.M.dessiner(img, float(np.clip(prog, 0, 1)), t, self.plan(t)[1]['ink'], float(self.coup[k]))
        for x in self.stickers:
            if x['a'] <= t < x['b']:
                q = t - x['a']; f = x['b'] - t
                ec = 1 + .16 * math.exp(-5 * q) * math.sin(14 * q) if q > .22 else .6 + .4 * float(lisse(q / .22))
                x['bl'].peindre(img, x['cx'], x['cy'], x['ink'], t, alpha=float(lisse(min(q / .16, f / .3))), echelle=ec, rot=-6 + 2 * math.sin(2 * t))
                if q > .5: self.poser_cloche(img, 540, x['cy'] + 215, q - .5, float(lisse(min((q - .5) / .2, f / .3))), x['ink'])
        for x in self.cartes: self.poser_texte(img, x, t)
        for x in self.textes: self.poser_texte(img, x, t)
        return img

    def poser_cloche(self, img, cx, cy, q, al, ink):
        an = 20 * math.exp(-.8 * q) * math.sin(2 * math.pi * 1.7 * q); n = 200
        M = cv2.getRotationMatrix2D((n / 2, 56), an, 1)
        poser(img, cv2.warpAffine(self.dcl, M, (n, n)), ink['halo'], int(cx - n / 2), int(cy - n / 2), al * OPACITE_HALO)
        poser(img, cv2.warpAffine(np.pad(self.cloche, 40), M, (n, n)), ink['trad'], int(cx - n / 2), int(cy - n / 2), al)
