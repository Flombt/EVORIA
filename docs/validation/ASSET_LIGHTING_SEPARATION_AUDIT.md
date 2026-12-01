# Audit de séparation des assets naturels et de l’éclairage

**1ᵉʳ décembre 2026** · Dépôt `D:\EVORIA`

## Standard et compétences

Le [standard commun](../art/ASSET_PRODUCTION_STANDARD.md) définit cinq données indépendantes avec leurs propriétaires et preuves. Il couvre géométrie, propriétés physiques, matériau PBR, état environnemental et éclairage HDRP. Il exige une Base Color sans éclairage incrusté, une préparation des réactions applicables et une liste positive d’export excluant les éléments de présentation. Le diagnostic d’un asset existant commence en lecture seule.

Les **35 points d’entrée de compétences** ont été lus et reliés directement au standard. Le YAML d’identification et de découverte est identique à celui d’avant intervention. Les guides spécialisés conservent leurs méthodes propres, notamment la calibration de lumière, l’optique minérale, l’écorce, les limbes et les états de surface. Les règles communes d’encodage et d’export sont renvoyées vers le standard. Les liens de production sont aussi présents dans les règles du dépôt et le pipeline graphique. [AGENTS.md](../../AGENTS.md) · [Index des compétences](../SKILLS_INDEX.md) · [Pipeline graphique](../GRAPHICS_PIPELINE.md)

## Géométrie, studio et prefabs

| Périmètre vérifié | Constat |
|---|---|
| 34 sources ou variantes Blender | 25 fichiers en production, études ou sorties utilisateur et neuf sources représentatives d’archives ont été ouverts avec Blender 5.2.1, scripts automatiques désactivés. Les collections de revue portent les dispositifs de présentation identifiés. Les collections explicitement destinées à l’export n’ont montré aucune caméra, lumière ou pièce de studio reconnue lors du contrôle de type et de nom. |
| 27 FBX de `Assets/_Project` | L’inventaire binaire des objets n’a relevé ni caméra ni lumière. Les modèles et accessoires comprennent les objets de laboratoire livrés séparément. |
| Deux prefabs sérialisés | Le chêne et le hêtre du laboratoire ne comportent ni composant Camera ou Light ni objet nommé comme pièce de studio. La scène de laboratoire porte ses propres caméras, sa source et son Volume. |
| Archives identifiées | 128 FBX et huit prefabs ont été examinés dans les copies de revue et de travail. 127 FBX se lisent sans caméra ni lumière détectée. Un fichier de l’olivier en `stage-final` est incomplet. L’importeur Blender confirme le bloc binaire tronqué. Le FBX de production situé sous `Assets/_Project` a été lu séparément. |
| Herbe et flore | Le GLB d’herbe présent dans l’index Git contient un mesh, sans caméra, lumière ni extension de matériau Unlit. Les deux blockouts du Pack Flore sont des copies identiques de ceux d’`ArtSource`. La flore d’étude, les prairies et les sentiers offrent des sources de présentation à contrôler par liste positive lors de leur premier export de jeu. |

