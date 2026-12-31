import re, subprocess, os
B='/tmp/build'
FONT='/tmp/caveat700.ttf'
def run(c): subprocess.run(c, check=True)
def sec(t):
    m,s=t.split(':'); return int(m)*60+float(s)
os.makedirs(f'{B}/lyr',exist_ok=True); os.makedirs(f'{B}/badge',exist_ok=True)
lines=[]
for raw in open('/tmp/paroles.txt',encoding='utf-8'):
    raw=raw.strip()
    if not raw or raw.startswith('['): continue
    if '×2' in raw: continue
    m=re.search(r'(?:^|\s)-?(\d+:\d{2}(?:\.\d+)?)(?:-\d+:\d{2}(?:\.\d+)?)?\s*$', raw)
    if not m: continue
    text=raw[:m.start()].strip().strip('*').strip()
    if text.startswith('(') and text.endswith(')'): text=text[1:-1].strip()
    if not text: continue
    lines.append((sec(m.group(1)), text))
lines.sort()
# §3.2 : un crédit de beatmaker n'est jamais affiché (intro, refrains, outro)
lines=[l for l in lines if not re.search(r'wolof|techstein|beat\s*w', l[1], re.I)]
import json
json.dump(lines, open(f'{B}/lines.json','w',encoding='utf-8'), ensure_ascii=False)
print('lignes',len(lines))
for i,(t,text) in enumerate(lines):
    tmp=f'{B}/lyr/t{i:03d}.png'; cen=f'{B}/lyr/c{i:03d}.png'; out=f'{B}/lyr/l{i:03d}.png'
    run(['convert','-background','none','-font',FONT,'-pointsize','92','-fill','white','-gravity','center','-size','740x',f'caption:{text}',tmp])
    run(['convert','-size','1100x1400','xc:none',tmp,'-gravity','north','-geometry','+0+540','-composite',cen])
    run(['convert',cen,'(','+clone','-channel','A','-morphology','Dilate','Disk:7','+channel','-fill','black','-colorize','100','+channel',')','+swap','-compose','over','-composite',out])
    os.remove(tmp); os.remove(cen)
for i,(w,ps) in enumerate([('DSKY',64),('WTBW',64),('TESTOSTÉRONE',36)]):
    tmp=f'{B}/badge/t{i}.png'
    run(['convert','-background','none','-font',FONT,'-pointsize',str(ps),'-fill','white','-gravity','center','-size','190x190',f'caption:{w}',tmp])
    run(['convert','-size','1100x1400','xc:none',tmp,'-gravity','northwest','-geometry','+80+141','-composite',f'{B}/badge/b{i}.png'])
    os.remove(tmp)
run(['convert','-size','1100x1400','xc:none','-fill','none','-stroke','white','-strokewidth','7','-draw','circle 175,226 275,226',f'{B}/badge/ring.png'])
print('ok')
