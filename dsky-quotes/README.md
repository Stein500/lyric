# DSKY QUOTES 🇧🇯

> **Citations — C. Jésutondji Samuel Stein « Dsky »** · Lyriciste · Bénin
> Série de quotes 100 % IA : portrait fidèle (aucune modification du visage), fonds réinventés,
> typographie professionnelle incrustée par programme (Playfair Display & Montserrat).

---

## 📁 Structure

```
DSKY-QUOTES/
├── citations/
│   └── citations_corrigees.md     ← les 41 citations corrigées & affinées (féminins marqués)
├── assets/
│   ├── bases/                     ← visuels IA générés à partir des photos originales
│   ├── photos-originales/         ← photos sources (photos studio + dossiers Samu / Samuel)
│   └── fonts/                     ← Playfair Display + Montserrat (OFL)
├── salve-01 … salve-04/
│   ├── post/                      ← 1080×1350 (4:5) — feed IG / FB
│   └── story/                     ← 1080×1920 (9:16) — story / statut WhatsApp
├── salve-05/                      ← citation 41 (la finale) + couverture cover-post/cover-story
├── salve-0N.json                  ← métadonnées (texte, style, base) de chaque salve
├── compose.py                     ← moteur de composition (texte, badge, signature, drapeau 🇧🇯)
├── cover.py                       ← générateur de couverture
├── push.sh                        ← push main + branche légère en 1 commande
└── README.md
```

## 🎨 Direction artistique (style « mix »)

| Style | Ambiance | Usage |
|---|---|---|
| `LUXE` | noir & or, chiaroscuro | citations fortes, dignité, argent |
| `MINIMAL` | dégradés doux, épuré | réflexions, relations |
| `AFRO` | couleurs du Bénin, énergie urbaine | punchlines, fierté, humour |

**Charte** : badge pilule `DSKY 🇧🇯` (drapeau béninois vectorisé) en haut à gauche ·
numéro de la citation à droite · citation centrée dans le tiers supérieur ·
signature `C. JÉSUTONDJI SAMUEL STEIN — LYRICISTE · BÉNIN` en bas.

## 🔁 Reproduire / étendre

```bash
# 1. Générer les bases IA (une par citation, visage préservé) → assets/bases/base-XX.jpg
# 2. Renseigner salve-0N.json (num, style, base, text)
# 3. Composer :
python3 compose.py 01     # → salve-01/post/*.jpg + salve-01/story/*.jpg
```

## 🗺️ Planning des salves

