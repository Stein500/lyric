"""Images témoins : temoins.py <9x16|5x7> <sortie.jpg> t1 t2 ...   (réduites, côte à côte)"""
import sys, time
from PIL import Image
from moteur import Film
fmt, out, *ts = sys.argv[1:]
f = Film(fmt); ims = []; t0 = time.time()
for t in ts: ims.append(Image.fromarray(f.image(round(float(t) * 30))))
print('s/image', (time.time() - t0) / len(ts), '| images', f.n, '| plans substitués', f.S.substituts)
w = 400; h = round(w * f.F['H'] / f.F['W']); c = 5; r = (len(ims) + c - 1) // c
S = Image.new('RGB', (w * c, h * r))
for i, im in enumerate(ims): S.paste(im.resize((w, h), Image.LANCZOS), ((i % c) * w, i // c * h))
S.save(out, quality=90)
