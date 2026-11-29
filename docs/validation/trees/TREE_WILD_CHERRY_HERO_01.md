# Validation de TREE_WILD_CHERRY_HERO_01

Merisier de lisière tempérée, seed `418211`. Revue Blender effectuée le 29 novembre 2026 dans Blender `5.2.1 LTS`, Cycles OptiX et RTX 5070 Ti Laptop. Cible Unity `6000.6.2f1` avec HDRP `17.6.0`. [Fiche botanique et photographies](../../art/trees/TREE_WILD_CHERRY_HERO_01.md)

## Anatomie et rendu Blender

Le blockout nu a été rendu de face, de profil, de dos, de dessus, de trois quarts et en contre-plongée à 1,70 m. La géométrie comporte un fût dominant, 13 charpentières, des ramifications jusqu’à l’ordre 5 et 61 851 limbes attachés à des pousses. La revue intermédiaire a conduit à ajouter un éventail intérieur, renforcer la couverture estivale dans l’intervalle botanique des tailles de feuilles, enfoncer les racines distales et arrondir les pétales. L’écorce a reçu des nuances plus chaudes et des lamelles organiques plus fines. [Blockout](wild-cherry/blender/blockout/) · [Rendu naturel](wild-cherry/blender/04-crown.png) · [Sous la couronne](wild-cherry/blender/05-under-canopy.png)

La réouverture du fichier a confirmé 61 851 instances produites par le graphe Geometry Nodes. La cime mesurée atteint 20,053 m au-dessus du pivot, pour une largeur de 11,855 × 12,247 m. Les vues neutres montrent le port sous des angles constants ainsi que le grain de l’écorce à 20 cm. [Face](wild-cherry/blender/neutral/01-front.png) · [Profil](wild-cherry/blender/neutral/02-profile.png) · [Dessus](wild-cherry/blender/neutral/09-top.png) · [Écorce à 20 cm](wild-cherry/blender/neutral/10-bark-grain.png)

- Le fût, les fourches principales et les racines se rejoignent sur un maillage voxelisé à 14 mm, lissé et habillé par projection axiale. Les pousses fines conservent leur continuité paramétrique et une section réduite aux derniers ordres. [Collet](wild-cherry/blender/06-collet.png) · [Écorce](wild-cherry/blender/07-bark.png)
- Les trois scènes de collet contrôlent le passage de surface au sous-sol à pivot constant. Les racines du prefab correspondent au profil du sol plan. Pour ancrer un sujet sur un relief, retoucher les guides du pied et le collider dans la source en gardant le pivot au même point. [Sol plan](wild-cherry/blender/roots-flat.png) · [Pente](wild-cherry/blender/roots-slope.png) · [Loam](wild-cherry/blender/roots-loam.png)
- Les études rapprochées montrent les deux faces, les serrations, les glandes du pétiole, les cinq pétales, les anthères et les dimensions relatives des drupes. La floraison précoce utilise des rameaux nus et les accessoires de fruit sont réservés à leurs états. [Feuilles](wild-cherry/blender/specimen-leaves.png) · [Fleurs](wild-cherry/blender/specimen-flower.png) · [Fruits](wild-cherry/blender/specimen-fruit.png) · [Printemps](wild-cherry/blender/spring.png) · [Automne](wild-cherry/blender/autumn.png) · [Hiver](wild-cherry/blender/winter.png)

## UV, textures et export

Le fichier maître conserve les courbes anatomiques, la sculpture, les nappes de LOD et cinq modules de limbe distribués sur un nuage de points avec Geometry Nodes. Le jeu de feuilles a 1 536 × 1 536 pixels et l’écorce 2 048 × 2 048. Le bois utilise une période axiale de 1,20 m, soit environ 1 707 texels/m le long du fût. La circonférence utilise des répétitions entières et sa densité varie avec le diamètre. Le FBX embarque `SurfaceUV`, `EnvironmentUV` et les couleurs `Wind` en linéaire. La Mask Map HDRP utilise R pour la métallicité à zéro, G pour l’AO, B pour le masque de détail et A pour la smoothness. Les feuilles ont une carte d’épaisseur et deux couleurs intrinsèques partagées, été et automne. [Cartes source](../../../ArtSource/Textures/Trees/Rosaceae/Prunus/avium/) · [Audit des meshes](wild-cherry/MeshAudit.json)

Le bake Cycles sélection-vers-actif a transféré la normale tangentielle et l’occlusion du collet depuis 747 248 faces affinées vers un échantillon de 13 766 triangles du LOD0. Le canevas de 1 024² couvre 35,7 % des pixels, soit environ 278 texels/m sur les îlots. La cage est de 24 mm, la portée de 60 mm et la marge de 12 px. L’étude conserve l’UV unique et les deux surfaces. Le matériau jouable utilise le jeu axial répétable, à densité plus élevée. [Étude éditable de bake](../../../ArtSource/Trees/Rosaceae/Prunus/avium/WildCherryCollet_Bake.blend) · [Mesures de bake](wild-cherry/BakeAudit.json)

