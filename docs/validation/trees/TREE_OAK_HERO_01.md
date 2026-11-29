# TREE_OAK_HERO_01 · rapport de revue

Revue du 29 novembre 2026. Le chêne vétéran est un candidat intégré pour la Clairière du Grand Chêne. Le statut **Visual Review** maintient l’examen des formes, des surfaces et des LOD avant l’ouverture de la série. [Fiche botanique](../../art/trees/TREE_OAK_HERO_01.md) · [Registre](../../art/trees/README.md) · [Procédures](../../art/trees/PIPELINE.md)

## Blender et anatomie

Blender `5.2.1 LTS` en mode background, Python `3.13.13` embarqué, `bpy` et NumPy. Cycles sur RTX 5070 Ti Laptop par OptiX pour les rendus. Les photos du registre des arbres vétérans ont servi à choisir un houppier étalé, des charpentières asymétriques et un collet large. Le blockout a été examiné dans cinq poses. La branche basse côté clairière a été redressée, l’axe côté ravin a élargi le profil et un axe du haut du houppier a resserré l’ouverture entre les couronnes.

Le maillage principal fusionne le fût, les grosses branches et les racines. La cavité est soustraite dans la géométrie, avec une matière de bois interne. Les pousses et leurs feuilles suivent les axes qui les portent. Les limbes à pétiole court ont des oreillettes et des variantes de croissance et d’usure. Les habitats comprennent mousse en relief, deux épaisseurs de thalles et consoles. La litière reste un objet du décor de laboratoire.

La source livrée a été rouverte et les FBX ont été régénérés avec les mêmes résultats d’audit. Le contrôle a examiné 27 meshes et vérifié zéro triangle dégénéré au seuil de `10⁻¹¹ m²`. Une coupe par rayons à 1,23 m mesure un retrait de 0,528 m du fond de la cavité par rapport aux surfaces latérales voisines. La source contient 17 images empaquetées et 16 assets de limbes ou de pousses réutilisables.

- [Blockout de trois quarts](blender/blockout/04-three-quarter.png) et [rendu de trois quarts](blender/04-three-quarter.png).
- [Profil](blender/02-profile.png), [arrière](blender/03-rear.png), [contre-plongée](blender/05-under-canopy.png) et [branches](blender/09-branches.png).
- [Racines](blender/07-roots.png), [cavité](blender/08-hollow.png), [écorce](blender/11-bark.png) et [rameau en lumière neutre](blender/12-leaf-study.png).
- [Arbre sous éclairage neutre](blender/neutral/04-three-quarter.png) et [racines sous éclairage neutre](blender/neutral/07-roots.png).

## UV, matériaux et bake du collet

Le premier rendu a révélé un UV actif vide après le booléen de la cavité. Le pipeline retire cette carte et active `SurfaceUV`. La reprojection axiale est lissée sur les raccords et le creux a une projection propre. Le LOD0 conserve un déplacement photographique léger. Les scans, les atlas et leurs propriétés d’import sont décrits dans le registre.

Le bake du collet a été exécuté dans Cycles avec une cible de 1 024 × 1 024, une extrusion de cage de 65 mm, une portée de 170 mm et une marge de 12 px. Le transfert sélection-vers-actif couvre 24 627 triangles du LOD0, à partir de 213 678 faces du haut maillage. Les îlots occupent 20,7 % de l’atlas. Le déplacement sur la sculpture va de −23,3 à +25,2 mm. L’étude Blender garde les deux maillages et les îlots `BakeUV`. Le matériau jouable emploie les normales du scan répétable. [Audit du bake](BakeAudit.json) · [Audit des meshes](MeshAudit.json)

## Import, rendu et collisions HDRP

Le FBX est vérifié dans Unity `6000.6.2f1` avec HDRP `17.6.0`. L’étalon mesure 1,000 m sur Y et vérifie également les deux dimensions horizontales. L’origine du prefab correspond au collet. La validation contrôle les liens de matériaux, les UV, les normales, les tangentes et les valeurs de phase et de poids du vent dans les couleurs de sommets.

Les captures proviennent d’un Player Windows x64, Direct3D 12, Ultra, en 2 560 × 1 440 sur la cible HDRP. Le laboratoire applique six états d’inspection. La scène réemploie la caméra d’exploration de Fondation et son réglage des yeux à 1,65 m. Les rayons du Player vérifient séparément tronc, racine émergée et sol.

- [Jour](unity/01-daylight.png), [racines](unity/02-roots.png), [cavité sous ciel couvert](unity/03-hollow.png), [contre-jour](unity/04-backlight.png), [aube](unity/05-dawn.png), [écorce mouillée](unity/06-wet.png) et [nuit](unity/07-night.png).
- Comparaison au même point de vue. [LOD0](unity/08-lod0.png) · [LOD1](unity/09-lod1.png) · [LOD2](unity/10-lod2.png) · [LOD3](unity/11-lod3.png).
- [Configuration des poses](Configuration.txt) · [Rayons de collision](Collisions.txt).

Le buffer de sommets le plus volumineux occupe 10 957 700 octets après la répartition des limbes et petits axes par zone et par taille. L’avertissement D3D12 de saturation du buffer de téléversement a disparu au retest. Les 13 textures référencées par le prefab occupent 61,35 Mio d’après la taille runtime relevée par l’éditeur Unity.

Les suites de Fondation ont passé 2 tests EditMode et 5 PlayMode. Le rig du laboratoire réemploie le réglage d’exploration existant.

## LOD en déplacement