- [x] **Salve 01** — citations 1 → 10
- [x] **Salve 02** — citations 11 → 20 *(photos réelles de l'auteur, grading cinéma par citation)*
- [x] **Salve 03** — citations 21 → 30 *(fonds studio/cinéma régénérés, texte hors visage)*
- [x] **Salve 04** — citations 31 → 40 *(les 3 photos studio d'origine, 10 fonds uniques)*
- [x] **Salve 05** — citation 41, la finale *(+ couverture « PENSÉES d'un Lyriciste béninois »)*

---

© 2026 C. Jésutondji Samuel Stein — Visuels générés par IA d'après les photos de l'auteur.
Polices : SIL Open Font License.


---

# 🎤 SAISON 2 — « Le voyage du parolier » (45 → 54)

- **Format** : Story 1080×1920 uniquement
- **Images** : 100 % IA (scènes anonymes — silhouettes, objets, foules) — aucune photo de l'auteur
- **Citations** : écrites par l'IA pour l'auteur, dans sa voix de lyriciste
- **Nouveauté** : barre CTA intégrée — *Like · Commente · Partage · Abonne-toi*
- **Moteur** : `compose_s2.py` + `saison-02.json` → `saison-02/story/`

---

# 🖤 Les Vraies (55 → 64)

- **Format** : Story 1080×1920 uniquement — `saison-02/story/`
- **Citations** : thèmes imposés par l'auteur, écrits dans sa voix (*l'argent, le cœur, la rue…*)
- **Visuels** : 100 % IA anonymes, une ambiance par citation

---

# 🎨 Série ART (65 → 90)

Série ART I→IV (65 → 100). La citation est **typographiée par l'IA à l'intérieur de l'œuvre elle-même**
(effet chic, vocabulaire simple). Le code n'ajoute plus que le branding : badge `DSKY 🇧🇯`,
N°, signature, drapeau et barre CTA dans la bande basse — moteur `compose_art.py`.

*Lisibilité d'abord : lettres grandes, horizontales, fort contraste.*

| # | Thème | Style de l'œuvre |
|---|---|---|
| 65 | Le travail | constructivisme russe |
| 66 | La passion | anime flamboyant |
| 67 | La musique | BD africaine |
| 68 | La famille | Disney/Pixar |
| 69 | Les faux amis | ligne claire (ombre au poignard) |
| 70 | Le temps | Art Déco |
| 71 | Le silence | estampe ukiyo-e |
| 72 | Pardonner | vitrail gothique |
| 73 | Temps & argent | Bauhaus / style suisse |
| 74 | La jalousie | timbre gravé |
| 75 | L'amour vrai | Ghibli aquarelle |
| 76 | L'échec | affiche de film |
| 77 | La discipline | comics américain |
| 78 | La vérité | papercut renard & loup |
| 79 | La mère | mosaïque kente |
| 80 | Le rêve | fresque urbaine |
| 81 | La trahison | néo-noir cinématographique |
| 82 | L'ami & ta place | huile, bar feutré |
| 83 | Le boulot | affiche suisse |
| 84 | Le sourire qui sauve | supérette africaine la nuit |
| 85 | Tomber amoureux | gouache, taxi au crépuscule |
| 86 | Les petits bonheurs | illustration conte |
| 87 | La déception | comic book noir & rouge |
| 88 | Les rêves reportés | anime nostalgique |
| 89 | Les masques | nature morte baroque |
| 90 | Le vrai amour | cuisine à 1 h du matin |
| 91 | Le capital confié | huile Caravaggio (ailes noires) |
| 92 | Les secrets | surréalisme Magritte |
| 93 | La réussite | escalier de marbre dans la brume |
| 94 | Le serpent | miniature persane |
| 95 | L'aube de la ville | marché de l'aube |
| 96 | La pluie | aquarelle nocturne, tôle |
| 97 | L'honnêteté | linogravure taximan |
| 98 | Le je t'aime des nôtres | photo familiale |
| 99 | Le message relu | photo nocturne |
| 100 | Le masque de l'argent | portrait baroque doré |
| 101 | Les deux rires | pop art (Warhol) |
| 102 | Le conseiller | théâtre d'ombres wayang |
| 103 | L'argent & la rue | crépuscule, deux mondes |
| 104 | L'acteur | expressionnisme muet |
| 105 | Le but du quartier | affiche foot rétro |
| 106 | L'appel de loin | nocturne, téléphone ancien |
| 107 | Vingt ans | mains au marché |
| 108 | La paix signée | jazz Harlem |
| 109 | Le nom | sceau de cire |
| 110 | L'heure juste | Catrina au sablier |
| 111 | La confiance fêlée | kintsugi à l'or |
| 112 | La main sous la nappe | noces N&B |
| 113 | Le SMS de paie | risographie |
| 114 | Le vieux père | cyanotype |
| 115 | Le visage du matin | Art Nouveau (Mucha) |
| 116 | Le bonjour banal | quai de gare années 50 |
| 117 | Le projet murmuré | sumi-e |
| 118 | La dignité | studio Sidibé 1960 |
| 119 | La clé de la confiance | mosaïque byzantine |
| 120 | Le miroir du matin | marbre antique |
| 121 | Ton prime c'est maintenant | affiche boxe rétro |
| 122 | Le défi grandit | chevalier & dragon |
| 123 | Le bon moment | constructivisme |
| 124 | La peur grossit | pulp comic |
| 125 | Champion du report | affiche satirique |
| 126 | Rétréci | théâtre |
| 127 | Vite fait, fait | forge |
| 128 | Un toi debout | affiche WPA |
| 129 | L'abonnement au doute | pop art |
| 130 | Changer de propriétaire | Art Déco |
| 131 | Le distributeur vide | film noir surréaliste |
| 132 | La porte entrouverte | photo N&B |
| 133 | Le soleil gratuit | affiche voyage 50s |
| 134 | Le havre | marine au phare |
| 135 | La petite faim | nature morte baroque |
| 136 | Les 20 % | photo domestique |
| 137 | Meuble / pensée | photo conceptuelle |
| 138 | La larme | film noir |
| 139 | Le non propre | rose refusée |
| 140 | La plante du voisin | gouache narrative |
| 141 | Le bateau de papier | macro billet-bateau |
| 142 | La montre fondue | montre Dalí |
| 143 | Les masques à prix | photo conceptuelle |
| 144 | Le forage de joie | mère & fils, heure dorée |
| 145 | La porte intérieure | clé-billet & miroir |
| 146 | L'invité sans argent | gravure ancienne |
| 147 | Partir pour toi | escalade à l'aube |
| 148 | Les ficelles | constructivisme |
| 149 | Le portefeuille du père | tirelire-lion |
| 150 | La couronne qui coule | couronne dans le sable |
| 151 | Qui lit sur toi | manguier & marché |
| 152 | Le diplôme au tiroir | nature morte |
| 153 | La correction | tableau-fenêtre |
| 154 | Les langues du marché | gamin & costards |
| 155 | Le passeport | néo-noir néon |
| 156 | Qui ne pas prêter | linogravure |
| 157 | Mère / prof / rue | double exposition |
| 158 | Le premier salaire | mains calleuses |
| 159 | Les refus notés | couloir de portes |
| 160 | Quand tu as faim | forge |
| 161 | L'homme pressé | portail des nuages |
| 162 | Celui qui crie | oni & moine |
| 163 | Le feu de paille | braises |
| 164 | L'eau calme | dragon du fleuve |
| 165 | Le vent et le soleil | esprit & déité |
| 166 | Celui qui écoute | taverne de guilde |
| 167 | La maison au feu | esprit-flamme |
| 168 | Le tambour | taiko géant |
| 169 | Les trois saisons | sanctuaire |
| 170 | Les jambes de la vérité | renard à neuf queues |
| 171 | La poignée de main | corridor & corbeaux |
| 172 | Réunion | salle en deux moitiés |
| 173 | Le vrai et le faux | rose vs serpents |
| 174 | Les deux masques | bal masqué |
| 175 | La disparition | coffret & fumée |
| 176 | Le coin de la taverne | brinde & murmure |
| 177 | La lumière de la chance | bannière royale |
| 178 | Le conseil de la nuit | lanterne & roue |
| 179 | La marmite vide | bol fumant sous la pluie |
| 180 | Dix ombres | feu de camp |
| 181 | En phase ? | festival flou |
| 182 | Le miroir retourné | terrasse à l'aube |
| 183 | Tes gestes le crient ⭐ | miroir & lumières |
| 184 | Droite | reine au fil d'or |
| 185 | Le cœur embellit | marchande rapiécée |
| 186 | Le parfum | roses fanées |
| 187 | Le vrai maquillage | rire doré |
| 188 | Sans savoir pourquoi | la jarre portée |
| 189 | Laide, vraiment ? | garde vs noble glacé |
| 190 | La jalousie | masque fendu |
| 191 | Le chien | voleur acculé |
| 192 | Le pain du travail | ouvrier vs voleur |
| 193 | L'argent à jambes | pièces ailées |
| 194 | Le nom vide | monument effrité |
| 195 | Les mains de fumée | butin emporté |
| 196 | À la porte | gardes masqués |
| 197 | La nuit ou le matin | route en deux |
| 198 | La main qui vole | balance & braises |
| 199 | Les portes verrouillées | grille sous la pluie |
| 200 | Le tambour muet | village en cercle |
| 201 | Chaque pierre | route aux gargouilles |
| 202 | En secret | jardinier & arbre-vision |
| 203 | Les mouches | graine sous cloche |
| 204 | Sans discours | forêt-cathédrale |
| 205 | Le fleuve et la flaque | vallée miroir |
| 206 | L'arme qui ne s'émousse pas | samouraï |
| 207 | Ton travail parle | forgeron |
| 208 | Avant de semer | crieur de moisson |
| 209 | Ton calme | porte & curieux |
| 210 | Sans microphone | moisson & anneaux |
| 211 | La flèche en cendres | archer maudit |
| 212 | Le champ vide | compteur de récoltes |
| 213 | Le trousseau de clés | œil à la serrure |
| 214 | Le premier fan | l'ombre qui suit |
| 215 | Leur miroir | bal des reflets |
| 216 | Vrais vs masques | deux couloirs |
| 217 | Son propre grenier | soufflet de nuit |
| 218 | L'arme | souffle en lames |
| 219 | Bon courage | allée des masques |
| 220 | Le bonheur silencieux | fumée au petit matin |
| 221 | Ta tête, pas leur tableau ⭐ | miroir-barbier magique |
| 222 | Des phrases ⭐ | tresses au fil d'or |
| 223 | Rien d'autre à lire | critiques à la loupe |
| 224 | Le lion du miroir | barbier & lion d'or |
| 225 | Toujours ta couronne | trois amis aux cercles d'or |
| 226 | La même coupe | clones vs tresses |
| 227 | L'arrosoir | afro-jardin |
| 228 | Avant que tu parles | sortie de barbier |
| 229 | La signature | raie à l'encre d'or |
| 230 | Ton drapeau personnel | tresses au vent |
| 231 | Le banc gris | ta photo dorée |
| 232 | La langue est gratis | marchand de murmures |
| 233 | Le cercle de fumée | oiseaux-murmures |
| 234 | La galerie | cadres vides |
| 235 | La bête affamée | rumeur à la porte |
| 236 | L'engrais d'or | l'arbre qui pousse |
| 237 | Sa propre cour | le doigt & le balai |
| 238 | Le sablier | longues-vues |
| 239 | Après, ils sourient | lampadaire |
| 240 | La publicité gratuite | panneau de fumée |

Textes intégraux : `citations/citations_corrigees.md` (sections Série ART, ART II, ART III).

---

© 2026 C. Jésutondji Samuel Stein — Visuels 100 % IA. Polices : SIL Open Font License.

### 📱 Version TIKTOK (`saison-02/tiktok/` — moteur `compose_art_tt.py`)
Mêmes œuvres, mais branding remonté en **zone sûre TikTok** : signature + CTA terminent à ~1630 px,
**290 px libres en bas** pour le pseudo / la légende / le titre musical de TikTok — rien n'est masqué.
| 241 | La méchante de l'histoire | robe rouge au palais |
| 242 | Donne-la quand même | route de l'aube |
| 243 | Le poids du non | balance plume / cœur d'or |
| 244 | Elle se lève | voile d'ivoire |
| 245 | Ne baisse pas les yeux | crépuscule du palais |
| 246 | Leur arrangement | fils coupés |
| 247 | La fin de leurs avantages | porte dorée |
| 248 | Celle qui refuse | théâtre, couronne |
| 249 | La distance reste | marches au soleil levant |
| 250 | Dans la tienne, libre | miroir couronné |
| 251 | Le visage attire le regard | deux femmes au salon |
| 252 | Lampe sans huile | lampe vide et chandelle |
| 253 | Jusqu'à ce qu'elle parle | invités qui se détournent |
| 254 | Le foyer | table et feu de cheminée |
| 255 | Âme en paix | calme au milieu de la fête |
| 256 | La prière du matin | prière à l'aube |
| 257 | La vraie vilaine | miroir au reflet dur |
| 258 | La tempête | prière, orage dehors |
| 259 | La main qui aide | pain partagé à la porte |
| 260 | Toujours belle | le bal, sourire lumineux |
| 261 | Bâtis en silence | brique d'or à l'aube |
| 262 | La graine cachée | semis et arbre géant |
| 263 | Le foyer paisible | maison vs palais glacé |
| 264 | Ne brûle pas demain | métier à tisser |
| 265 | Bâti avec foi | prière et plan doré |
| 266 | Les fondations parlent | pierre d'assise, racines |
| 267 | En dedans, en dehors | lampe astiquée |
| 268 | Silence et prières | gratitude, maison achevée |
| 269 | Sans m'excuser | l'ouvrière fière |
| 270 | Racines discrètes | arbre en coupe |
| 271 | Une pause | chambre, thé, matin |
| 272 | Guéris d'abord | sommeil, braise |
| 273 | Sans culpabilité | chaise longue, châle |
| 274 | La nuit la plus longue | nuit vers aube |
| 275 | L'atelier secret | rayons d'or sur le lit |
| 276 | Âmes patientes | prière, bol fumant |
| 277 | Ton corps combat | main sur le cœur |
| 278 | Comme l'aube | fenêtre au levant |
| 279 | Les vrais amis | visite au chevet |
| 280 | Le dernier mot | porte dorée, manteau |
| 281 | Cœur de reine | halo, vie simple |
| 282 | Née avec toi | couronne sous vitrine |
| 283 | Un non complet | paume levée |
| 284 | Le vrai prix | étiquette arrachée |
| 285 | Ne brade jamais | bijouterie fermée |
| 286 | Silence d'or | doigt sur les lèvres |
| 287 | Maison entière | plaid et thé |
| 288 | Pas trop chère | diadème, barrière |
| 289 | Choisis-toi | clé dorée au levant |
| 290 | Commence haut | couronne au miroir |
| 291 | La magie dort en toi | cœur d'étoiles, château |
| 292 | L'étoile filante | balcon du royaume |
| 293 | Le grand feu | poing d'entraînement |
| 294 | Le sort le plus fort | sceptre levé |
| 295 | Les héros ont peur | escaliers sous l'orage |
| 296 | La plume | bibliothèque enchantée |
| 297 | L'ombre en respect | lanterne contre l'ombre |
| 298 | Elles forgent | relevée, braises |
| 299 | Cœurs qui rêvent grand | trio d'héroïnes |
| 300 | Toi l'étoile | tour sous les étoiles |
| 301 | Le grenier vert | moringa, panier tressé |
| 302 | Le réchauffeur | gingembre et tasse fumante |
| 303 | La fraîcheur | citrons au bois |
| 304 | Le baume en pot | aloé au pot de terre |
| 305 | Le repas en paix | papaye ouverte |
| 306 | La veilleuse | ail et mortier |
| 307 | Le feu doré | curcuma en poudre |
| 308 | Le rouge qui calme | bissap et calices |
| 309 | Le panier suspendu | baobab à l'aube |
| 310 | Le soir doux | citronnelle au matin |
| 311 | À l'ombre | moringa suspendu |
| 312 | Les dix minutes | ail écrasé |
| 313 | Sous couvercle | gingembre au feu doux |
| 314 | Le révélateur | curcuma + poivre |
| 315 | À froid | baobab eau froide |
| 316 | Trésors volatiles | tasse couverte |
| 317 | L'eau tiédie | miel dans tasse |
| 318 | Le rouge sans feu | bissap nocturne |
| 319 | La sève jaune | gel d'aloé pur |
| 320 | Fin de sauce | moringa en fin de feu |
| 321 | L'ancre | réveil chambre bleue |
| 322 | Le dernier café | tasse au soleil matin |
| 323 | Hors champ | téléphone posé nuit |
| 324 | Le territoire | lit réservé sommeil |
| 325 | L'étalonnage | face au lever du soleil |
| 326 | Le frais | chambre sombre fraîche |
| 327 | La pause juste | hamac sieste |
| 328 | La soupe du soir | dîner léger bougie |
| 329 | Le souffle | respiration lente |
| 330 | La grâce du retour | livre sous lampe |
| 331 | À la sortie du four | pizza fumante noir |
| 332 | À deux mains | double burger noir |
| 333 | Le test des frites | cône frites noir |
| 334 | Le croustille | poulet frit noir |
| 335 | La vraie maison | sauces noir |
| 336 | Le nouveau spot | rue noire feu |
| 337 | Suis le feu | shawarma noir |
| 338 | Le plat du jour | cloche vapeur noir |
| 339 | À deux | plateau partagé noir |
| 340 | La dernière gorgée | glace noir |
| 341 | Le miel éternel | pot de miel v4 |
| 342 | Le test de l'œuf | œuf dans l'eau v4 |
| 343 | La voisine gênante | banane + fruits v4 |
| 344 | Le sel invisible | sel dans café v4 |
| 345 | Le pompier blanc | lait anti-piquant v4 |
| 346 | Le nettoyant jaune | citron anti-ail v4 |
| 347 | Le gardien moelleux | pain sur gâteau v4 |
| 348 | Le faux coupable | pomme + patates v4 |
| 349 | Le bouclier vert | citron avocat v4 |
| 350 | L'oignon tranquille | oignon frais v4 |
| 351 | L'eau claire | riz rinçant v4 |
| 352 | Hors du froid | tomates fenêtre v4 |
| 353 | Le bouquet vivant | basilic en eau v4 |
| 354 | Le bain de soie | chocolat bain-marie v4 |
| 355 | La pause du jus | steak au repos v4 |
| 356 | Le sel du début | sel pâtes v4 |
| 357 | Le velvet | beurre dans sauce v4 |
| 358 | Le yaourt doux | marinade blanche v4 |
| 359 | Le rattrapage | citron anti-sel v4 |
| 360 | Le fil tranchant | couteau aiguisé v4 |
| 361 | Le parfum d'abord | flacon soirée v4 |
| 362 | La fraîcheur gratuite | savon déo v4 |
| 363 | Le détail qui dit | bracelet cuir v4 |
| 364 | Le repassage | chemise blanche v4 |
| 365 | Le luxe imposable | sourire miroir v4 |
| 366 | Les chaussures parlent | chaussures cirées v4 |
| 367 | On la regarde d'abord | vitrine nuit v4 |
| 368 | Elle | femme de dos v4 |
| 369 | L'épargne plaisir | tirelire cadeau v4 |
| 370 | L'entrée | entrée salle v4 |
| 371 | La planche | gainage 30 s v4 |
| 372 | Les pompes | 10+10 v4 |
| 373 | Les squats | 20/jour v4 |
| 374 | L'échauffement | 5 min v4 |
| 375 | Le chrono | 10 min/jour v4 |
| 376 | Le repos | 1 jour off v4 |
| 377 | Les crunchs lents | lents v4 |
| 378 | Les fentes | 10/jambe v4 |
| 379 | Le superman | 30 s v4 |
| 380 | Ton corps est la salle | sans matériel v4 |
| 381 | L'amour qu'on goûte | marmite vapeur 100% IA |
| 382 | Le secret transmis | carnet recettes 100% IA |
| 383 | La fête partagée | pain partagé 100% IA |
| 384 | Le goût d'abord | cuillère sauce 100% IA |
| 385 | La pâte repose | pâte torchon 100% IA |
| 386 | La patience à petit feu | sauce mijote 100% IA |
| 387 | Les mains de grand-mère | farine 4 mains 100% IA |
| 388 | Le cœur sans recette | herbes salade 100% IA |
| 389 | Le gâteau qui répare | gâteau amandes 100% IA |
| 390 | Le bonheur servi | table bougies 100% IA |
| 391 | Le meilleur ingrédient | épices marmite 100% IA+CTA |
| 392 | L'odeur de l'enfance | fillette casserole 100% IA+CTA |
| 393 | La table remplie | table du dessus 100% IA+CTA |
| 394 | Pas de mesure | livre recettes 100% IA+CTA |
| 395 | La sauce de l'autre | deux amies cuillère 100% IA+CTA |
| 396 | Les ratés | gâteau brûlé 100% IA+CTA |
| 397 | Ce que la journée a séparé | famille marmite 100% IA+CTA |
| 398 | Le plat qui console | bol bougie 100% IA+CTA |
| 399 | Les mains en or | pétrissage farine 100% IA+CTA |
| 400 | Le goût qui reste | grand-mère cuisine 100% IA+CTA |
| 401 | Ce que la terre fait pousser | récoltes 100% IA+CTA |
| 402 | Le soleil qu'on goûte | pêche coupée 100% IA+CTA |
| 403 | La mangue ne crie jamais | mangues mûres 100% IA+CTA |
| 404 | Prendre son temps | bananes fenêtre 100% IA+CTA |
| 405 | La santé invitée | panier fruits 100% IA+CTA |
| 406 | Chaque fruit a sa saison | figues branche 100% IA+CTA |
| 407 | La fraise bien mûre | fraises bol 100% IA+CTA |
| 408 | L'arbre généreux | cueillette pommes 100% IA+CTA |
| 409 | Cinq minutes de paix | mandarine spirale 100% IA+CTA |
| 410 | Un peu de soleil | mangue offerte 100% IA+CTA |
| VIDÉO 401-410 | FRUITS montage xfade | 25,7 s badge clignotant + musique |
| 411 | Le riz dans la salière | salière bois 100% IA+CTA plein écran |
| 412 | Le marc de café | marc + plante 100% IA+CTA plein écran |
| 413 | Le vinaigre blanc | bouteille 100% IA+CTA plein écran |
| 414 | Le dentifrice magique | cuillère argent 100% IA+CTA plein écran |
| 415 | Le sachet de thé usé | sachets spa 100% IA+CTA plein écran |
| 416 | Le vieux journal | chaussures journal 100% IA+CTA plein écran |
| 417 | Le sèche-cheveux | étiquette bocal 100% IA+CTA plein écran |
| 418 | La chaussette orpheline | valise verre 100% IA+CTA plein écran |
| 419 | Les pinces à linge | paquet pince 100% IA+CTA plein écran |
| 420 | La craie dans le placard | craie linge 100% IA+CTA plein écran |
| VIDÉO 411-420 | OBJETS v3 plein écran | 25,7 s badge clignotant + musique |
| 421 | Le titre des secrets | herbes + marmite 100% IA format série |
| 422 | Secret 1 — le goût | cuillère 100% IA + commentaire |
| 423 | Secret 2 — le sel | pincée 100% IA + commentaire |
| 424 | Secret 3 — l'oignon | oignons fondus 100% IA + commentaire |
| 425 | Secret 4 — l'ail | ail doré 100% IA + commentaire |
| 426 | Secret 5 — le temps | mijotage 100% IA + commentaire |
| 427 | Secret 6 — les herbes | effeuillage 100% IA + commentaire |
| 428 | Secret 7 — l'eau de cuisson | bouillon 100% IA + commentaire |
| 429 | Secret 8 — le repos | plat hors feu 100% IA + commentaire |
| 430 | Secret 9 — l'amour | assiette servie 100% IA + commentaire |
| 431 | La transmission | deux femmes cuisine 100% IA format série |
| 432 | Astuce 1 — l'oignon au frais | bac légumes 100% IA + commentaire |
| 433 | Astuce 2 — le riz rincé | riz eau claire 100% IA + commentaire |
| 434 | Astuce 3 — les bananes séparées | banane détachée 100% IA + commentaire |
| 435 | Astuce 4 — les tomates hors frigo | tomates soleil 100% IA + commentaire |
| 436 | Astuce 5 — le couteau aiguisé | pierre aiguisage 100% IA + commentaire |
| 437 | Astuce 6 — l'eau des pâtes | eau bouillante 100% IA + commentaire |
| 438 | Astuce 7 — le citron | mains citron 100% IA + commentaire |
| 439 | Astuce 8 — la viande qui repose | rôti papier 100% IA + commentaire |
| 440 | Astuce 9 — l'astuce partagée | carnet recette 100% IA + commentaire |
| 441 | Le langage du cœur | casque partagé 100% IA format série |
| 442 | Note 1 — la lettre à tous | vinyle lit 100% IA + commentaire |
| 443 | Note 2 — le refrain qui répare | chant cuisine 100% IA + commentaire |
| 444 | Note 3 — comme le bon vin | caisse vinyles 100% IA + commentaire |
| 445 | Note 4 — le silence consolé | casque sofa 100% IA + commentaire |
| 446 | Note 5 — le même rythme | danse pieds nus 100% IA + commentaire |
| 447 | Note 6 — les chambres silencieuses | piano nuit 100% IA + commentaire |
| 448 | Note 7 — sans frontière | concert foule 100% IA + commentaire |
| 449 | Note 8 — la playlist des souvenirs | cassette photos 100% IA + commentaire |
| 450 | Note 9 — le langage des âmes | lever soleil 100% IA + commentaire |
| 451 | La tenue simple | dressing 100% IA format série |
| 452 | Recette 1 — la chemise blanche | cintre 100% IA + commentaire |
| 453 | Recette 2 — l'uniforme des bons jours | jean baskets 100% IA + commentaire |
| 454 | Recette 3 — le foulard | soie nouée 100% IA + commentaire |
| 455 | Recette 4 — trois couleurs max | portant neutre 100% IA + commentaire |
| 456 | Recette 5 — la robe noire | cintre 100% IA + commentaire |
| 457 | Recette 6 — le repassage | fer à repasser 100% IA + commentaire |
| 458 | Recette 7 — les chaussures | ballerines mocassins 100% IA + commentaire |
| 459 | Recette 8 — l'allure | tenue assurance 100% IA + commentaire |
| 460 | Recette 9 — l'intemporelle | dressing minimal 100% IA + commentaire |
| 461 | Plus loin que les moyens | mère et fils uniforme 100% IA format série |
| 462 | Pas 1 — la classe qui forme | salle modeste 100% IA + commentaire |
| 463 | Pas 2 — le sacrifice silencieux | cartable aube 100% IA + commentaire |
| 464 | Pas 3 — le cahier usé | crayon court 100% IA + commentaire |
| 465 | Pas 4 — pieds nus maillot national | coureur latérite 100% IA + commentaire |
| 466 | Pas 5 — la valeur de tout | ballon chiffons 100% IA + commentaire |
| 467 | Pas 6 — un pays qui se lève | écoliers aube 100% IA + commentaire |
| 468 | Pas 7 — recommencer chaque matin | révisions lampe 100% IA + commentaire |
| 469 | Pas 8 — le titre avant le podium | boxeuse coach 100% IA + commentaire |
| 470 | Pas 9 — le monde applaudira | diplôme fierté 100% IA + commentaire |
| 471 | Les herbes oubliées | rebord plantes 100% IA format série |
| 472 | Feuille 1 — le persil | poignée persil 100% IA + commentaire |
| 473 | Feuille 2 — la ciboulette | ciseaux sauce 100% IA + commentaire |
| 474 | Feuille 3 — le basilic | mortier main 100% IA + commentaire |
| 475 | Feuille 4 — thym et laurier | cuillère bois 100% IA + commentaire |
| 476 | Feuille 5 — la coriandre | ciselage 100% IA + commentaire |
| 477 | Feuille 6 — la cébette | planche cébette 100% IA + commentaire |
| 478 | Feuille 7 — ail et gingembre | mortier pierre 100% IA + commentaire |
| 479 | Feuille 8 — la menthe | feuille vapeur 100% IA + commentaire |
| 480 | Feuille 9 — la signature | herbes suspendues 100% IA + commentaire |
| 481 | Comme un frère | ébouriffage humour 100% IA format série |
| 482 | Anecdote 1 — le témoin courageux | mariage 100% IA + commentaire |
| 483 | Anecdote 2 — la carrière complète | chauffeur nuit 100% IA + commentaire |
| 484 | Anecdote 3 — silence professionnel | épaule regard caméra 100% IA + commentaire |
| 485 | Anecdote 4 — candidat pas recruteur | entretien 100% IA + commentaire |
| 486 | Anecdote 5 — le karaoké de l'amitié | karaoké 100% IA + commentaire |
| 487 | Anecdote 6 — la suite jamais venue | banc bouquet 100% IA + commentaire |
| 488 | Anecdote 7 — meilleur ami de l'année | sacs shopping 100% IA + commentaire |
| 489 | Anecdote 8 — elle pleure les films | soirée films 100% IA + commentaire |
| 490 | Anecdote 9 — pour toujours | coucher soleil 100% IA + commentaire |
| 491 | Son bon ami | parents salon 100% IA format série |
| 492 | Histoire 1 — le DJ a cru | danse mariage 100% IA + commentaire |
| 493 | Histoire 2 — commerce déséquilibré | pull feu de camp 100% IA + commentaire |
| 494 | Histoire 3 — on verra | café téléphone 100% IA + commentaire |
| 495 | Histoire 4 — premier rôle coulisses | théâtre 100% IA + commentaire |
| 496 | Histoire 5 — le roi des 2h du matin | réveil nuit 100% IA + commentaire |
| 497 | Histoire 6 — frites généreuses | resto frites 100% IA + commentaire |
| 498 | Histoire 7 — le coach | canapé tactique 100% IA + commentaire |
| 499 | Histoire 8 — la dernière ligne | liste café 100% IA + commentaire |
| 500 | Histoire 9 — promotion permanente | banc coucher soleil 100% IA + commentaire |
| 501 | L'essentiel | chien et chat canapé 100% IA format série |
| 502 | Patte 1 — la fidélité | chien porte 100% IA + commentaire |
| 503 | Patte 2 — le patron | chat fauteuil 100% IA + commentaire |
| 504 | Patte 3 — les yeux du chien | promenade parc 100% IA + commentaire |
| 505 | Patte 4 — le spectacle de la pluie | chat rebord 100% IA + commentaire |
| 506 | Patte 5 — le cœur tout neuf | chiot couverture 100% IA + commentaire |
| 507 | Patte 6 — les vieux chiens | labrador genoux 100% IA + commentaire |
| 508 | Patte 7 — le ronron | calin chat 100% IA + commentaire |
| 509 | Patte 8 — l'accueil | retour maison 100% IA + commentaire |
| 510 | Patte 9 — sans conditions | chat et chien tapis 100% IA + commentaire |
| 511 | L'aube d'une maison | balcon lever soleil 100% IA format série |
| 512 | Aube 1 — la force tranquille | marche assurée 100% IA + commentaire |
| 513 | Aube 2 — ce que tu vaux | café regard direct 100% IA + commentaire |
| 514 | Aube 3 — la victoire du matin | miroir matin 100% IA + commentaire |
| 515 | Aube 4 — s'aimer chaque jour | lecture fenêtre 100% IA + commentaire |
| 516 | Aube 5 — prise de hauteur | colline vent 100% IA + commentaire |
| 517 | Aube 6 — la douceur armure | mains réconfort 100% IA + commentaire |
| 518 | Aube 7 — le visage de l'histoire | femme mûre rire 100% IA + commentaire |
| 519 | Aube 8 — le bagage léger | marché paniers 100% IA + commentaire |
| 520 | Aube 9 — debout exemplaire | horizon doré 100% IA + commentaire |
| 521 | La haine est lourde à porter | sac banc aube 100% IA format série |
| 522 | Chemin 1 — le poison de la vengeance | bateau papier main 100% IA + commentaire |
| 523 | Chemin 2 — se rappeler sans saigner | journal cuir fenêtre 100% IA + commentaire |
| 524 | Chemin 3 — la clé du pardon | colombe clé 100% IA + commentaire |
| 525 | Chemin 4 — la distance pansement | plage marche 100% IA + commentaire |
| 526 | Chemin 5 — parler avant que ça crie | amis banc écoute 100% IA + commentaire |
| 527 | Chemin 6 — la fissure lumière | plante vitre fissurée 100% IA + commentaire |
| 528 | Chemin 7 — ouvrir la porte | porte amis lumière 100% IA + commentaire |
| 529 | Chemin 8 — victoire sans victime | méditation balcon 100% IA + commentaire |
| 530 | Chemin 9 — debout à la fin | sommet colline 100% IA + commentaire |
| 531 | Le temps qui attend | chemin doré marche joyeuse 100% IA format série |
| 532 | Rattrapage 1 — le rêve en attente | boîte chaussons ballet 100% IA + commentaire |
| 533 | Rattrapage 2 — la seconde des retrouvailles | terrasse amies rire 100% IA + commentaire |
| 534 | Rattrapage 3 — les mots de la veille | téléphone photo famille 100% IA + commentaire |
| 535 | Rattrapage 4 — la retrouvaille intérieure | miroir reflet sourire 100% IA + commentaire |
| 536 | Rattrapage 5 — le moment qui rattrape tout | danse cuisine 100% IA + commentaire |
| 537 | Rattrapage 6 — marche le temps t'attend | parc lanternes crépuscule 100% IA + commentaire |
| 538 | Rattrapage 7 — le rendez-vous en retard | pont pierre couple 100% IA + commentaire |
| 539 | Rattrapage 8 — les petites choses | lettre tasse fenêtre 100% IA + commentaire |
| 540 | Rattrapage 9 — pile à temps | clocher fleuri aube 100% IA + commentaire |
| 541 | Le non et le je t'aime | rue néon dos regard 100% IA format série |
| 542 | Règle 1 — on ne fait pas courir | lampadaire immobile 100% IA + commentaire |
| 543 | Règle 2 — trop tard | téléphone fenêtre nuit 100% IA + commentaire |
| 544 | Règle 3 — mon dos | rue néon marche dos 100% IA + commentaire |
| 545 | Règle 4 — mille pas d'avance | talons asphalte néon 100% IA + commentaire |
| 546 | Règle 5 — pas un jeu | graffiti bras croisés 100% IA + commentaire |
| 547 | Règle 6 — orgueil et cœur | pluie lampadaire 100% IA + commentaire |
| 548 | Règle 7 — le poids de l'absence | mur ombre longue 100% IA + commentaire |
| 549 | Règle 8 — avant le départ | silhouettes main tendue 100% IA + commentaire |
| 550 | Règle 9 — tranquille | toit aube sereine 100% IA + commentaire |
| 551 | Perdu sur la ligne | capuche rue néon pluie 100% IA format série |
| 552 | Vérité 1 — la rue apprend pas l'amour | graffiti néon rose 100% IA + commentaire |
| 553 | Vérité 2 — le dur et la douce | boxeur banc poings bandés 100% IA + commentaire |
| 554 | Vérité 3 — compris en rentrant | salon sombre lampe 100% IA + commentaire |
| 555 | Vérité 4 — la seule paix | néon bleu marche fière 100% IA + commentaire |
| 556 | Vérité 5 — fauché en amour | bar billets néon rouge 100% IA + commentaire |
| 557 | Vérité 6 — un présent pas un boss | foule téléphone pressé 100% IA + commentaire |
| 558 | Vérité 7 — l'appel manqué | vieux téléphone pluie vitre 100% IA + commentaire |
| 559 | Vérité 8 — retenir par la paix | toit aube poings ouverts 100% IA + commentaire |
| 560 | Vérité 9 — pour rester | escalier lumière matin 100% IA + commentaire |
| 561 | Le sanctuaire otaku | chambre mangas écran 100% IA format série |
| 562 | Archétype 1 — tsundere détectée | sakura couettes rougissante 100% IA + commentaire |
| 563 | Archétype 2 — dandere | livre bibliothèque timide 100% IA + commentaire |
| 564 | Archétype 3 — kuudere | écouteurs ville nuit 100% IA + commentaire |
| 565 | Archétype 4 — deredere | pétales sourire rayonnant 100% IA + commentaire |
| 566 | Archétype 5 — co-otaku | couple couverture ramen 100% IA + commentaire |
| 567 | Archétype 6 — himedere | princesse éventail balcon 100% IA + commentaire |
| 568 | Archétype 7 — yandere léger | boîte cœur rose café 100% IA + commentaire |
| 569 | Archétype 8 — senpai remarquée | couloir école doré 100% IA + commentaire |
| 570 | Archétype 9 — arc final | colline ciel doré dos 100% IA + commentaire |
| 571 | Une phrase au poignet | poignets duo café 100% IA format série |
| 572 | Poignet 1 — l'héritage | perles tradi wax 100% IA + commentaire |
| 573 | Poignet 2 — le cuir masculin | manche cuir montre 100% IA + commentaire |
| 574 | Poignet 3 — l'or discret | soie chaîne or 100% IA + commentaire |
| 575 | Poignet 4 — le préfait choisi | cordon médaillon coffret 100% IA + commentaire |
| 576 | Poignet 5 — les jumeaux | couple assorti mains 100% IA + commentaire |
| 577 | Poignet 6 — la victoire touchable | cubaine or bar luxe 100% IA + commentaire |
| 578 | Poignet 7 — les chapitres | pile colorée bras 100% IA + commentaire |
| 579 | Poignet 8 — fait main | artisan perles atelier 100% IA + commentaire |
| 580 | Poignet 9 — le caractère | main ouverte argent 100% IA + commentaire |
| 581 | Le collier qui se remarque | nuque pendentif soie 100% IA format série |
| 582 | Éclat 1 — près du cœur | pendentif cœur or 100% IA + commentaire |
| 583 | Éclat 2 — les rangs tradi | perles tradi foulard wax 100% IA + commentaire |
| 584 | Éclat 3 — la chaîne homme | chaîne or chemise sombre 100% IA + commentaire |
| 585 | Éclat 4 — la patience en cercle | perles velours 100% IA + commentaire |
| 586 | Éclat 5 — le coffret | coffret cadeau collier 100% IA + commentaire |
| 587 | Éclat 6 — l'élégance chuchote | soirée collier bijou 100% IA + commentaire |
| 588 | Éclat 7 — l'or des mères | mère fille héritage or 100% IA + commentaire |
| 589 | Éclat 8 — la minimaliste | chemise blanche chaîne fine 100% IA + commentaire |
| 590 | Éclat 9 — tête haute | menton levé or doré 100% IA + commentaire |
| 591 | Série anime — Se battre | Eren, L'Attaque des Titans 100% IA principale |
| 592 | Voix 1 — Camarades | Kakashi, Naruto 100% IA + indicateur anime |
| 593 | Voix 2 — Déterminée | Hinata, Naruto 100% IA + indicateur anime |
| 594 | Voix 3 — Précieux | Haku, Naruto 100% IA + indicateur anime |
| 595 | Voix 4 — Échange équivalent | Edward, Fullmetal Alchemist 100% IA |
| 596 | Voix 5 — Je t'aime | Violet Evergarden 100% IA |
| 597 | Voix 6 — Sacrifier | Erwin, L'Attaque des Titans 100% IA (base haute rescue) |
| 598 | Voix 7 — Brûle ton cœur | Rengoku, Demon Slayer 100% IA (rescue) |
| 599 | Voix 8 — Je veux vivre | Nico Robin, One Piece 100% IA (rescue) |
| 600 | Voix 9 — Magnifique | Mikasa, L'Attaque des Titans 100% IA finale |
| 601 | Série anime II — Parce que je suis là | All Might, My Hero Academia 100% IA principale |
| 602 | Héros 1 — La douleur | Pain, Naruto Shippuden 100% IA |
| 603 | Héros 2 — Ma voie du ninja | Naruto Uzumaki 100% IA |
| 604 | Héros 3 — Rien ne s'est passé | Zoro, One Piece 100% IA |
| 605 | Héros 4 — Espoir | Itachi, Naruto 100% IA |
| 606 | Héros 5 — Sans regret | Levi, L'Attaque des Titans 100% IA |
| 607 | Héros 6 — L'aide demandée | Nami, One Piece 100% IA |
| 608 | Héros 7 — Fière | Nobara, Jujutsu Kaisen 100% IA |
| 609 | Héros 8 — Merci de m'avoir aimé | Ace, One Piece 100% IA |
| 610 | Héros 9 — Le roi des pirates | Luffy, One Piece 100% IA finale |
| 611 | Rire anime — Le héros pour le fun | Saitama, One Punch Man 100% IA principale |
| 612 | Éclat 1 — Ce n'est pas Zura | Katsura, Gintama 100% IA |
| 613 | Éclat 2 — Explosion | Megumin, Konosuba 100% IA |
| 614 | Éclat 3 — Pas perdu | Zoro, One Piece 100% IA |
| 615 | Éclat 4 — Quand je dors | Zenitsu, Demon Slayer 100% IA |
| 616 | Éclat 5 — Waku waku | Anya, Spy x Family 100% IA |
| 617 | Éclat 6 — Vie tranquille | Saiki 100% IA |
| 618 | Éclat 7 — Après le repas | Goku, Dragon Ball 100% IA |
| 619 | Éclat 8 — La mayo | Hijikata, Gintama 100% IA |
| 620 | Éclat 9 — Blague d'os | Brook, One Piece 100% IA finale |
| 621 | Grand Blue — La liberté c'est la mer | Iori Kitahara 100% IA principale |
| 622 | Vague 1 — La règle du club | fêtes du club 100% IA |
| 623 | Vague 2 — Deux raisons | Kohei Imamura 100% IA |
| 624 | Vague 3 — Ma maison | Chisa Kotegawa 100% IA |
| 625 | Vague 4 — À fond | Iori en course 100% IA |
| 626 | Vague 5 — Le toast | Nanaka Kotegawa 100% IA |
| 627 | Vague 6 — Les amis restent | Azusa Hamaoka 100% IA |
| 628 | Vague 7 — La sincérité | Aina Yoshiwara 100% IA |
| 629 | Vague 8 — Le défi | Iori et Kohei duel 100% IA |
| 630 | Vague 9 — Respire | finale sous-marine 100% IA |
| 631 | Villains — Lumière et ombres | Madara Uchiha 100% IA principale |
| 632 | Villain 1 — L'admiration | Aizen, Bleach 100% IA |
| 633 | Villain 2 — Mon humanité | Dio Brando, JoJo 100% IA |
| 634 | Villain 3 — Les jouets | Hisoka, Hunter x Hunter 100% IA |
| 635 | Villain 4 — Le prince | Vegeta, Dragon Ball Z 100% IA |
| 636 | Villain 5 — Kira | Light Yagami, Death Note 100% IA |
| 637 | Villain 6 — Le changement | Muzan Kibutsuji 100% IA |
| 638 | Villain 7 — La justice | Doflamingo, One Piece 100% IA |
| 639 | Villain 8 — Cendres | Shigaraki, My Hero Academia 100% IA |
| 640 | Villain 9 — Survis | Esdeath, Akame ga Kill 100% IA finale |
| 641 | Reines du jeu — Tout miser | kakegurui-style casino 100% IA principale (lot 1) |
| 642 | Reine 1 — La présidente | impératrice trône baroque 100% IA (lot 1) |
| 643 | Reine 2 — Régner | immortelle verte 100% IA (lot 1) |
| 644 | Reine 3 — Sans peur | pistolière docks néon 100% IA (lot 1) |
| 645 | Reine 4 — Fierté | cercles magiques rouges 100% IA (lot 1) |
| 646 | Reine 5 — La cour | générale blanche et sa cour 100% IA (lot 2) |
| 647 | Reine 6 — Papillon | glycines sourire froid 100% IA (lot 2) |
| 648 | Reine 7 — Le thé et la nuit | portrait jour/nuit 100% IA (lot 2) |
| 649 | Reine 8 — La chasseuse | déesse pourpre vin 100% IA (lot 2) |
| 650 | Reine 9 — Oser | cercle de reines finale 100% IA (lot 2) |
| 651 | Ecchi icônes — Charmes | Rias Gremory, High School DxD 100% IA principale (lot 1) |
| 652 | Charme 1 — Punition | Akeno Himejima, High School DxD 100% IA (lot 1) |
| 653 | Charme 2 — Voie | Ryuko Matoi, Kill la Kill 100% IA (lot 1) |
| 654 | Charme 3 — Liberté | Satsuki Kiryuin, Kill la Kill 100% IA (lot 1) |
| 655 | Charme 4 — Darkness | Darkness, KonoSuba 100% IA (lot 1) |
| 656 | Charme 5 — Bell | Hestia, DanMachi 100% IA (lot 2) |
| 657 | Charme 6 — Aqua | Aqua, KonoSuba 100% IA (lot 2) |
| 658 | Charme 7 — Cosplay | Marin Kitagawa, My Dress-Up Darling 100% IA (lot 2) |
| 659 | Charme 8 — Chizuru | Chizuru Mizuhara, Rent-A-Girlfriend 100% IA (lot 2) |
| 660 | Charme 9 — Vivre | Nico Robin, One Piece 100% IA finale (lot 2) |
| 661 | Vraie amitié — Rien ne s'est passé | Zoro et Kuma, One Piece — poster v3 sans EN/CTA (lot 1) |
| 662 | Vraie amitié — Ordures | Obito, Naruto Shippuden — Vallée de la Fin (lot 1) |
| 663 | Vraie amitié — Je vais te sauver | Ichigo et Rukia, Bleach — Sokyoku (lot 1) |
| 664 | Vraie amitié — Content de t'avoir rencontré | Gon et Killua, Hunter x Hunter (lot 1) |
| 665 | Vraie amitié — Mon corps a bougé tout seul | Deku et Bakugo, My Hero Academia (lot 1) |
| 666 | Vraie amitié — Je peux te porter | Sam et Frodo, SDA — Montagne du Destin (lot 2) |
| 667 | Vraie amitié — Du bien en ce monde | Samwise, SDA — espoir au Mordor (lot 2) |
| 668 | Vraie amitié — Désolée | funérailles du Going Merry, One Piece (lot 2) |
| 669 | Vraie amitié — Le temps qui nous est donné | Gandalf et Frodo, SDA — Moria (lot 2) |
| 670 | Vraie amitié — Belle aventure | adieu au Merry au coucher de soleil, One Piece (lot 2) |
| 671 | Chefs de bande — Gangster | Les Affranchis, hommage Scorsese (lot 1) |
| 672 | Chefs de bande — L'offre | Vito Corleone, Le Parrain (lot 1) |
| 673 | Chefs de bande — Dis bonjour | Tony Montana, Scarface (lot 1) |
| 674 | Chefs de bande — Peaky Blinders | Thomas Shelby, Peaky Blinders (lot 1) |
| 675 | Chefs de bande — Un seul roi | Pablo Escobar, Narcos (lot 1) |
| 676 | Chefs de bande — Le passé | Diavolo, JoJo Golden Wind (lot 2) |
| 677 | Chefs de bande — Rien vu | El Diablo, Suicide Squad (lot 2) |
| 678 | Chefs de bande — Harlem's Paradise | Shades, Luke Cage (lot 2) |
| 679 | Chefs de bande — Merci de m'avoir aimé | Ace, One Piece (lot 2) |
| 680 | Chefs de bande — Le trésor | Gol D. Roger, One Piece finale (lot 2) |
| 681 | Ascensions P1 — Super Saiyan | Goku, Dragon Ball Z (pub 1) |
| 682 | Ascensions P1 — Encore | Eren, L'Attaque des Titans (pub 1) |
| 683 | Ascensions P1 — 1000-7 | Kaneki, Tokyo Ghoul (pub 1) |
| 684 | Ascensions P2 — Roi des pirates | Luffy, One Piece (pub 2) |
| 685 | Ascensions P2 — Hokage | Naruto, Naruto (pub 2) |
| 686 | Ascensions P2 — Jamais abandonner | Asta, Black Clover (pub 2) |
| 687 | Ascensions P3 — Qui a décidé que | Escanor, Seven Deadly Sins (pub 3) |
| 688 | Ascensions P3 — Coeur brûlant | Rengoku, Demon Slayer (pub 3) |
| 689 | Ascensions P3 — Prince | Vegeta, Dragon Ball Z finale (pub 3) |
| 690 | Profite — Gaspillé | George Best (pub 1) |
| 691 | Profite — La vie va vite | Ferris Bueller (pub 1) |
| 692 | Profite — My Way | Frank Sinatra (pub 1) |
| 693 | Profite — Pauvreté | Sénèque (pub 2) |
| 694 | Profite — Le suffisant | Épicure (pub 2) |
| 695 | Profite — Content | Socrate (pub 2) |
| 696 | Profite — Le lion | Muhammad Ali (pub 3) |
| 697 | Profite — Temps limité | Steve Jobs (pub 3) |
| 698 | Profite — Carpe diem | Horace finale (pub 3) |
| 699 | Maîtrise — Ennemi intérieur | Raymond Reddington (pub 1) |
| 700 | Maîtrise — Vengeance maladie | Raymond Reddington (pub 1) |
| 701 | Maîtrise — Peur précieuse | Raymond Reddington (pub 1) |
| 702 | Maîtrise — Limites de la voie | Raymond Reddington (pub 2) |
| 703 | Maîtrise — Connaître ses limites | Raymond Reddington (pub 2) |
| 704 | Maîtrise — Savoir se retenir | Raymond Reddington (pub 2) |
| 705 | Maîtrise — Les cauchemars | Raymond Reddington (pub 3) |
| 706 | Maîtrise — Vivre avec la douleur | Raymond Reddington (pub 3) |
| 707 | Maîtrise — Assumer ses choix finale | Raymond Reddington (pub 3) |
| 708 | Inarrêtable — Grands esprits | Albert Einstein (pub 1) |
| 709 | Inarrêtable — Dictionnaire des fous | Napoléon Bonaparte (pub 1) |
| 710 | Inarrêtable — Veni vidi vici | Jules César (pub 1) |
| 711 | Inarrêtable — Le plan | Mike Tyson (pub 2) |
| 712 | Inarrêtable — 9000 tirs | Michael Jordan (pub 2) |
| 713 | Inarrêtable — Se relever | Serena Williams (pub 2) |
| 714 | Inarrêtable — Encaisser | Rocky Balboa (pub 3) |
| 715 | Inarrêtable — Impossible jusqu'à fait | Nelson Mandela (pub 3) |
| 716 | Inarrêtable — Je reviendrai finale | T-800, The Terminator (pub 3) |
| 717 | Faire avec — Le cancre | Rock Lee, Naruto (pub 1) |
| 718 | Faire avec — Mais je saute | Hinata, Haikyu (pub 1) |
| 719 | Faire avec — Monde imparfait | Roy Mustang, Fullmetal Alchemist (pub 1) |
| 720 | Faire avec — Pas spécial | Mob, Mob Psycho 100 (pub 2) |
| 721 | Faire avec — Réaliste | All Might, My Hero Academia (pub 2) |
| 722 | Faire avec — Polir le talent | Oikawa, Haikyu (pub 2) |
| 723 | Faire avec — Nouvelle main | Naruto, Naruto (pub 3) |
| 724 | Faire avec — Sans regret | Levi, Attack on Titan (pub 3) |
| 725 | Faire avec — Se battre finale | Eren, Attack on Titan (pub 3) |
