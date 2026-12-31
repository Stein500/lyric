import subprocess, os
B='/tmp/build'
FONT='/tmp/caveat700.ttf'
def run(c): subprocess.run(c, check=True)
os.makedirs(f'{B}/badge',exist_ok=True); os.makedirs(f'{B}/pop',exist_ok=True)
# ---- badge : texte transparent (annotate sur xc:none), puis placé dans la médaille (centre 175,226)
for i,(w,ps) in enumerate([('DSKY',64),('WTBW',64),('TESTOSTÉRONE',25)]):
    t=f'{B}/badge/txt{i}.png'
    run(['convert','-size','200x120','xc:none','-font',FONT,'-pointsize',str(ps),'-fill','white','-gravity','center','-annotate','+0+0',w,t])
    run(['convert','-size','1100x1400','xc:none',t,'-geometry','+75+166','-composite',f'{B}/badge/b{i}.png'])
    # contrôle alpha : la moyenne du canal alpha doit être faible (fond transparent)
    out=subprocess.run(['convert',f'{B}/badge/b{i}.png','-alpha','extract','-format','%[fx:mean]',"info:"],capture_output=True,text=True).stdout
    print('badge',w,'alpha moyen',out)
# ---- pops : pastilles blanches, slot A (x 330-650, y 170-260) : hors médaille (x<=275) et sous y<=260 < 528
labels=['CLOCHETTE','LIKE','COMMENTER','PARTAGER']
for i,l in enumerate(labels):
    run(['convert','-size','320x90','xc:none','-fill','white','-draw','roundrectangle 0,0 319,89 40,40',
         '-font',FONT,'-pointsize','50','-fill','black','-gravity','center','-annotate','+0+0',l,f'{B}/pop/p{i}.png'])
print('ok')
