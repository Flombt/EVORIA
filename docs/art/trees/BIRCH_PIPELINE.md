# Pipeline du bouleau verruqueux

Cette recette documente le bouleau existant. Toute création ou reprise ordinaire suit le [standard Model First](../ASSET_PRODUCTION_STANDARD.md#model-first). Utiliser les étapes d’export et Unity lorsqu’elles sont demandées.

## Modèle source

Ouvrir TREE_BIRCH_HERO_01.blend avec Blender 5.2.1 LTS. La scène Hero emploie le LOD0 et montre l’été. Les scènes Botanical studies et Birch roots présentent les organes à leur échelle et les trois stations de contact. Les cartes nécessaires à la revue sont empaquetées.

| Collection | Contenu |
|---|---|
| SOURCE_GUIDES | Courbes d’axes, rameau éditable par Geometry Nodes, ordre de branche, liens parentaux et attributs. Le graphe échantillonné et le profil se trouvent dans les blocs de texte Blender. |
| HIGH_POLY | Union du collet et des gros axes, sculpture avec clé de forme de relief et subdivision. |
| GAME_LOD et EXPORT | Rig, maillages de jeu, trois états d’organes et attaches exportables. LOD0 et LOD1 utilisent des limbes courbes. LOD2 utilise des groupes découpés dont les panneaux suivent les rameaux. |
| FOLIAGE_MODULES et ACCESSORIES | Cinq formes de limbes, litière dorée et nucule ailée. |
| ROOT_MODULES | Collets et racines pour un sol plan, une pente ondulée et une petite érosion drainante. |
| COLLISION et REVIEW | Repères de collision, étalon métrique, cadrages et éclairages. |

Pour retoucher les axes, éditer les polylignes de SOURCE_GUIDES et relancer dans un nouveau dossier avec --guide-source chemin/vers/la-source-retouchée.blend. Le générateur relit les positions et les rayons des guides du fût, des racines et des axes jusqu’à l’ordre 2. Les branches fines et les feuilles sont recalculées à partir de ces axes et de la seed. Pour réexporter les meshes de jeu déjà retouchés, utiliser --export-only avec une destination neuve.

~~~powershell
$blenderBirch = 'D:/Applications/Blender/blender.exe'
$birchWork = 'Builds/EvoriaBirchRepro'
& $blenderBirch -b --factory-startup --python-exit-code 1 --python Tools/Blender/Trees/produce_birch.py -- `
  --blockout --output "$birchWork/Clay.blend" --renders "$birchWork/Blockout"
& $blenderBirch -b --factory-startup --python-exit-code 1 --python Tools/Blender/Trees/produce_birch.py -- `
  --output "$birchWork/TREE_BIRCH_HERO_01.blend" --assets "$birchWork/Export" --renders "$birchWork/Blender"
& $blenderBirch -b "$birchWork/TREE_BIRCH_HERO_01.blend" --python-exit-code 1 --python Tools/Blender/Trees/bake_birch_collar.py -- `
  --output "$birchWork/Bake" --study "$birchWork/BirchCollar_Bake.blend"
~~~

Le premier UV, SurfaceUV, suit la circonférence et l’axe du bois ou l’atlas des limbes. Le fût concentre 43 % de la hauteur de sa carte entre −0,36 et 3,10 m. À la base, cela représente environ 509 texels/m sur l’axe vertical et 1 358 texels/m autour du diamètre nominal. Les axes secondaires et les racines utilisent leurs propres références métriques. La Mask Map HDRP contient Metallic, AO, détail et Smoothness dans RGBA. Les normales utilisent la convention tangentielle +Y. [Cartes HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)

Le deuxième UV, Environment, contient la rétention indicative en U et l’exposition des surfaces au dépôt en V. Les couleurs de sommets conservent la hauteur normalisée, l’ordre de flexion, la phase et la souplesse foliaire en RGBA. Le prefab utilise les poids de peau FBX et la hiérarchie d’os pour déformer les passes HDRP de façon cohérente. Les canaux UV et couleur restent disponibles pour le futur système environnemental. Le bake du collet utilise un dépliage dédié dans BirchCollar_Bake.blend. Les matériaux de jeu emploient les normales des cartes procédurales UV0.

## Intégration Unity

Après export, copier les deux FBX et les cartes de jeu sous Assets/_Project/Environment/Trees/Betulaceae/Betula/pendula, puis exécuter **Evoria > Tree Laboratory > Import Birch**. Conserver les .meta des assets lors d’une mise à jour. Le menu **Set Up Birch Review Stations** ajoute le sujet au laboratoire principal et génère la scène d’inspection du bouleau si elle est absente. HDRP Lit, le profil de diffusion chargé par le projet et les matériaux partagés servent au glisser-déposer en scène.

Le composant BirchEnvironment accepte des paramètres de scène explicites. SetWind prend un vecteur horizontal monde en m/s. SetSurfaceWetness prend un état de surface entre 0 et 1, avec progression et séchage amortis. SetSeason positionne les organes et le feuillage. Le laboratoire applique le réglage humide avec F5. Le point de perchoir et la fourche héritent de la pose des axes porteurs. Le pivot et les capsules de collision au pied gardent leur position.

Employer le collet livré sur un support aligné au voisinage immédiat du pivot. Pour une pente qui découvre le dessous d’un axe, reprendre ses guides dans Blender avec le sol échantillonné, puis réexporter le collet. Les stations de pente et d’érosion donnent des exemples de corrections locales. Le projet conserve une pose de saison manuelle. L’exposition au dépôt est fournie par le deuxième UV pour une intégration future de la neige.
