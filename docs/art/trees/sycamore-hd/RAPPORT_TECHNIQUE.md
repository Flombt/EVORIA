# EVORIA · Érable sycomore haute fidélité

Maître éditable MODEL_ONLY de la série « Arbre version 2 ». La collection `EVORIA_Acer_Pseudoplatanus_HD` peut être ajoutée à un fichier Blender vierge. L’individu réemploie le graphe ligneux historique du taxon, graine **729061**, dans un gabarit d’environ 23,4 m de haut avec un couvert élargi. [Fichier Blender](<../../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Acer_Pseudoplatanus_HD.blend>) · [Anatomie](ANATOMIE.md) · [Analyse des références](ANALYSE_REFERENCES.md) · [Contrôle qualité](../../../validation/trees/EVORIA_Acer_Pseudoplatanus_HD.md)

## Utilisation dans Blender

Le pivot `Anchor_Ground · Z up` est à `(0, 0, 0)`. La source est en mètres. Pour placer l’arbre, aligner le pivot au niveau du terrain au collet, puis vérifier les appuis des racines affleurantes. Le fût, le collet et les départs épais sont soudés. Les guides sont classés par axe dominant, racines, charpentières et ramifications. Les pousses et le catalogue de seize limbes conservent leurs objets sources.

Sélectionner `Anchor_Ground · Z up` dans l’Outliner, puis ouvrir **Propriétés de l’objet → Propriétés personnalisées**.

| Commande | Valeur d’auteur | Effet |
|---|---:|---|
| Couverture | 1 | Module le nombre de paires de feuilles et leurs pétioles sur les axes présents. |
| Rameaux fins | 1 | Active les pousses supplémentaires et les organes rattachés. |
| Jeunes feuilles | 0,34 | Modifie la proportion de jeunes variantes parmi les cohortes éclairées, intermédiaires et ombragées. |
| Microrelief | 1 | Dose le grain et le déplacement fin de l’écorce, avec une intensité adaptée à l’âge du tissu. |

| Image de la timeline `EVORIA_PREVIEW` | Cadrage et calque |
|---|---|
| 1, 11, 21, 31 | Quatre faces horizontales en calque `Diffuse`. |
| 41 et 51 | Vue depuis le sol et vue en plongée. À 41, comparer `Diffuse` et `Canopy · Backlight`. |
| 61 et 91 | Collet et charpentière en calque `Diffuse`. Les parties enfouies se placent sous le pivot. |
| 71 et 81 | Fût à environ 38 cm sous `Bark · Grazing left` et `Bark · Grazing right`, puis plaque à 7 cm en mode Solide pour constater le relief. |
| 101 | Pétioles et nœuds opposés en calque `Twig · Diffuse`. |
| 111 et 116 | Feuille entière puis près de la nervure à environ 8 cm en calque `Leaf · Diffuse`. |
| 121 | Verso sous une source à travers le limbe en calque `Leaf · Transmitted`. |

Les témoins de revue référencent les mêmes maillages que l’arbre. Les calques, lumières et caméras sont locaux à son aperçu.

## Géométrie et matériaux

1. **Bois porteur.** Le guide historique définit le collet, les arcs asymétriques et la hiérarchie. Les trajectoires sont adaptées en largeur et hauteur. Une union voxel métrique raccorde les racines, le fût et les gros départs. Le bas de fût est rééchantillonné avant le déplacement. Les rameaux effilés prolongent les axes jusqu’aux points de croissance validés.
2. **Exfoliation.** Des champs métriques produisent des plateaux gris-brun d’âges différents, des fissures interrompues, des plages locales de périderme exposé et des anciennes insertions. Les lèvres décollées sont ancrées à la surface évaluée. La rugosité, le déplacement de surface et la couleur varient par tissu. Le fil s’oriente progressivement sur les racines et les charpentières.
3. **Feuilles.** Le contour asymétrique et les trajets des nervures contraignent la triangulation. La courbure, la variation locale de section et le profil d’épaisseur sont calculés sur les deux faces. Un attribut de nervation distingue grandes nervures et secondaires, et une trame procédurale fournit les veines les plus fines et la cuticule. La banque varie l’âge, la taille et la déformation de véritables limbes à cinq lobes.
4. **Matériau foliaire.** La couleur combine face, âge, chlorophylle et tissu vasculaire. La composante translucide est amortie le long des nervures. L’épaisseur locale calculée à partir des deux faces entre dans le modèle de couche mince d’EEVEE. [Réglages de matière EEVEE](https://docs.blender.org/manual/vi/5.2/render/eevee/material_settings.html)
5. **Architecture de l’instance.** Les lames sont instanciées dans un prototype sur des pétioles modélisés, puis assemblées avec le bois du seul prototype. Les douze prototypes sont ensuite instanciés à l’échelle de l’arbre. Les rangs de couverture et de rameau conservent les positions des autres pousses lorsqu’une commande varie.

[Construction du modèle](../../../../Tools/Blender/Trees/produce_sycamore_hd.py) · [Limbes et matériau](../../../../Tools/Blender/Trees/sycamore_hd_leaf.py) · [Pétioles et instanciation](../../../../Tools/Blender/Trees/sycamore_hd_crown.py) · [Écorce](../../../../Tools/Blender/Trees/sycamore_hd_bark.py)

## Reproduction

Depuis `D:/EVORIA`, avec Blender 5.2.1 et un chemin de travail disponible.

```powershell
rtk proxy 'D:/Applications/Blender/blender.exe' --offline-mode --disable-autoexec --background --factory-startup --python-exit-code 1 --python 'Tools/Blender/Trees/produce_sycamore_hd.py' -- --output '.evoria-work/sycamore-hd/sycamore-work.blend'
```

Le maître vise l’inspection Blender à pleine qualité. Les comptages réels, la géométrie évaluée et la mémoire observée figurent au [contrôle qualité](../../../validation/trees/EVORIA_Acer_Pseudoplatanus_HD.md).
