# Maître Blender · Arbre 05 · Épicéa commun

[EVORIA_Picea_Abies_HD.blend](<../../../../ASSETS_3D_READY/Trees/Arbre version 2/EVORIA_Picea_Abies_HD.blend>) · [Mesures et contrôles Blender](../../../validation/trees/EVORIA_Picea_Abies_HD.md)

Le maître `MODEL_ONLY` est en mètres, avec Z vertical et le pivot de plantation au collet. La collection `EVORIA_Picea_Abies_HD` est marquée comme asset. La scène d’auteur donne accès aux géométries, aux guides et aux paramètres. `EVORIA_PREVIEW` fournit les cadrages et les lumières de contrôle liés à la même collection.

## Structure et matériaux

| Composant | Construction |
|---|---|
| Fût, collet et raccords | Guides de l’individu `Living tree`, recalés pour donner une carrure plus forte et un couvert plus ample. Fusion des axes d’attache et raffinement de la bande basse jusqu’à 2,52 m. Les familles du bois soudé sont accessibles dans `wood_region` (−1 pour les racines, 0 pour le fût, 1 et 2 pour les zones de branche). |
| Racines, branches et rameaux | Continuations séparées par ordre dans les collections d’asset. Les guides métriques sont regroupés par ordre dans la scène d’auteur. Les points des modules sont fichés dans le bois évalué au voisinage des emplantures. |
| Écorce | Fissures, écailles secondaires et callosités déplacent la géométrie suivant des champs métriques. Les écailles les plus soulevées sont des volumes ancrés dans cette surface. Le shader règle les couches gris-brun, le bois brun roux exposé, le grain fin et l’humidité localisée. Les fines continuations reçoivent un grain proportionné à leur section. |
| Rameaux feuillés | Douze prototypes de rameaux ascendants, latéraux ou retombants. Tous portent des axes hiérarchisés, des coussinets et des aiguilles à quatre faces et à pointe fermée. Les maillages des prototypes sont instanciés en Geometry Nodes. |
| Pousses de l’année | Deux états de matériau partagent les mêmes maillages. Une clé de forme allonge la partie jeune depuis le bois âgé en transportant les aiguilles et leurs attaches. Trois groupes Geometry Nodes consomment les mêmes sites avec des sélections coordonnées entre bois, aiguilles établies et organes récents. |
| Reproduction | Cônes pendants avec pédoncule, rachis et écailles fermées imbriquées. |

Les [réglages dans Blender](PARAMETRES.md) donnent les valeurs d’auteur. Les rangs par site règlent la présence des rameaux et de leurs aiguilles ainsi que l’état des tissus terminaux. L’orientation, l’échelle et la graine de rotation sont évaluées en Geometry Nodes. Les couleurs, la rugosité, la transmission discrète et les microreliefs sont générés par les matériaux et des attributs de géométrie. Les photos et concepts ont servi à l’observation. [Analyse des références](ANALYSE_REFERENCES.md)

## Réemploi des quatre productions

| Source de méthode | Application |
|---|---|
| Mélèze | Fusion des emplantures et du collet, contrôle du relief à l’approche et feuilles denses obtenues par ajout de supports. |
| Pin cembro | Groupes de matière de l’écorce, modules réutilisables et métrique des aiguilles individuelles. |
| Pin à crochets | Distribution sur le bois évalué, densité et population de rameaux réglables de façon coordonnée, observation de la couronne de plusieurs côtés. |
| Érable sycomore | Séparation du studio, des organes et des sources d’auteur. Navigation entre les vues rapprochées et plusieurs orientations, vérification après ajout par collection. |

## Reproduction du maître

Le constructeur local `Tools/Blender/Trees/produce_picea_hd.py` utilise le texte de guides de `ASSETS_3D_READY/Trees/TREE_NORWAY_SPRUCE_HERO_01.blend`. L’exécution d’auteur sélectionne la version locale de Blender 5.2.1, en mode arrière-plan et auto-exécution désactivée. L’option `--out` désigne un nouveau fichier de travail. `--seed` et `--density` permettent de reconstruire les distributions. Les maillages, nœuds, matières et commandes nécessaires à l’ouverture du maître sont stockés dans le fichier livré.

## Revues rapides

Dans `EVORIA_PREVIEW`, passer par les images 1, 11, 21 et 31 pour comparer les faces. Les images 41 et 51 cadrent les rameaux depuis dessous et dessus. À 41, choisir `Canopy · Backlight` pour la lecture en contre-jour. Les images 61 à 91 examinent le collet, l’écorce et une emplanture. Choisir les deux calques rasants à l’image 71. À 101 et 111, choisir `Shoot · Diffuse` pour les aiguilles, coussinets et jeunes pousses. `Cone · Diffuse` montre le témoin du cône à l’image 121.

[Anatomie](ANATOMIE.md) · [Analyse des références](ANALYSE_REFERENCES.md) · [Réglages](PARAMETRES.md) · [Capitalisation](CAPITALISATION.md)
