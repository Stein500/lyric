#!/usr/bin/env python3
"""Reconstruction du clip et du teaser, à partir des 17 scènes conservées.
Dépendances: Pillow, numpy, imageio-ffmpeg ; les intermédiaires vont dans .cache.
Aucune validation d'écoute n'est prétendue. L'image de chaque fond est déplacée
avec une dérive douce; l'écriture est une couche indépendante animée par glyphe.
"""
from pathlib import Path
import json, math, random, shutil, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import imageio_ffmpeg
from preflight_typo import layout

R=Path(__file__).resolve().parents[1]
TMP=R.parent.parent/'.cache'/'peu-rendu'; TMP.mkdir(parents=True,exist_ok=True)
OUT=R/'livrables'; OUT.mkdir(exist_ok=True)
FF=imageio_ffmpeg.get_ffmpeg_exe(); W,H=1080,1920
FONT=R/'fonts/Kalam-Regular.ttf'
vers=json.loads((R/'verses_map.json').read_text())['vers']

def run(args):
    p=subprocess.run([str(x) for x in args],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if p.returncode:
        print(p.stderr.decode(errors='replace')[-7000:],file=sys.stderr);raise RuntimeError('ffmpeg failed')

def normal_bg(scene):
    p=TMP/f'fond-{scene:02d}.jpg'
    if not p.exists():
        im=Image.open(R/f'fonds/scene-{scene:02d}.png').convert('RGB')
        ImageOps.fit(im,(1200,2040),method=Image.Resampling.LANCZOS).save(p,quality=94,subsampling=0)
    return p

def make_ui(scene,n,phase):
    img=Image.new('RGBA',(1080,1920)); d=ImageDraw.Draw(img)
    small=ImageFont.truetype(str(FONT),31)
    label='Dsky' if phase==0 else 'WTBW'
    d.rounded_rectangle((64,165,206,222),radius=25,fill=(8,19,35,155),outline=(247,207,136,150),width=2)
    box=d.textbbox((0,0),label,font=small); d.text((135-(box[2]-box[0])/2,170),label,font=small,fill=(255,236,201,180))
    # Frame-synchronised progress uses an FFmpeg overlay, not this layer.
    d.rounded_rectangle((170,1492,910,1496),radius=2,fill=(255,241,213,75))
    return img

def card(title):
    out=Image.new('RGB',(1080,1920),(8,20,39));d=ImageDraw.Draw(out)
    for t,y,size,col in ([("Peu me chaud",760,78,(255,238,202)),("Dsky  ·  WTBW",880,48,(239,193,118))] if title else [("MERCI  ·  WTBW",760,75,(255,222,162)),("Peu me chaud",875,65,(255,245,222)),("Dsky",970,43,(239,193,118))]):
        font=ImageFont.truetype(str(FONT),size);d.text((540,y),t,font=font,fill=col,anchor='mm')
    p=TMP/('intro.png' if title else 'outro.png');out.save(p);return p

def render_intro_or_outro(path,frames,name):
    target=TMP/f'{name}.mp4'
    run([FF,'-hide_banner','-loglevel','error','-y','-loop','1','-framerate','30','-i',path,
         '-frames:v',str(frames),'-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p,setsar=1','-c:v','libx264','-preset','veryfast','-crf','24','-threads','2','-color_range','tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',target])
    return target

def sprite_and_measure(v,bg):
    size,lines,glyphs=layout(v['texte_affiche'],v['i'])
    rows=[w for _,w in lines]
    # L'index des scènes initial supérieur à 16 est réaffecté aux scènes disponibles.
    rgb=np.asarray(Image.open(bg).convert('RGB'))
    rng=random.Random(6301+v['i']); offsets=[rng.randint(-3,3) for _ in glyphs]
    is_chorus=v['i'] in list(range(3,7))+list(range(20,24))+list(range(39,47))
    amp=5 if is_chorus else 3
    means=[]
    for frame in range(32):
        t=frame/30
        # Same drift as the filter: offset starts at 60, then oscillates +/- 40.
        bx=round(60+40*math.sin(t*.5));by=round(60+40*math.sin(t*.7))
        lum_sum=0; cnt=0
        for j,(mask,x,y) in enumerate(glyphs):
            yy=y+offsets[j]+round(amp*math.sin(2*math.pi*frame/32+j*.43))
            a=np.asarray(mask)>128
            patch=rgb[yy+100+by:yy+100+by+mask.height,x+bx:x+bx+mask.width]
            px=patch[a].astype(np.float32)
            lum_sum+=float((px[:,0]*.2126+px[:,1]*.7152+px[:,2]*.0722).sum());cnt+=len(px)
        means.append(lum_sum/max(cnt,1))
    lum=sum(means)/len(means)
    if lum<92:name,fg,stroke='crème',(255,245,219),(8,17,31)
    elif lum>150:name,fg,stroke='noir',(8,17,31),(255,245,219)
    else:name,fg,stroke='or',(246,196,95),(8,17,31)
    d=TMP/f'sprites-{v["i"]:02d}';d.mkdir(exist_ok=True)
    # Sprite is only the lyric zone, independent of the animated background.
    for f in range(32):
        alpha=Image.new('L',(800,340))
        for j,(mask,x,y) in enumerate(glyphs):
            yy=y+offsets[j]+round(amp*math.sin(2*math.pi*f/32+j*.43))
            alpha.paste(mask,(x-140,yy-810),mask)
        outline=alpha.filter(ImageFilter.MaxFilter(7))
        img=Image.new('RGBA',(800,340),(*stroke,0)); img.putalpha(outline)
        ink=Image.new('RGBA',(800,340),(*fg,0)); ink.putalpha(alpha);img.alpha_composite(ink)
        img.save(d/f'{f:02d}.png',compress_level=2)
    return d,{'vers':v['i'],'scene':v['scene']%17,'image':f'fonds/scene-{v["scene"]%17:02d}.png',
        'texte':v['texte_affiche'],'largeurs_px':rows,'taille_px':size,'luminance_moyenne':round(lum,2),
        'fourchette_32_positions': [round(min(means),2),round(max(means),2)],'encre':name,
        'mesure':'32 positions animées pour la première seconde, encre stable sur tout le vers; mouvement du fond pendant la suite non échantillonné'}

def render_verse(v,start,end,record):
    n=end-start
    scene=v['scene']%17;bg=normal_bg(scene);sprites,rec=sprite_and_measure(v,bg);record.append(rec)
    # PNGs are a 32-frame periodic wave, moving each glyph independently.
    ui0=TMP/f'badge0.png';ui1=TMP/f'badge1.png'
    if not ui0.exists():make_ui(0,0,0).save(ui0);make_ui(0,0,1).save(ui1)
    dur=n/30
    endfade=max(0,min(dur,5.0)-.13)
    p=TMP/f'part-{v["i"]:02d}.mp4'
    f=("[0:v]crop=1080:1920:x='60+40*sin(t*0.5)':y='60+40*sin(t*0.7)',setsar=1[bg];"
       f"[1:v]format=rgba,fade=t=in:st=0:d=0.13:alpha=1,fade=t=out:st={endfade:.6f}:d=0.13:alpha=1[txt];"
       "[bg][txt]overlay=140:910:shortest=1[v0];"
       "[v0][2:v]overlay=0:0:shortest=1:enable='lt(mod(t,6),3)'[v1];"
       "[v1][3:v]overlay=0:0:shortest=1:enable='gte(mod(t,6),3)'[v2];"
       f"[v2]drawbox=x=170:y=1492:w={max(1,round(740*(start/30)/144.8))}:h=4:color=0xf3c581@0.9:t=fill,scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p[v]")
    run([FF,'-hide_banner','-loglevel','error','-y','-loop','1','-framerate','30','-i',bg,
         '-stream_loop','-1','-framerate','30','-i',sprites/'%02d.png',
         '-loop','1','-framerate','30','-i',ui0,'-loop','1','-framerate','30','-i',ui1,
         '-filter_complex',f,'-map','[v]','-frames:v',str(n),'-an','-c:v','libx264','-preset','veryfast','-crf','24','-threads','2','-color_range','tv','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',p])
    shutil.rmtree(sprites)
    print(f"{v['i']+1}/50, scène {scene:02d}, {n} images",flush=True)
    return p

def main():
    # Les débuts sont quantifiés à l'image, sans prétention d'écoute.
    starts=[round(v['debut_source']*30) for v in vers]; end_track=4344;parts=[]
    parts.append(render_intro_or_outro(card(True),starts[0],'intro'))
    reports=[]
    for i,v in enumerate(vers):
        end=starts[i+1] if i+1<len(vers) else end_track
        parts.append(render_verse(v,starts[i],end,reports))
    parts.append(render_intro_or_outro(card(False),150,'outro'))
    (R/'controle'/'encre-reconstruction.json').write_text(json.dumps(reports,ensure_ascii=False,indent=2))
    lst=TMP/'concat.txt';lst.write_text(''.join("file '"+str(p)+"'\n" for p in parts))
    # One musical master, padded with 5s of silence for the end card; no processing except AAC.
    clip=OUT/'Peu-me-chaud-clip.mp4'
    run([FF,'-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',lst,'-i',R/'master-source.mp3',
         '-filter_complex','[0:v]setpts=N/(30*TB),fps=30,format=yuv420p,setsar=1[v];[1:a]aresample=48000,apad=pad_dur=5,atrim=duration=149.8,asetpts=PTS-STARTPTS[a]',
         '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','24','-threads','2','-frames:v','4494','-color_range','tv','-c:a','aac','-b:a','256k',
         '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1','-movflags','+faststart',clip])
    # 84.6 is aligned with the 30 fps grid, close to the 84.61 text refrain marker.
    teaser=OUT/'Peu-me-chaud-teaser.mp4'
    run([FF,'-hide_banner','-loglevel','error','-y','-ss','84.6','-i',clip,'-ss','84.6','-i',R/'master-source.mp3',
         '-filter_complex','[0:v]fps=30,trim=end_frame=300,setpts=PTS-STARTPTS,setsar=1[v];[1:a]atrim=duration=10,asetpts=PTS-STARTPTS[a]',
         '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','24','-threads','2','-pix_fmt','yuv420p','-color_range','tv',
         '-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','aac','-b:a','256k','-bsf:v','h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1','-movflags','+faststart',teaser])
    print('Rendus terminés.',flush=True)
if __name__=='__main__':main()
