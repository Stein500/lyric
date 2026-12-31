import subprocess, os, re
FF='/tmp/venv/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2'
B='/tmp/build'
SCN='/home/user/lyric/productions/testosterone-daisky/scenes'
OUT='/home/user/lyric/productions/testosterone-daisky/TESTOSTERONE-clip-1100x1400.mp4'
AUDIO='/home/user/lyric/Testosterone -Daïsky.mp3'
TOTAL=208.1
def run(c): subprocess.run([FF,'-hide_banner','-loglevel','error','-y']+c, check=True)
# ---- scènes
segs=[('S01',0,17),('S02',17,30),('S03',30,40),('S04',40,53),('S05',53,64),('S06',64,80),
      ('S07',80,102),('S08',102,118),('S09',118,126),('S10',126,142),('S11',142,160),('S12',160,TOTAL)]
parts=[]
for name,a,b in segs:
    p=f'{B}/seg_{name}.mp4'
    run(['-loop','1','-i',f'{SCN}/{name}.png','-vf','scale=1100:1400,setsar=1','-t',f'{b-a:.3f}','-r','30','-pix_fmt','yuv420p','-c:v','libx264','-crf','20','-preset','fast',p])
    parts.append(p)
with open(f'{B}/list.txt','w') as f:
    for p in parts: f.write(f"file '{p}'\n")
run(['-f','concat','-safe','0','-i',f'{B}/list.txt','-c','copy',f'{B}/base.mp4'])
# ---- badge 3 temps (2,4 s / terme, fondu 0,4 s, cycle 7,2 s)
ins=[]; fl=[]
for i in range(3):
    ins+=['-loop','1','-t','2.4','-i',f'{B}/badge/b{i}.png']
    fl.append(f'[{i}:v]format=rgba,fade=t=in:st=0:d=0.4:alpha=1,fade=t=out:st=2.0:d=0.4:alpha=1[v{i}]')
fl.append('[v0][v1][v2]concat=n=3:v=1:a=0,format=rgba[bd]')
run(ins+['-filter_complex',';'.join(fl),'-map','[bd]','-c:v','png','-pix_fmt','rgba',f'{B}/badge.mov'])
# ---- lyrics
lines=[]
for raw in open('/tmp/paroles.txt',encoding='utf-8'):
    raw=raw.strip()
    if not raw or raw.startswith('[') or '×2' in raw: continue
    m=re.search(r'(?:^|\s)-?(\d+:\d{2}(?:\.\d+)?)(?:-\d+:\d{2}(?:\.\d+)?)?\s*$', raw)
    if not m: continue
    t=float(m.group(1).split(':')[0])*60+float(m.group(1).split(':')[1])
    lines.append(t)
lines=sorted(lines)
ins=['-i',f'{B}/base.mp4','-stream_loop','-1','-i',f'{B}/badge.mov','-loop','1','-i',f'{B}/badge/ring.png','-i',AUDIO]
chain='[0:v][1:v]overlay=0:0:shortest=0,format=rgba[t0];'
# badge (opacité 0,72) puis médaille
chain='[1:v]colorchannelmixer=aa=0.72[bdo];[0:v]format=rgba[b0];[b0][bdo]overlay=0:0:eof_action=repeat[b1];[b1][2:v]overlay=0:0[cur];'
prev='cur'
for i,t in enumerate(lines):
    end=min(lines[i+1]-0.05 if i+1<len(lines) else TOTAL, t+5.0)
    ins+=['-loop','1','-i',f'{B}/lyr/l{i:03d}.png']
    idx=4+i
    nxt=f'v{i}'
    chain+=f'[{prev}][{idx}:v]overlay=0:0:enable=\'between(t,{t:.2f},{end:.2f})\'[{nxt}];'
    prev=nxt
chain=chain.rstrip(';')
ins=ins
run(ins+['-filter_complex',chain,'-map',f'[{prev}]','-map','3:a','-t',f'{TOTAL}','-r','30','-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT])
print('OK',OUT)
