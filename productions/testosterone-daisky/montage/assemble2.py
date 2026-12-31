import subprocess, os, re, json
FF='/tmp/venv/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2'
B='/tmp/build'
OUT='/home/user/lyric/productions/testosterone-daisky/TESTOSTERONE-clip-1100x1400.mp4'
AUDIO='/home/user/lyric/Testosterone -Daïsky.mp3'
TOTAL=208.1
def run(c): subprocess.run([FF,'-hide_banner','-loglevel','error','-y']+c, check=True)
# ---- badge 3 temps (2,4 s / terme, fondu 0,4 s, cycle 7,2 s)
ins=[]; fl=[]
for i in range(3):
    ins+=['-loop','1','-t','2.4','-i',f'{B}/badge/b{i}.png']
    fl.append(f'[{i}:v]format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=2.0:d=0.4:alpha=1[v{i}]')
fl.append('[v0][v1][v2]concat=n=3:v=1:a=0,format=rgba[bd]')
run(ins+['-filter_complex',';'.join(fl),'-map','[bd]','-c:v','png','-pix_fmt','rgba',f'{B}/badge2.mov'])
# ---- paroles : fenêtres temporelles + bbox réelle (trim)
import json
lines=[t for t,_ in json.load(open(f'{B}/lines.json',encoding='utf-8'))]
lines=sorted(lines)
wins=[]
for i,t in enumerate(lines):
    end=min(lines[i+1]-0.05 if i+1<len(lines) else TOTAL, t+5.0)
    wins.append((t,end))
def bbox(path):
    # IM -trim remet le décalage à 0 : on prend la taille rognée et le haut conservateur du gabarit (y=540)
    g=subprocess.run(['convert',path,'-trim','-format','%wx%h','info:'],capture_output=True,text=True).stdout.strip()
    w,h=map(int,g.split('x'))
    return (0,540,1100,540+h)
lyr_boxes=[bbox(f'{B}/lyr/l{i:03d}.png') for i in range(len(lines))]
# ---- pops : créneau A, x 330-650, y 170-260 ; un pop à la fois, 2,0 s, toutes les 12 s
labels=['CLOCHETTE','LIKE','COMMENTER','PARTAGER']
POP=(330,170,650,260)
pops=[]
k=0; s=8.0
while s+2.0 < TOTAL-5:
    pops.append((s,s+2.0,k%4)); s+=12.0; k+=1
M=12
def grow(b): return (b[0]-M,b[1]-M,b[2]+M,b[3]+M)
def inter(a,b): return not (a[2]<=b[0] or b[2]<=a[0] or a[3]<=b[1] or b[3]<=a[1])
collisions=0; checked=0
for ps,pe,pi in pops:
    pb=grow(POP)
    for li,(ls,le) in enumerate(wins):
        if ls < pe and le > ps:
            checked+=1
            if inter(pb, grow(lyr_boxes[li])): collisions+=1
rep={'pops':len(pops),'paires_temps_verifiees':checked,'collisions':collisions,
     'bbox_paroles_min_y':min(b[1] for b in lyr_boxes),'bbox_pop':POP,'marge_px':M}
json.dump(rep,open('/home/user/lyric/productions/testosterone-daisky/qa-pops.json','w'),ensure_ascii=False,indent=1)
print(rep)
assert collisions==0, 'collision pop/paroles'
# ---- assemblage
ins=['-i',f'{B}/base.mp4','-stream_loop','-1','-i',f'{B}/badge2.mov','-loop','1','-i',f'{B}/badge/ring.png','-i',AUDIO]
chain='[1:v]colorchannelmixer=aa=0.72[bdo];[0:v]format=rgba[b0];[b0][bdo]overlay=0:0:eof_action=repeat[b1];[b1][2:v]overlay=0:0[cur];'
prev='cur'
for i,(ls,le) in enumerate(wins):
    ins+=['-loop','1','-i',f'{B}/lyr/l{i:03d}.png']
    nxt=f'v{i}'
    chain+=f'[{prev}][{4+i}:v]overlay=0:0:enable=\'between(t,{ls:.2f},{le:.2f})\'[{nxt}];'
    prev=nxt
# pops (images fixes, entrée après les paroles)
base=4+len(wins)
for j,(ps,pe,pi) in enumerate(pops):
    ins+=['-loop','1','-i',f'{B}/pop/p{pi}.png']
    nxt=f'q{j}'
    chain+=f'[{prev}][{base+j}:v]overlay={POP[0]}:{POP[1]}:enable=\'between(t,{ps:.2f},{pe:.2f})\'[{nxt}];'
    prev=nxt
chain=chain.rstrip(';')
run(ins+['-filter_complex',chain,'-map',f'[{prev}]','-map','3:a','-t',f'{TOTAL}','-r','30','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT])
print('OK',OUT)