**Correction préventive.** Vingt-trois des 27 importeurs FBX de production laissent `importCameras` et `importLights` activés. Les builders des familles concernées savent désactiver ces options. Appliquer ce réglage sur leurs réimports ciblés et comparer les références et GUID. Continuer à contrôler les noms et la liste des objets exportés pour repérer les plateaux, qui sont des meshes. Laisser le FBX d’olivier incomplet dans le périmètre des archives et prendre le modèle de production comme référence. [Standard d’export](../art/ASSET_PRODUCTION_STANDARD.md#aperçu-blender-et-export-de-jeu) · [Exemple de builder](../../Assets/_Project/Editor/ChestnutLibraryBuilder.cs)

## Base Color et provenance de la lumière

Les **43 cartes Base Color** identifiées sous `Assets/_Project` sont déclarées sRGB. Leur inspection en planches et la lecture des bakes du collet n’ont montré aucun cas manifeste d’un rendu de studio ou d’une ombre portée de scène utilisé comme Base Color. Les bakes examinés séparent normales et occlusion. Les 451 entrées de matériaux relevées dans les sources Blender ont été contrôlées pour les chaînes d’entrée Base Color accessibles. Aucun nœud d’AO ou signal de lumière évident n’a été relevé sur ces chaînes. Les éventuels résidus d’un fichier photographique demandent une vérification par carte. [Bake du collet](../../Tools/Blender/Trees/bake_collar.py) · [Bake du merisier](../../Tools/Blender/Trees/bake_wild_cherry.py)

| Source | Constat | Vérification ou correction ciblée |
|---|---|---|
| Mélèze | La photographie est rendue périodique et son gradient large est retiré. La Base Color conserve une part explicite du résidu de luminance et de sa couleur. | Examiner les fronts d’ombre ou de brillant du cliché d’origine dans la carte isolée. Remplacer les résidus de lumière confirmés par une couleur de matière calibrée. Conserver source, normales et AO indépendantes. [Générateur de l’écorce](../../Tools/Blender/Trees/larch_materials.py#L67) |
| Hêtre | La carte est principalement procédurale. Elle reçoit une contribution locale, bornée et atténuée par un fondu issue d’une photo. | Comparer la carte avec et sans cette contribution si une orientation fixe se lit à nouveau en faisant tourner la lumière. [Générateur de l’écorce](../../Tools/Blender/Trees/beech_materials.py#L37) |
| Séquoia | La photo contribue par un résidu de chroma à la couleur. La luminance filtrée sert au relief. | Conserver ce découpage et vérifier les résidus colorés du prélèvement lors de la qualification de la carte. [Générateur de l’écorce](../../Tools/Blender/Trees/sequoia_surfaces.py#L67) |

## Cartes de données et matériaux HDRP

Les 24 matériaux sérialisés et lisibles de `Assets/_Project` utilisent `HDRP/Lit`. Les deux matériaux foliaires du chêne et les deux du hêtre référencent chacun la carte d’épaisseur de leur espèce et une configuration translucide avec profil de diffusion. L’écorce du hêtre possède une carte Coat et son mot-clé. Les preuves de présence et d’usage visuel sont à conserver distinctes.

**Correction confirmée avant mise en jeu des familles concernées.** Sur 95 cartes de données reconnues, **61 ont `sRGBTexture: 1`**. Parmi celles-ci, **26 normales restent en type Default**. Aucune des 61 n’est liée aux 24 matériaux sérialisés inspectés. Elles appartiennent à des ensembles dont la configuration et le raccord matériau sont préparés dans des builders. Une utilisation directement après import sans cette configuration peut fausser les masques, la rugosité, le relief ou la transmission.

| Famille | Cartes de données sRGB | Normales au type Default |
|---|---:|---:|
| Séquoia géant | 13 | 5 |
| Mélèze | 13 | 6 |
| Olivier | 9 | 4 |
| Châtaignier | 7 | 3 |
| Baobab | 7 | 3 |
| Érable sycomore | 7 | 3 |
| Merisier | 5 | 2 |

Exécuter la configuration du builder sur une copie de travail, vérifier les types et canaux des textures dans l’inspecteur, puis reporter les seules modifications d’import nécessaires. Comparer les masques isolés, le relief en lumière rasante et la transmission. Associer les `.meta` existants et comparer leurs GUID avant réintégration. [Exemple de réglages du séquoia](../../Assets/_Project/Editor/GiantSequoiaLibraryBuilder.cs#L61) · [Exemple des cartes du mélèze](../../Assets/_Project/Editor/LarchLibraryBuilder.cs#L68)

## Réponse aux sources et états environnementaux

Le Player de laboratoire du hêtre a produit **29 captures** avec Unity `6000.6.2f1`, Direct3D 12 et RTX 5070 Ti Laptop. Les vues de contrôle à 2560 × 1440 montrent les changements de lumière entre aube, couvert et nuit, ainsi que l’aspect en contre-jour. Les ombres et la réponse spéculaire changent avec les presets du laboratoire. Le couvert reprend le ciel de ce laboratoire. La nuit du build rejoué reste très sombre. Ces observations qualifient les presets disponibles. [Rapport et captures de référence du hêtre](trees/TREE_BEECH_HERO_01.md)

Les vues sec et humide ont la même pose et couvrent `0,500 m` de la caméra à la cible. Elles montrent un contraste marqué de couleur apparente et de brillance. Les presets `Overcast` et `WetSurfaces` changent aussi l’angle, l’intensité du soleil et l’exposition. Le contrôle de mouillage isolé doit garder ces paramètres fixes et varier uniquement le champ reçu. La [calibration de laboratoire](../../Assets/_Project/Scripts/Environment/Trees/TreeLaboratoryLighting.cs#L60) fournit les réglages à reprendre.

- **Mouillage.** Les arbres testés exposent des paramètres locaux et plusieurs composants du laboratoire transmettent un mouillage. Pour le jeu, vérifier les connexions au fournisseur déclaré et la composition des propriétés de matériau. Châtaignier, baobab, sycomore, pin et saule peuvent réinitialiser un bloc entier dans certains états. Si plusieurs effets écrivent au même emplacement, composer leurs propriétés et tester séchage avec un autre effet actif. [Châtaignier](../../Assets/_Project/Scripts/Environment/Trees/ChestnutEnvironment.cs#L144) · [Sycomore](../../Assets/_Project/Scripts/Environment/Trees/SycamoreEnvironment.cs#L170) · [Baobab](../../Assets/_Project/Scripts/Environment/Trees/BaobabEnvironment.cs#L139)
- **Neige.** Le séquoia dispose de pièces de neige contrôlées séparément. Le sapin possède une entrée de charge et des cas de laboratoire. Plusieurs autres arbres disposent de données d’exposition ou de rétention. Tester la liaison et la disparition des dépôts dans la scène réellement jouée, notamment sous abri. [Séquoia](../../Assets/_Project/Scripts/Environment/Trees/SequoiaEnvironment.cs#L75) · [Sapin](../../Assets/_Project/Scripts/Environment/Trees/SilverFirEnvironment.cs#L70)
- **Éclairage global.** Les preuves de rendu contrôlées appartiennent au laboratoire et à ses presets. Pour la vallée, vérifier la réaction aux fournisseurs de soleil, lune, atmosphère, indirect et météo, ainsi que le comportement des ombres et reflets lorsque ces sources évoluent. Conserver les preuves d’éclairage et de propriétés séparément.

## Portée et reproductibilité

Les constats d’assets correspondent à la copie active et aux archives identifiées ci-dessus. L’audit se déroule en lecture seule sur géométries, textures, prefabs, importeurs et sources. Chaque correction repérée cible une donnée ou un réimport. La copie du dépôt déclare toujours Unity `6000.2.13f1`, le manifeste demande HDRP `17.6.0` et le verrou local fixe HDRP `17.2.0`. La vérification visuelle du Player porte sur son build déjà produit. Les prochains essais d’admission relèvent l’éditeur et le package effectif de la scène au moment de la mesure. [Versions et intégration](../../.agents/skills/evoria-advanced-geology-ground-engineering/references/unity/delivery.md)

Le contrôle documentaire a vérifié l’unicité et la destination des 35 liens, l’identité du YAML, les ancres modifiées et la validation du catalogue géologique. Le Player peut reproduire les captures dans un dossier de travail distinct.

```powershell
$evoriaBeechAudit = Join-Path ([IO.Path]::GetTempPath()) 'evoria-audit-hetre'
rtk proxy 'D:/EVORIA/Builds/TreeLaboratoryBeech/TreeLaboratory.exe' -batchmode -screen-fullscreen 0 -logFile "$evoriaBeechAudit.log" -evoria-beech-lab $evoriaBeechAudit -evoria-beech-captures-only
```