Le Player a rejoué 181 images en recul de 18 à 174 m puis au retour, caméra à Y = 1,65 m, FOV horizontal 82° et biais de LOD 1. Le houppier demeure reconnaissable d’une station à l’autre. À 70 m, le compteur des passes relève 1,23 million de triangles au recul et 1,14 million au retour. Il tombe à 0,73 million à 174 m et remonte à 9,81 millions à la fin du retour. Cette trace réunit les changements de LOD, d’ombres et de culling. L’échantillonnage visuel révèle des trouées plus grandes en haut de couronne au loin. [Trace par image](LodPath.csv) · [Vue à 70 m](unity/motion/lod-path-030.png) · [Vue à 174 m](unity/motion/lod-path-090.png)

## Mesures du Player Windows

Core Ultra 7 255HX, 32 Gio de RAM, RTX 5070 Ti Laptop avec 11 944 Mio détectés par Unity et pilote `32.0.16.2124`. Build de développement en Ultra, Direct3D 12, 2 560 × 1 440, TAA, VSync coupée et résolution fixe. La caméra reste en place et les groupes réemploient le prefab avec les LOD automatiques. Chaque cas comporte 100 images d’échauffement et 180 mesures. Les temps ci-dessous incluent l’attente de fin de rendu HDRP hors écran par lecture d’un pixel. Le p95 est le 171ᵉ échantillon dans l’ordre ascendant.

| Arbres | Rendu achevé p50 / p95 (ms) | Soumission CPU p50 (ms) | SetPass médian | Triangles traités par image |
|---:|---:|---:|---:|---:|
| 0 | 4,14 / 4,67 | 1,15 | 32 | 583 413 |
| 1 | 5,74 / 6,23 | 1,36 | 38 | 8 728 196 |
| 10 | 8,06 / 8,41 | 1,34 | 48 | 23 776 801 |
| 50 | 10,86 / 14,09 | 1,42 | 48 | 48 028 486 |
| 100 | 12,32 / 13,10 | 1,46 | 50 | 60 134 836 |
| 100, ombres du soleil désactivées | 9,48 / 9,89 | 1,25 | 30 | 32 989 057 |
| 100, feuillage masqué | 8,29 / 8,72 | 1,31 | 42 | 42 078 582 |

Le compteur de triangles couvre les passes de la scène, dont les ombres. À 100 arbres, couper les ombres réduit la médiane de 2,84 ms. Masquer le feuillage la réduit de 4,03 ms. Ce dernier essai couvre à la fois la géométrie, le surdessin et les ombres du feuillage. Les textures résidentes du Player totalisent 79,69 Mio dans ces cas. Les allocations Unity passent de 203,89 à 209,37 Mio entre 0 et 100 arbres.

Les compteurs GPU indépendants, render thread et draw calls renvoient zéro dans ce chemin hors écran. Les SetPass et les triangles sont disponibles. Les valeurs mesurées décrivent la scène fixe du laboratoire. Le coût de présentation, le trajet en mouvement et la vallée chargée restent à mesurer pour qualifier la cible de 60 FPS. [CSV brut](FrameSamples.csv) · [Protocole](../../art/trees/PIPELINE.md#build-de-vérification-et-mesures)

## Audit visuel et critères de retest

| Sujet | Vérification et état |
|---|---|
| Silhouette | Port large irrégulier lisible en face, profil et trois quarts. Les principaux axes tiennent d’un LOD à l’autre. Les ouvertures du haut du houppier deviennent plus grandes au LOD3. Le parcours accéléré de recul a été rejoué. Le scintillement fin à vitesse de marche et avec mouvement de vent reste à qualifier. |
| Tronc et racines | Les racines prennent naissance dans le collet et le sol les recouvre à la sortie. La lumière rasante révèle encore une torsion des fibres sur plusieurs raccords à moins de 1 m. Une retouche locale des îlots ou un mélange des textures au collet reste à comparer sur les vues appariées. |
| Cavité et bois mort | La profondeur est modélisée et la lumière change entre parois et fond. La cassure de la branche basse est distincte. Quelques surfaces internes restent trop régulières en macro. Ajouter des éclats et fibres irréguliers à partir de références de bois dégradé, puis comparer sous lumière latérale. |
| Feuilles et habitats | Une passe a arrondi les lobes après la revue du rameau en macro. Les nervures se lisent dans cette étude. En contre-jour HDRP, quelques feuilles très claires demandent encore un réglage de transmission et de brillance. Les pousses lointaines gardent un motif de groupe perceptible. Les thalles et certaines touffes demandent une retouche près du collet avant une validation de haut niveau. |
| Éclairage | La revue vérifie des états statiques du laboratoire. L’eau, la pluie, le vent hiérarchique, les saisons et l’animation des attaches sont des travaux d’intégration ultérieurs. Les attaches exposées couvrent la cavité et deux fourches. |

La prochaine revue compare les retouches du collet et du bois creux, les animations de vent et la stabilité temporelle des transitions. Les colonies d’abeilles, nids, toiles, modules de débris supplémentaires, variantes de station et imposteur pourront rejoindre la bibliothèque après validation du candidat. L’essai actuel porte sur Windows. La qualification sous Metal et la validation d’une scène de vallée représentative restent ouvertes.

## Provenance et versionnement

Les fichiers `.blend`, `.fbx`, `.png` et `.jpg` sont couverts par les attributs Git LFS existants et les `.meta` Unity ont été vérifiés. La source principale occupe environ 144 Mio, sous le seuil par fichier de tous les plans documentés. Le quota de stockage du dépôt devra être vérifié lors d’une éventuelle publication. Les opérations de cette mission sont locales. [Registre des licences](../../ASSET_REGISTER.md) · [Limites Git LFS par fichier](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage)
