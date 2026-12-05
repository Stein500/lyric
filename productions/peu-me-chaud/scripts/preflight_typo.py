#!/usr/bin/env python3
"""Préflight typographique expérimental, pas un moteur de vidéo final.

Mesure les glyphes après rotation/échelle sur une frame fixe à 1080x1920.
Aucun résultat de ce script ne prouve l'adaptation au cours de l'animation.
"""
from pathlib import Path
import json, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parents[1]
FONT = ROOT / 'fonts/Kalam-Regular.ttf'
OUT = ROOT / 'controle'
OUT.mkdir(exist_ok=True)
W, H, MAX = 1080, 1920, 740

def make_glyph(ch, font, idx, pos, energetic):
    rng = random.Random(idx * 10007 + pos * 1193 + 10291)
    scale = rng.uniform(.94, 1.06) if energetic else rng.uniform(.97, 1.03)
    angle = rng.uniform(-5, 5) if energetic else rng.uniform(-2.5, 2.5)
    bbox = font.getbbox(ch, stroke_width=0)
    canvas = Image.new('L', (max(10, bbox[2]-bbox[0]+16), max(10, bbox[3]-bbox[1]+16)))
    ImageDraw.Draw(canvas).text((8-bbox[0], 8-bbox[1]), ch, font=font, fill=255)
    bounds = canvas.getbbox()
    if not bounds:
        return None
    canvas = canvas.crop(bounds)
    canvas = canvas.resize((max(1,round(canvas.width*scale)), max(1,round(canvas.height*scale))), Image.Resampling.LANCZOS)
    canvas = canvas.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    bounds = canvas.getbbox()
    return canvas.crop(bounds) if bounds else None

def build(text, verse, size):
    font = ImageFont.truetype(str(FONT), size)
    energetic = verse in list(range(3,7)) + list(range(20,24)) + list(range(39,47))
    glyphs = []
    for j,ch in enumerate(text):
        mask = make_glyph(ch, font, verse, j, energetic) if not ch.isspace() else None
        glyphs.append((ch, mask, max(8, round(font.getlength(' ') * .9)) if ch.isspace() else (mask.width + 4 if mask else 4)))
    # Un retour à la ligne uniquement entre les mots. Le tracking est intégré.
    words, word = [], []
    for token in glyphs:
        if token[0].isspace():
            if word: words.append(word); word=[]
        else: word.append(token)
    if word: words.append(word)
    space = max(8, round(font.getlength(' ') * .9))
    lines, current, width = [], [], 0
    for word in words:
        ww = sum(t[2] for t in word)
        if ww > MAX:
            return None
        if current and width + space + ww > MAX:
            lines.append((current, width)); current=[]; width=0
        if current:
            current.append((' ',None,space)); width += space
        current.extend(word); width += ww
    if current: lines.append((current,width))
    return lines

def layout(text, i):
    for size in range(66,45,-1):
        lines = build(text,i,size)
        if lines and len(lines) <= 3:
            break
    else:
        raise ValueError(f'Vers {i}: impossible de tenir dans 740 px à 46 px')
    all_glyphs=[]; lineh=92; ycenter=980
    top = ycenter - (len(lines)-1)*lineh//2
    for li,(tokens,width) in enumerate(lines):
        x=round((W-width)/2); prev_right=None
        for ch,mask,advance in tokens:
            if mask:
                y=top+li*lineh-mask.height//2
                # Le contour ajoute 3 px autour de chaque glyphe; collisions contrôlées
                # sur l'encre brute. Le contour peut fusionner localement, à vérifier visuellement.
                if prev_right is not None and x < prev_right:
                    raise ValueError(f'Collision vers {i}')
                if not (170 <= x and x+mask.width <= 910 and 620 <= y and y+mask.height <= 1340):
                    raise ValueError(f'Hors zone : vers {i}')
                all_glyphs.append((mask,x,y)); prev_right=x+mask.width
            x += advance
    return size,lines,all_glyphs

def measured_ink(background, glyphs):
    canvas=Image.new('L',(W,H))
    for m,x,y in glyphs: canvas.paste(m,(x,y),m)
    alpha=np.asarray(canvas) > 128
    rgb=np.asarray(background.convert('RGB'), dtype=np.float32)
    luma=.2126*rgb[:,:,0]+.7152*rgb[:,:,1]+.0722*rgb[:,:,2]
    mean=float(luma[alpha].mean())
    if mean < 92: return mean, 'crème', (255,244,215), (12,16,27)
    if mean > 150: return mean, 'noir', (12,16,27), (255,244,215)
    return mean, 'or', (244,192,87), (12,16,27)

def render_witness(background,glyphs,ink,outline,path):
    alpha=Image.new('L',(W,H))
    for m,x,y in glyphs: alpha.paste(m,(x,y),m)
    border=alpha.filter(ImageFilter.MaxFilter(7))
    result=background.convert('RGB')
    result.paste(Image.new('RGB',(W,H),outline),(0,0),border)
    result.paste(Image.new('RGB',(W,H),ink),(0,0),alpha)
    result.save(path, quality=90)

def main():
    verses=json.loads((ROOT/'verses_map.json').read_text())['vers']
    report=[]
    for v in verses:
        size,lines,glyphs=layout(v['texte_affiche'],v['i'])
        record={'vers':v['i'],'texte':v['texte_affiche'],'taille':size,
                'largeurs_px':[w for _,w in lines], 'nombre_lignes':len(lines),
                'collision_encre_detectee':False,'position':'frame fixe expérimentale',
                'image_disponible':(ROOT/v['image']).exists(),
                'controle_animation':'non effectué'}
        if record['image_disponible']:
            bg=ImageOps.fit(Image.open(ROOT/v['image']).convert('RGB'),(W,H),method=Image.Resampling.LANCZOS)
            lum,name,ink,outline=measured_ink(bg,glyphs)
            record.update({'luminance_frame_fixe':round(lum,2),'encre_frame_fixe':name})
            if v['i'] in (0,3,8):
                render_witness(bg,glyphs,ink,outline,OUT/f'temoin-fixe-vers-{v["i"]:02d}.jpg')
        report.append(record)
    p=OUT/'preflight-typo-fixe.json'
    p.write_text(json.dumps({'statut':'partiel ; animation et fonds manquants non contrôlés','vers':report},ensure_ascii=False,indent=2))
    print(f'{len(report)} vers mesurés sur position fixe ; largeur max {max(max(x["largeurs_px"]) for x in report)} px')
    print(f'{sum(x["image_disponible"] for x in report)} fonds disponibles, {sum(not x["image_disponible"] for x in report)} manquants')
    print('Ce préflight ne prouve pas les positions ni les collisions pendant l’animation.')
if __name__=='__main__': main()
