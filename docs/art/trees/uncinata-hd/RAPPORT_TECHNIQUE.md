# EVORIA · Pin à crochets haute fidélité

Maître éditable `MODEL_ONLY` de la série « Arbre version 2 ». La collection `EVORIA_Pinus_Uncinata_HD` est enregistrée comme asset Blender. Elle porte un adulte vigoureux de pinède claire subalpine au printemps et en été. [Fichier Blender](<../../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Pinus_Uncinata_HD.blend>) · [Analyse botanique et corpus](ANALYSE_REFERENCES.md) · [Contrôle qualité](../../../validation/trees/EVORIA_Pinus_Uncinata_HD.md)

## Utiliser le modèle

Ouvrir le fichier ou ajouter sa collection d’asset dans Blender. La cote de plantation est l’origine `(0, 0, 0)` de `Anchor_Ground · Z up`. Le modèle utilise les mètres et l’axe Z vertical. Placer l’origine au niveau du terrain sous le collet et contrôler l’appui des racines affleurantes. La scène d’auteur conserve les axes botaniques et les modules. La scène `EVORIA_PREVIEW` porte l’éclairage, le plan de référence et les caméras.

Dans l’Outliner, sélectionner `Anchor_Ground · Z up` et ouvrir **Propriétés de l’objet → Propriétés personnalisées**. Les trois réglages d’auteur sont à 1.

| Propriété | Plage | Effet |
|---|---|---|
| Aiguilles | 0 à 1 | Fait varier le nombre de pousses couvertes par les paires d’aiguilles, à distribution stable. |
| Rameaux fins | 0 à 1 | Fait varier les pousses supplémentaires. Supprime ensemble le bois fin et le feuillage qui dépend de ces pousses. |
| Microrelief | 0 à 1,5 | Dose le bump et le déplacement submillimétrique de l’écorce. Les fissures, plaques et cicatrices de la structure sont réglées dans leur groupe Geometry Nodes. |

| Image de la timeline | Cadrage |
|---|---|
| 1, 11 | Arbre entier sous deux azimuts opposés |
| 16, 18 | Couronne depuis le sol et en plongée |
| 21 | Collet, appuis et moignons |
| 31 | Cicatrice et fissures dans la zone des 20–50 cm. Choisir `Bark · Grazing left` ou `Bark · Grazing right` pour faire pivoter la lumière. |
| 41 | Relief géométrique autour d’une lèvre d’écaille. Utiliser le mode Solide pour examiner le maillage. |
| 51 | Raccord d’une branche méridionale et ramifications en fond |
| 61, 71 | Paires d’aiguilles et écussons du cône |

## Construction et matériaux

| Niveau | Construction |
|---|---|
| Individu | Graphe `Living tree` de `TREE_MOUNTAIN_PINE_HERO_01`, graine 212946. La largeur varie avec la hauteur. Le calibre décroissant, la courbure de la flèche et les différences entre bras restent issus des axes du pin à crochets. |
| Bois et appuis | Union volumique à 6,2 mm des racines, du fût et des emplantures épaisses. Surface affinée de 5,5 cm à 2,31 m. Des continuations fermées et effilées prolongent les petites branches. Les racines reviennent sous la cote de plantation. |
| Écorce | Champs de déplacement signés sur le bois pour les grands sillons interrompus, plaques courtes, déchirure et nœud. Les coordonnées suivent le fût et se fondent progressivement dans le repère des racines et branches. Des lèvres sont recalées sur la surface évaluée. |
| Matières ligneuses | Couches procédurales de patine, pigments, fissures, usure et humidité du creux. Les variations d’échelle et de rugosité s’appuient sur les attributs du bois. La fréquence fine agit par bump et déplacement. Les palettes distinguent periderme âgé, bois découvert, rameaux et gaines. |
| Feuillage | Douze variantes de pousses. Une paire se compose de deux maillages fermés, avec une face intérieure et une gaine commune rattachée au rameau. La cire, la rugosité et une composante translucide faible distinguent les aiguilles âgées et récentes. |
| Instanciation | Les points possèdent une rotation, une échelle et deux rangs stables. Un groupe Geometry Nodes instancie sur les mêmes points le module de bois et le module assorti d’aiguilles. La naissance est placée dans le bois évalué. |
| Cônes | Attache courte enfoncée dans une branche, axe courbé et écailles phyllotactiques ancrées au rachis. Le bombement, la saillie et le recourbement varient par azimut autour du cône. |

L’auteur réemploie les fonctions de soudure, de matière et d’aperçu du cembro. La préparation des guides, le relief d’écorce et les formes d’organes du pin à crochets se trouvent dans leurs propres modules. [Script de production](../../../../Tools/Blender/Trees/produce_uncinata_hd.py) · [Écorce](../../../../Tools/Blender/Trees/uncinata_hd_bark.py) · [Couronne et cônes](../../../../Tools/Blender/Trees/uncinata_hd_crown.py)

## Rejouer la production

Exécuter depuis `D:/EVORIA` avec Blender 5.2.1 et un chemin de travail disponible.

```powershell
rtk proxy 'D:/Applications/Blender/blender.exe' --offline-mode --disable-autoexec --background 'ASSETS_3D_READY/Trees/TREE_MOUNTAIN_PINE_HERO_01.blend' --python-exit-code 1 --python 'Tools/Blender/Trees/produce_uncinata_hd.py' -- --output '.evoria-work/uncinata-hd/Pinus_Uncinata_work.blend'
```

Le périmètre de ce maître haute définition est la production et l’inspection dans Blender. Les métriques de réouverture et les mesures de densité figurent au [contrôle qualité](../../../validation/trees/EVORIA_Pinus_Uncinata_HD.md).
