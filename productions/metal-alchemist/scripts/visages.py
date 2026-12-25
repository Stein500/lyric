"""Boîtes visages mesurées sur les planches : visages.py [--update]
Boîtes (x0,y0,x1,y1) en fraction 5:8, menton compris — lues sur qa/planche-salve-a/b.jpg.
--update écrit visages.json ; sinon simple planche debug qa/planche-visages.jpg."""
import glob, sys, json
from PIL import Image, ImageDraw
from moteur import BASE

# Mesures manuelles sur les planches salve-a/salve-b (tuiles 275x440) ; [] = aucun visage humain net.
BOITES = {
 '01': [0.66, 0.11, 0.94, 0.28],   # héros à droite face à la forge
 '02': [0.41, 0.15, 0.61, 0.31],   # marteau levé, tête sous la gerbe
 '03': [0.42, 0.08, 0.95, 0.66],   # gros plan visage moitié droite, menton bas
 '04': [0.55, 0.08, 0.80, 0.26],   # accoudé à l'enclume, tête à droite
 '05': [],                          # mains + creuset seulement
 '06': [],                          # crâne d'acier
 '07': [],                          # lingots
 '08': [0.38, 0.10, 0.57, 0.26],   # aura centrée
 '09': [],                          # gemme
 '10': [],                          # capuchons, visages dans l'ombre
 '11': [0.58, 0.10, 0.80, 0.27],   # relevé à droite, silhouettes à gauche
 '12': [],                          # forge noire, yeux seuls
 '13': [0.36, 0.23, 0.57, 0.38],   # lame vers l'aube, tête centre
 '14': [0.44, 0.22, 0.63, 0.38],   # cadence
 '15': [],                          # capuchons
 '16': [],                          # couronne
 '17': [0.55, 0.04, 0.82, 0.22],   # chant, tête haut-droite
 '18': [],                          # cœur-machine
 '19': [0.42, 0.03, 0.68, 0.24],   # compas, tête haut-centre
 '20': [],                          # silhouette lointaine
 '21': [0.50, 0.26, 0.68, 0.42],   # héros dansant centre-bas
 '22': [0.60, 0.09, 0.82, 0.28],   # marche vers la porte, tête à droite
 '23': [],                          # halle-forge seule
 '24': [],                          # mains + cœur
}

slugs = {p.split('scene-')[1][:2]: p for p in glob.glob(str(BASE / 'scenes/*/scene-*.jpg'))}
vis = json.load(open(BASE / 'visages.json'))
for k, b in BOITES.items():                      # les 24 clés, images présentes ou non
    vis[k] = [[*b]] if b else []
dbg = Image.new('RGB', (1375, 1760), (15, 15, 15))
for i, k in enumerate(sorted(slugs)):
    b = BOITES.get(k, [])
    im = Image.open(slugs[k]).resize((275, 440))
    d = ImageDraw.Draw(im)
    if b:
        d.rectangle([b[0] * 275, b[1] * 440, b[2] * 275, b[3] * 440], outline=(0, 255, 120), width=3)
    d.text((6, 418), k, fill=(0, 255, 120))
    dbg.paste(im, (i % 5 * 275, i // 5 * 440))
    vis[k] = [[*b]] if b else []
dbg.save(BASE / 'qa/planche-visages.jpg', quality=88)
if '--update' in sys.argv:
    json.dump(vis, open(BASE / 'visages.json', 'w'), ensure_ascii=False, indent=1)
    print('visages.json mis a jour')
print('planche debug : qa/planche-visages.jpg')
