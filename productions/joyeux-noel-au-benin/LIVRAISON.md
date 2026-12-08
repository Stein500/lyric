# LIVRAISON — Joyeux Noël au Bénin, V2 anime (v7.6 §12)

## Identité écran

**Joyeux Noël au Bénin — Le Cœur en Or**

Signature visuelle : **WTBW** uniquement. « Treblo » ne figure pas à l'écran dans le
clip, le teaser ni les covers ; il demeure seulement la métadonnée artiste du MP3.

## Caption + 12 hashtags

Joyeux Noël au Bénin 🎄 Sous les lanternes de Cotonou, la famille danse, partage et
célèbre la vie. Même sans gros budget, on a le cœur en or ✨
#JoyeuxNoel #Benin #Cotonou #Noel #WTBW #LeCoeurEnOr #Anime #AfroNoel #Famille #Paix #Bonheur #Celebration

## Livrables V2 rendus et contrôlés

| Livrable | Spécification | Chemin |
|---|---|---|
| Clip anime | 1080×1920 · 30 i/s · 113,67 s · 3410 frames · 81 Mo | `livrables/clip-joyeux-noel-au-benin.mp4` |
| Teaser unique | 1080×1920 · 30 i/s · 10,00 s · 300 frames · 8,8 Mo | `livrables/teaser-joyeux-noel-au-benin.mp4` |
| MP3 + cover | 48 kHz stéréo · CBR 320k · APIC carrée | `livrables/joyeux-noel-au-benin-le-coeur-en-or-treblo.mp3` |
| Cover verticale | 928×1152, texte IA natif | `covers/cover-verticale-anime.jpg` |
| Cover carrée | 1024×1024, APIC, texte IA natif | `covers/cover-carree-anime.jpg` |
| Planche de contrôle | 18 tuiles, 3240×2880 | `livrables/planche-contact.jpg` |

## Innovation et IA

La continuité chromatique anime à trois plans et le chaos déterministe piloté par RMS
ont été annoncés avant génération dans `INNOVATION.md`. Les 20 fonds anime sont IA,
sans texte ; paroles et WTBW sont composités par le moteur. Le maître musical est
conservé et n'a jamais été généré ; les réencodages AAC/MP3 sont déclarés.

## Contrôles

Voir `CONTROLES.md` : durée, frames, encres, noir, gel, faststart, APIC et contrôle
visuel de l'absence de « Treblo » sur les visuels. Calage à l'écoute : non mesuré.

## Termux curl

Le bloc unique à copier dans `TERMUX-CURL.md` reprend automatiquement après une coupure
réseau, ou après un redémarrage de Termux, grâce à `.part` + `curl -C -`. Il reste actif
et réessaie toutes les 10 secondes, puis vérifie SHA256 avant chaque renommage final.
Les URLs sont figées sur `f5529fc26930c56eb35c18d3973b4abbf3a489b9`.
