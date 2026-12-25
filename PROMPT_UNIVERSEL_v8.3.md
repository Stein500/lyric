# PROMPT UNIVERSEL DE PRODUCTION LYRICS — v8.3
## « NOËL 5:9 · PAROLE INTACTE · REFRAINS PUIS CLIPS COMPLETS »

**Version autonome et à jour — 25 décembre 2026.** Ce document remplace les consignes de format et de livraison des versions antérieures pour la production `productions/noel-refrains`. Il ne suppose aucun rendu, aucune validation ou aucune mesure non vérifiée.

---

## 0 — PERIMÈTRE ET ORDRE IMMUABLE

1. Produire **10 images de scènes pour Bells of Joy** et **10 images pour Beat wê ce soir**, soit **10 images par vidéo**, pas 10 images partagées entre les deux chansons.
2. Normaliser les copies en **5:9 explicite — 1080 × 1944**, sans déformation, sans étirement et sans couper un visage ou une parole. Conserver les sources originales.
3. Livrer d'abord **un refrain seul pour chaque chanson, séparément**.
4. Livrer ensuite **les clips complets**, un par chanson, avec leur audio maître intégral.
5. Les teasers sont une étape ultérieure : **un teaser unique par chanson**, et chacun doit contenir **totalement le refrain**. Ne jamais le réduire silencieusement à 10 ou 15 secondes si le refrain complet ne tient pas dans cette durée.
6. `Joyeux Noël au Bénin` est un troisième fichier hors du périmètre de cette tâche : ne pas le traiter comme la deuxième chanson.

Les choix déjà validés priment sur ce document. Toute déviation doit être explicitement demandée et consignée.

---

## 1 — HIÉRARCHIE ET ÉTATS

Priorités :

1. orthographe, accents, ponctuation et sens des paroles ;
2. audio maître fourni par l'artiste, jamais généré ni réinterprété ;
3. lisibilité de la parole et visage dégagé ;
4. synchronisation ;
5. esthétique et ornements.

Distinguer toujours **proposé / généré / validé par l'artiste / rendu / contrôlé / livré**. Un fichier existant n'est pas automatiquement conforme. Ne jamais inventer une validation, un OCR, une écoute, un push, un SHA, une durée ou un résultat de contrôle.

---

## 2 — FICHE DE PRODUCTION

Renseigner pour chaque chanson :

```text
TITRE EXACT             : …
ARTISTE À L'ÉCRAN       : … / non confirmé — ne pas inventer
LANGUES                 : …
AUDIO MAÎTRE            : source conservée, durée décodée mesurée
PAROLES ET HORODATAGES  : LRC source, encodage réel
FORMAT                  : 5:9 — 1080 × 1944 — 30 i/s
IMAGES                  : 10 sources + 10 copies normalisées
REFRAIN                 : [début source, fin source]
CLIP COMPLET            : audio intégral + outro défini explicitement
TEASER                  : unique ; refrain intégral obligatoire
```

Pour la production actuelle, les titres sont **Bells of Joy** et **Beat wê ce soir**. Le nom d'artiste à l'écran reste non confirmé : utiliser seulement les badges déjà validés, sans inventer un nom.

---

## 3 — SOURCE, PAROLES ET CRÉDITS

- Décoder les LRC avec leur encodage réel ; pour ces sources, **Windows-1252**. Ne pas réécrire les paroles sources.
- Mesurer la durée audio en décodant le fichier, pas en devinant depuis `[length]` ou les tags.
- Conserver les horodatages fournis. Une fin inconnue reste `null` ou est marquée provisoire ; ne pas inventer une syllabe tenue.
- Le générateur d'images reçoit toujours **NO TEXT AT ALL** : aucun mot, lettre, chiffre, signature, logo ou filigrane.
- Les paroles sont posées par le moteur après génération. Ne jamais superposer une nouvelle typographie sur des paroles peintes.
- **Masquer les lignes de crédit technique présentes dans les LRC**, notamment dans `Beat wê ce soir`. Le mot chanté « Le beat tape fort ce soir » est une parole, pas un crédit : ne pas le masquer par une règle trop large.
- Interdire le crédit technique à l'écran, dans les métadonnées, les tags, les octets bruts et les noms de fichiers. Le scanner doit tester les octets, les noms et les métadonnées lisibles, avec des tests synthétiques à l'envers.
- Ne jamais recopier un crédit masqué dans `verses_map.json`, les captions, les rapports ou les livrables.

---

## 4 — FORMAT 5:9 ET ZONES SÛRES

La sortie de cette production est **1080 × 1944 (5:9)**, 30 i/s, pixels carrés. Ne pas substituer silencieusement 9:16, 1080 × 1920 ou un autre ratio.

- Réserver le haut pour le badge et la médaille sans couvrir les visages.
- Garder les paroles dans une zone bornée, largeur réelle **≤ 740 px**, avec halo opaque et encre choisie selon le fond.
- Ne jamais placer la médaille ou les paroles sur un visage. Les boîtes de visages sont des approximations tant qu'elles ne sont pas relues ; le contrôle doit le dire.
- Si une scène a des visages bas, réduire le défilement vertical ou la taille du bloc, jamais masquer un visage ni supprimer une traduction confirmée.
- Les copies normalisées sont recadrées/redimensionnées sans déformation. Contrôler la vidéo finale, pas seulement les JPG.

---

## 5 — IMAGES, STYLE ET CONTINUITÉ

- Univers de Noël béninois chaleureux, personnages fictifs, tenues fermées, visages visibles.
- Une ancre visuelle et une palette cohérente pour chaque chanson ; pas de photo personnelle sans autorisation écrite.
- Salves de génération limitées à 10 images par tour. Consigner demandées, réussies et échouées.
- Les 10 images d'une vidéo peuvent être réutilisées sur les plans complets. Ne pas régénérer une image simplement pour remplir une durée.
- Pour les clips complets, les substitutions propres au refrain ne s'appliquent pas automatiquement aux autres sections ; documenter toute substitution réellement utilisée.
- Gabarit d'image à adapter pour une future salve :

