# Registre des assets

| Ressource | Source et auteur | Conditions et récupération | Chemin |
|---|---|---|---|
| Scène, réglages et matériaux de la Fondation | Créés pour Evoria avec l’éditeur Unity | Contenu du projet livré dans le dépôt. Les droits de redistribution du projet relèvent de son propriétaire. | `Assets/_Project/Scenes/`, `Settings/`, `Environment/Materials/` |
| Cubes et colliders de la scène | Primitives natives Unity, Unity Technologies | Fournis par l’éditeur et référencés dans la scène. | `L_PrototypeValley.unity` |
| Ressources HDRP et shader `HDRP/Lit` | Unity Technologies, HDRP `17.6.0` | Le Package Manager résout le package avec Unity 6000.6.2f1. Les fichiers `LICENSE.md` et `Third Party Notices.md` du package décrivent ses conditions. | `Packages/com.unity.render-pipelines.high-definition` |
| Paramètres globaux et Volume par défaut HDRP | Générés par Unity à partir de HDRP `17.6.0` | Fichiers de configuration du projet, avec références aux ressources du package Unity. | `Assets/HDRPDefaultResources/` |
| Capture de la Fondation | Rendu de la caméra de la scène sous Unity HDRP | Preuve de validation du projet. Elle est versionnée avec la documentation. | `docs/images/prototype-valley.png` |
| Pack de 96 effets sonores WAV | Dossier transmis par le propriétaire du projet. Sons synthétisés selon la notice fournie. | La [notice du pack](../Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/LISEZMOI_LICENCE_CC0.txt) indique un régime équivalent CC0 / domaine public et autorise la redistribution sur GitHub. Récupérer les WAV avec Git LFS. | `Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/` |
| Pack de 44 respirations WAV | Dossier `Pack_Sons_Respiration_Personnage_CC0` fourni par le propriétaire. Synthèse acoustique, mono 44,1 kHz, 16 bits. | La [notice fournie](../Assets/_Project/Audio/Pack_Sons_Respiration_Personnage_CC0/LISEZMOI_RESPIRATION_CC0.txt) annonce CC0 / domaine public et autorise la publication sur GitHub. Le jeu utilise le souffle calme, l’effort, la récupération, l’inspiration avant plongée et la reprise d’air. | [Bibliothèque de respiration](../Assets/_Project/Audio/Pack_Sons_Respiration_Personnage_CC0) |
| Pack de 63 modèles procéduraux | `EVORIA_Assets_3D_Blender_Unity`, fourni par le propriétaire du projet | Le [guide fourni](../ArtSource/EVORIA_Assets_3D_Blender_Unity/README.md#licence) indique CC0 / domaine public pour les maillages et scripts. Git LFS fournit les FBX et les formats sources. | [FBX Unity](../Assets/_Project/Environment/AssetPack/Models), [sources](../ArtSource/EVORIA_Assets_3D_Blender_Unity) |

Les matériaux de test sont des teintes opaques éditables. Les meshes, textures, sons et animations externes seront ajoutés lors des jalons qui en ont besoin, après vérification de l’auteur, de la version, de la licence et du droit de placer le fichier source sur GitHub. Les assets soumis à une restriction de redistribution devront être référencés ici avec leur procédure d’acquisition et d’import.

## The First Valley

Bibliothèque originale pour la vallée tempérée de 256 × 256 m. Les fichiers FBX utilisent des unités métriques. La [composition Blender](../tools/first-valley/FirstValley.blend) contient les objets réutilisables et leur mise en scène, et le [rendu de la vallée](../tools/first-valley/first-valley-preview.jpg) montre le résultat dans Cycles.

| Famille | Contenu | Emplacement |
| --- | --- | --- |
| Relief et sol | Maillage du vallon, crêtes lointaines, blocs de granite, rochers moussus, affleurement de schiste, galets, tronc au sol et souche | [Environments](../Assets/_Project/Environment/FirstValley/Environments) |
| Végétation | Pins, bouleaux, chênes, noisetiers, fougères, touffes d’herbe, joncs, fleurs sauvages blanches et violettes, champignons | [Vegetation](../Assets/_Project/Environment/FirstValley/Vegetation) |
| Eau | Surfaces du ruisseau et du bassin, filets d’écume | [Water](../Assets/_Project/Environment/FirstValley/Water) |
| Faune | Cerf, martin-pêcheur et petite tortue. Maillages en pose fixe | [Wildlife](../Assets/_Project/Environment/FirstValley/Wildlife) |
| Surfaces | Huit jeux de textures répétables (couleur, normale, masque), couleur du terrain assemblé et normale de l’eau | [Materials](../Assets/_Project/Environment/FirstValley/Materials) |
| Ambiances | Vent dans la canopée, ruisseau et chants d’oiseaux. Boucles synthétiques de 16 s, WAV mono 44,1 kHz, 16 bits | [Audio](../Assets/_Project/Audio/FirstValley) |
| Assemblage | Relief, eau et placements exportés ensemble dans un seul FBX | [FirstValleyAssembly.fbx](../Assets/_Project/Environment/FirstValley/FirstValleyAssembly.fbx) |

Les maillages, textures, sons et illustrations 3D ont été créés pour EVORIA avec Blender 4.5 LTS et les [sources de génération](../tools/first-valley/). Aucun pack ou enregistrement tiers n’est requis. Les conditions de redistribution restent celles que définira le propriétaire d’EVORIA.

### Importer dans Unity 6.6

1. Récupérer les binaires avec `git lfs pull`. Le dossier `Assets/_Project/` et les fichiers `.meta` correspondants rejoignent le projet Unity ensemble.
2. Dans le projet HDRP, placer `FirstValleyAssembly.fbx` dans une scène de présentation ou sélectionner les modèles individuels dans le panneau **Project**. Le FBX assemblé permet de reprendre les placements complets. Pour les scènes de jeu, utiliser les modèles individuels pour contrôler le chargement et l’optimisation.
3. Créer les matériaux HDRP Lit en associant les textures suffixées `_BaseColor`, `_Normal` et `_Mask` aux champs correspondants. Le masque assemble métal, occlusion ambiante, masque de détail et lissage dans les canaux RGBA. Pour le relief, appliquer `ValleyTerrain_BaseColor` au matériau `Terrain` avec un tiling de `1 × 1`. Activer **Double-Sided** sur les matériaux des feuilles, herbes et ailes.
4. Pour l’eau, utiliser les surfaces incluses avec un matériau HDRP dédié ou les reprendre comme repères pour **HDRP Water**. Associer les WAV aux sources audio de la scène selon les zones.

Les maillages de faune et les surfaces d’eau sont des bases statiques. Les arbres détaillés comptent environ 85 000 sommets chacun. Prévoir des niveaux de détail avant d’utiliser leur distribution complète dans une scène de jeu. Les animations, collisions du joueur et performances Mac et Windows restent à valider dans Unity. [Documentation des masques HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.0/manual/Mask-Map-and-Detail-Map.html)

### Reproduction

Depuis la racine du dépôt, avec Blender 4.5 accessible en ligne de commande.

```sh
blender -b --python-exit-code 1 --python tools/first-valley/build_nature.py
blender -b --python-exit-code 1 --python tools/first-valley/build_surfaces.py
```

Les scripts recréent les FBX, la scène Blender, les textures et les WAV. Le [plan de placement](../tools/first-valley/layout.json) généré utilise le repère Blender avec Z vers le haut et Y positif vers l’amont.

### Ciel HDRI et intégration Unity

Le [panorama RGBE linéaire](../Assets/_Project/Environment/FirstValley/Sky/FirstValleyLateAfternoon.hdr) est un ciel de fin d’après-midi original de 2 048 × 1 024 px, calculé avec [le générateur de ciel](../tools/first-valley/build_sky.py) et NumPy. Son [aperçu compressé pour l’écran](../tools/first-valley/first-valley-sky-preview.png) donne une indication de la couleur et des nuages. Le soleil directionnel de la scène fournit les ombres. Le HDRI fournit le ciel visible, l’ambiance et les reflets du ciel.

Dans Unity `6000.6.2f1` avec HDRP `17.6.0`, récupérer les binaires avec `git lfs pull`, puis choisir **EVORIA → First Valley → Create or open HDRP scene**. Le menu assemble le FBX et crée `Assets/_Project/Scenes/L_FirstValley.unity`. Il reprend la caméra d’exploration, copie le profil de Volume de la Fondation et lui assigne la cubemap HDRI. Il crée aussi les matériaux PBR, les collisions du terrain et des obstacles, le mouvement de surface de l’eau, deux niveaux de détail allégés pour les arbres et les trois sources audio.

Les matériaux, le Volume et les maillages de LOD générés se trouvent sous `Assets/_Project/Environment/FirstValley/Unity/`. Le menu complète aussi une vallée déjà enregistrée. Le profil HDRP et la scène de la Fondation servent de références pour la vallée.

Pour régler la lumière, ajuster la rotation et le multiplicateur de l’override **HDRI Sky**, puis aligner le soleil directionnel sur la zone lumineuse. L’eau utilise un matériau HDRP Lit transparent à normale animée. La simulation HDRP Water et les animations de faune restent des étapes ultérieures. [Ciels HDRI dans HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.0/manual/Override-HDRI-Sky.html)

Le cycle météo reprend la [boucle de pluie WAV](../Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/07_Ambiances_et_Faune/ambiance_pluie_boucle.wav) et sa [notice de licence](../Assets/_Project/Audio/Pack_Complet_Sons_Jeu_Libre_De_Droits/LISEZMOI_LICENCE_CC0.txt) du [pack fourni du projet](https://github.com/Flombt/EVORIA/pull/4). La couche de nuages utilise la texture livrée avec HDRP et le masque des particules de pluie est créé par l’outil Unity.

### Pack de modèles fourni

L’import Unity utilise les 63 FBX avec les couleurs et matériaux décrits par leurs exports. La scène place 17 animaux en pose fixe, 10 arbres et bois morts, 17 plantes et champignons, 12 éléments de roche ou de sol et 7 ruines et structures. Dans la hiérarchie, les instances sont réunies sous **First Valley supplied assets**. Les positions déjà réglées dans ce groupe sont conservées à la réouverture par le menu.

Les fichiers Blender, GLB, OBJ, MTL et les scripts fournis sont archivés hors du dossier Unity. Les vignettes de référence n’ont pas été publiées, leur droit de redistribution n’étant pas précisé par la notice. Les FBX reprennent le numéro de leur dossier source dans le nom de fichier. [Préparer la scène](SETUP.md#ouvrir-et-jouer-dans-unity)
