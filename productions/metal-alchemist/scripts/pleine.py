"""Une image à taille réelle : pleine.py <9x16|4x5> <sortie.png> <t>"""
import sys
from PIL import Image
from moteur import Film
f = Film(sys.argv[1]); Image.fromarray(f.image(round(float(sys.argv[3]) * 30))).save(sys.argv[2])