```text
Vertical 5:9, 1080 x 1944, warm Beninese Christmas celebration, cinematic hyperrealistic
family gathering at night with lanterns, bells, string lights and warm amber light.
Keep the same fictional characters, clothing and visual continuity as the approved reference.
Faces fully visible, closed elegant clothing, no distortion, no cropped forehead.
Keep the upper badge area and the lower lyric area visually calm.
IMPORTANT — NO TEXT AT ALL. No words, letters, numbers, logos, watermarks, signatures,
credits, flags, banners, QR codes, contacts or links anywhere in the image.
One continuous scene, no horizontal band, no pasted panel and no horizontal seam.
```

---

## 6 — CLIP COMPLET ET REFRAINS

### Refrains séparés

- Extraire le refrain complet du maître, sans changer son contenu musical.
- Afficher tous les vers du refrain non masqués, avec leurs traductions confirmées.
- Conserver les médailles de progression, les transitions et les contrôles de collisions.
- Livrer deux fichiers distincts, jamais une vidéo qui mélange les deux chansons.

### Clips complets

- Utiliser **tout l'audio maître**, du début à la fin décodée.
- Afficher tous les vers non masqués de la chanson, pas seulement les six vers du refrain.
- Répartir les 10 images sur toute la durée et réutiliser les scènes si nécessaire.
- Ajouter uniquement l'intro/outro défini dans la fiche ; pour le rendu actuel : titre bref à l'ouverture et carte `MERCI · WTBW` de 5 secondes à la fin.
- Ne pas générer de voix, musique, bruitage ou effet sonore. Le silence de l'outro est une décision de montage, pas un nouveau son.
- Les refrains déjà livrés restent des livrables distincts ; ne pas les remplacer par les clips complets.

### Teasers ultérieurs

- Un seul teaser par chanson, avec le **refrain intégral**.
- Choisir des bornes par écoute et mesurer la durée réelle ; ne pas couper une syllabe pour respecter une durée cible.
- Contrôler à nouveau paroles, visages, médaille, audio et métadonnées sur le teaser.

---

## 7 — MOUVEMENT ET LISIBILITÉ

- Préparer une mise à l'échelle une fois par plan ; ne pas redimensionner ou double-exposer les lettres à chaque frame.
- Aucun flou, extinction, assombrissement ou voile sur les paroles, pendant ou après leur chant.
- Les transitions ne doivent pas brouiller les timings ni découvrir de bord noir.
- Les animations de pétales, lucioles, cœur et médaille restent hors des visages et des paroles.
- Contrôler les accents, contre-formes, accents béninois et la largeur réelle du bloc en 1:1.

---

## 8 — AUDIO, ENCODAGE ET CONTRÔLES

- Source audio : maître de l'artiste, contenu musical conservé ; déclarer toute conversion ou réencodage.
- Clip complet : audio intégral + outro configuré, AAC 48 kHz stéréo ; ne pas dire « audio intact » au sens binaire si le fichier est réencodé.
- Vidéo : H.264, `yuv420p`, BT.709, 30 i/s, `faststart`, métadonnées techniques supprimées.
- Mesurer et publier pour chaque MP4 réel : dimensions, nombre d'images, durée, cadence, codecs, couleur, faststart, noir, gel, LUFS, LRA, crête et corrélation audio.
- Extraire des frames du MP4 final : ouverture, chaque section, refrain, fin et outro. Contrôler chaque vers si possible ; à défaut, nommer précisément ce qui n'a pas été vérifié.
- OCR et écoute humaine restent **non mesurés** si aucun outil ou écoute ne les a réellement effectués.
- Ne pas déclarer « conforme » si une exigence reste non satisfaite.

---

## 9 — GIT, PR ET LIVRAISON

- Travailler uniquement sur la branche de session actuelle ; ne jamais basculer sur une autre branche.
- Versionner les scripts, la configuration et les rapports utiles ; committer et pousser après chaque étape majeure.
- Ouvrir une **pull request depuis la branche de session vers `main`** pour les changements, sans la fusionner automatiquement.
- Les vidéos générées ne doivent pas être ajoutées silencieusement à un commit ordinaire si elles dépassent 50 Mo. Signaler leur poids ; utiliser une release ou une exception explicite compatible avec la limite GitHub de 100 Mio.
- Avant de donner une URL, vérifier `git rev-parse HEAD`, `git ls-remote` et l'existence/taille du blob avec l'API GitHub. Figer les URLs sur le SHA publié.
- Commandes Termux reprenables : `curl -fL --retry 3 -C -`, puis vérification de la taille et du SHA-256. Ne jamais demander de mot de passe ou de token.

Ordre de la livraison finale :

1. titres exacts ;
2. captions et hashtags ;
3. fichiers présentés séparément ;
4. déclaration IA : visuels OUI, audio NON généré, traitements réels ;
5. contrôles et limites réelles ;
6. commandes Termux sur le SHA publié ;
7. prompt v8.3 et scripts de reproduction.

---

## 10 — HISTORIQUE DE LA VERSION

| version | apport |
|---|---|
| v7.0 | clip complet, teaser séparé, source audio et contrôles autonome |
| **v8.3 (2026-12-25)** | format **5:9 1080×1944** explicite ; **10 images par chanson** ; refrains séparés avant clips complets ; teasers uniques avec refrain intégral ; masquage des crédits dans tous les supports ; PR et controls des clips complets | 

**Signature de production :** WTBW ⚡