| Niveau | Seuil écran | Triangles exportés | Représentation |
|---|---:|---:|---|
| LOD0 | 0,580 | 1 415 950 | Bois fusionné, branches et rameaux fins, limbes courbés et pétioles |
| LOD1 | 0,235 | 376 726 | Bois allégé et échantillon des limbes à silhouette conservée |
| LOD2 | 0,043 | 171 108 | Ramures et limbes découpés simplifiés, sans imposteur |

L’audit Blender n’a relevé aucun triangle inférieur au seuil d’aire de `10⁻¹³ m²` dans les meshes exportés. Les options de floraison, fruit, gomme et microhabitats ont une visibilité séparée des trois LOD d’été. Le collider possède 1 026 triangles sur le fût et les racines. [Source Blender](../../../ArtSource/Trees/Rosaceae/Prunus/avium/TREE_WILD_CHERRY_HERO_01.blend) · [Export](../../../Assets/_Project/Environment/Trees/Rosaceae/Prunus/avium/TREE_WILD_CHERRY_HERO_01.fbx)

## Vent, lumière et saisons

Le prefab utilise un squelette natif avec ancrage fixe, fût, charpentières et pousses. Les feuillages et organes saisonniers héritent du mouvement des pousses. `Wind` encode l’ancrage en R, la flexibilité relative en G, la phase en B et le poids local de mouvement foliaire en A. Les poses du runtime animent les joints, avec une amplitude et une fréquence par étage. Le canal UV auxiliaire contient un indicateur d’exposition en U et la hauteur relative en V pour de futurs dépôts. Les bounds de rendu incluent un débattement conservateur.

L’état saisonnier manuel pilote les ensembles de géométrie et le matériau des feuilles. Le composant reçoit un vent local en m/s dans le repère monde et un mouillage de 0 à 1. Le laboratoire fournit les éclairages et le scénario humide. La neige peut lire les données d’exposition lors d’une future connexion au système météo. Les dépôts de neige, la chute de pétales et la simulation du ruissellement restent prévus. La gomme correspond à un exsudat localisé immobile. [Composant](../../../Assets/_Project/Scripts/Environment/Trees/WildCherryEnvironment.cs)

## Comparaison artistique

Le chêne vétéran du laboratoire a un collet large, une cavité et une couronne étalée. Le merisier garde un fût lisse plus étroit, des bouquets de feuilles moins serrés et des lenticelles transversales. La vue rapprochée expose encore une fusion parfois très lisse à la base des racines et une écorce dont les nuages chromatiques paraissent réguliers sur le côté éclairé. Les petites fleurs de la couronne se lisent mieux à mi-distance, tandis que l’étude de rameau montre les organes à leur échelle. [Chêne de référence](TREE_OAK_HERO_01.md) · [Merisier sous lumière rasante](wild-cherry/blender/07-bark.png)

## Reproduction

Depuis la racine du projet, choisir une destination neuve sous `.evoria-work` ou sur un volume de travail disposant de place.

```powershell
$blender = 'D:/Applications/Blender/blender.exe'
$cherryWork = 'D:/Temp/EvoriaWildCherryRun'
rtk proxy $blender -b --factory-startup --python-exit-code 1 --python Tools/Blender/Trees/produce_wild_cherry.py -- `
  --output "$cherryWork/TREE_WILD_CHERRY_HERO_01.blend" --assets "$cherryWork/export" `
  --renders "$cherryWork/blender" --views 04-crown 06-collet 07-bark specimen-leaves specimen-flower roots-flat roots-slope roots-loam
rtk proxy $blender -b "$cherryWork/TREE_WILD_CHERRY_HERO_01.blend" --python-exit-code 1 --python Tools/Blender/Trees/bake_wild_cherry.py -- `
  --output "$cherryWork/bake" --study "$cherryWork/WildCherryCollet_Bake.blend"
```

`--export-only --assets <nouvelle-destination>` réexporte à partir du `.blend` ouvert. Les retouches du maillage et des modules peuvent être conservées dans ce fichier. Le JSON demeure le point de départ d’une nouvelle génération. Pour reprendre l’asset de jeu dans Evoria, ouvrir la scène de son choix et déposer le prefab depuis `Assets/_Project/Environment/Trees/Rosaceae/Prunus/avium`. Le menu **Evoria → Tree Laboratory → Import Wild Cherry** associe les matériaux, reconstruit les prefabs de la famille et ajoute le sujet de contrôle au laboratoire. [Modèle d’arbre et pièces au sol](../../../Assets/_Project/Environment/Trees/Rosaceae/Prunus/avium/)
