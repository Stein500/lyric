#!/usr/bin/env python3
"""Construit les deux cartes de vers « Bonne et heureuse année 2027 » (paroles variées).

V1 et V2 : deux variantes de souhaits, calées sur la durée du mix (107,08 s).
Aucun crédit technique ; badge TechStein <-> WTBW ; carte finale « BONNE ET HEUREUSE ANNÉE 2027 ».
"""
import json, pathlib

BASE = pathlib.Path(__file__).resolve().parents[1]
DUREE = 107.08

# horaires étagés sur la durée du mix (debut, fin)
HORAIRES = [(2, 13), (13, 24), (24, 35), (35, 46), (46, 57), (57, 68), (68, 79), (79, 90), (90, 100)]

V1 = ["Bonne et heureuse année 2027",
      "Que cette année soit de lumière",
      "2027, année de grâce",
      "Que la joie soit votre part",
      "Année de victoire et de vie",
      "Bonne année à tous, heureuse année",
      "Que vos rêves s'épanouissent",
      "2027, année bénie",
      "Bonne et heureuse année 2027"]

V2 = ["2027 nous est arrivée",
      "Bonne et heureuse année",
      "Que la lumière guide vos pas",
      "Année 2027, année de feu",
      "Souhaits de bonheur et de paix",
      "Heureuse année, bonne année",
      "Que 2027 soit de victoire",
      "Tous nos vœux de lumière",
      "Bonne et heureuse année 2027"]


def construire(paroles, nom):
    vers = []
    for i, (a, b) in enumerate(HORAIRES):
        vers.append(dict(lrc=a, debut=a, fin=b, disponible=True, texte_source=paroles[i],
                         texte_affiche=paroles[i], traduction=None, recale=False,
                         refrain=(i in (0, len(paroles) - 1)), id=f'v{i+1:02d}', debut_source=a))
    json.dump(vers, open(BASE / f'verses_map_annee_{nom}.json', 'w'), ensure_ascii=False, indent=1)
    return vers


for nom, paroles in (('v1', V1), ('v2', V2)):
    v = construire(paroles, nom)
    print(nom, len(v), 'vers')
print('cartes année générées')
