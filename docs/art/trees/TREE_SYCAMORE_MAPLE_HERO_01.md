# TREE_SYCAMORE_MAPLE_HERO_01

| Champ | Choix de production |
|---|---|
| Taxon | *Acer pseudoplatanus* L., Sapindaceae, érable sycomore |
| Individu | Arbre mature en lisière fraîche sur sol drainant, au-dessus d’un ravin |
| Gabarit de dessin | 26 m de haut, diamètre nominal à 1,30 m de 0,95 m, couronne cible de 16 m |
| État par défaut | Feuillage de fin d’été et samares vertes |
| Génération | Profil en mètres, seed `729061` |
| Statut | [Revue et mesures](../../validation/trees/TREE_SYCAMORE_MAPLE_HERO_01.md) |

La couronne se déploie en huit charpentières et un axe dominant infléchi. Les fourches anciennes portent des latérales de longueurs inégales. Le modèle emploie des nœuds opposés et une rotation voisine de 90° d’un nœud au suivant sur les jeunes pousses. Les pertes de bourgeons rompent la symétrie des branches plus âgées. Le contraste des surfaces passe progressivement de l’écorce gris-brun exfoliée sur le fût à un gris plus lisse sur les jeunes axes. Un moignon refermé porte un petit groupe de consoles.

Les quatre variantes du limbe ont cinq lobes, deux lobes basaux plus courts et cinq axes de nervation. La longueur du limbe varie autour de 11 à 19 cm, avec un pétiole long. Les samares mesurent 30 à 43 mm par aile. Le modèle fait évoluer l’ouverture des deux ailes de 67° sur les paires vertes à 82° sur les paires sèches. Au printemps, des thyrses pendants portent de petites fleurs à cinq pétales. Les bourgeons verts apparaissent sur les rameaux nus dans le profil d’hiver. [Description d’Acer pseudoplatanus à KPU](https://plantdatabase.kpu.ca/Plant/acps) · [Arbres de collection et description IDS](https://www.treesandshrubsonline.org/articles/acer/acer-pseudoplatanus/)

Le collet repose sur un faisceau de grosses racines en éventail. La racine côté ravin bifurque avant de replonger, avec quelques zones de mousse et des thalles discontinus. Les trois essais de sol dans Blender conservent le point de pose, le tronc et la naissance des racines. Les extrémités suivent le profil local de chaque station. Les attaches nommées signalent une fourche, un perchoir, le moignon, une zone humide et la litière.

## Planche de références

Consultation le 29 novembre 2026. Les liens ouvrent les photographies d’observation chez leurs hébergeurs. Les cartes de couleur et les reliefs de l’arbre sont produits à partir du profil de l’espèce et de fonctions de texture Evoria.

| Sujet | Référence consultée et usage | Droits |
|---|---|---|
| Identification et aire | [Kew, Plants of the World Online](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:781462-1) et [Atlas européen, Pasta, de Rigo et Caudullo](https://forest.jrc.ec.europa.eu/media/atlas/Acer_pseudoplatanus.pdf). Taxon accepté, port et stations fraîches en ravins boisés. | Publications citées avec attribution. |
| Sujet isolé et port de lisière | [Inventaire du Patrimoine Naturel de Bruxelles, sujet 5448](https://sites.heritage.brussels/fr/trees/5448). Comparaison du fût, de la projection de la couronne et de la taille relative des branches. | Photographie de l’inventaire, consultée sur place. |
| Peuplement, axes et hiver | [Port en forêt et silhouettes d’Acer pseudoplatanus](https://commons.wikimedia.org/wiki/Acer_pseudoplatanus#Habit,_trees). [Yorkshire Arboretum et Yorkshire Wolds, John Grimshaw et Owen Johnson](https://www.treesandshrubsonline.org/articles/acer/acer-pseudoplatanus/). | Licences par photographie Commons. Photos IDS créditées aux auteurs, consultation. |
| Collet et écorce | [IDS, Taunton, Drumlanrig, Alnwick et Tay](https://www.treesandshrubsonline.org/articles/acer/acer-pseudoplatanus/). Pied irrégulier, fût mature, plaques sur branche et changement de texture avec l’âge. | Owen Johnson, Tom Christian et John Grimshaw selon légende, consultation. |
| Rameaux, bourgeons, recto et verso | [Arboretum Wespelaar, Jan De Langhe](https://www.treesandshrubsonline.org/articles/acer/acer-pseudoplatanus/) et [scans des deux faces et feuilles d’automne](https://commons.wikimedia.org/wiki/Acer_pseudoplatanus#Leaves). [KPU Plant Database](https://plantdatabase.kpu.ca/Plant/acps) pour l’échelle des organes. | Consultation. Les scans et photographies Commons portent leurs conditions sur chaque fiche. |
| Fleurs pendantes et samares | [Yorkshire Arboretum et Arboretum Wespelaar, photographies IDS](https://www.treesandshrubsonline.org/articles/acer/acer-pseudoplatanus/) et [fruits, fleurs et samares mesurées](https://commons.wikimedia.org/wiki/Acer_pseudoplatanus#Fruits,_seeds). Angles, port de la grappe, proportions de l’aile et du noyau. | John Grimshaw et Jan De Langhe pour IDS. Licences par fichier sur Commons. |
| Jaune à brun et bois nu | [Malton en octobre, John Grimshaw](https://www.treesandshrubsonline.org/articles/acer/acer-pseudoplatanus/) et [KPU, couleurs de fin de saison](https://plantdatabase.kpu.ca/Plant/acps). | Photographies consultées chez leurs auteurs. |

## Modèle et placement

Ouvrir le [fichier de production](../../../ArtSource/Trees/Sapindaceae/Acer/pseudoplatanus/TREE_SYCAMORE_MAPLE_HERO_01.blend). La scène principale contient `SOURCE_GUIDES`, `HIGH_POLY`, `GAME_LOD0–2`, les accessoires et le rig. Les feuilles de haute définition sont réutilisables depuis la collection `Sycamore lamina assets`. La collection `FOLIAGE_MODULES` expose leurs points d’implantation et le graphe Geometry Nodes. Les scènes `Sycamore Organs` et `Sycamore station Flat/Slope/Scree` permettent de revoir les organes et les contacts de terrain.

Dans Unity HDRP, placer le [prefab héro](../../../Assets/_Project/Environment/Trees/Sapindaceae/Acer/pseudoplatanus/Prefabs/TREE_SYCAMORE_MAPLE_HERO_01.prefab) via son pivot au collet. Au besoin, régler la hauteur du terrain autour des racines ou reprendre localement le module racinaire Blender. Les capsules et volumes de jeu tiers doivent tenir compte de la garde au sol des racines apparentes. Les prefabs de litière, feuille sèche et paire de samares sont réutilisables séparément. Une scène HDRP du projet fournit la transmission via le profil de diffusion par défaut.

`SycamoreEnvironment` reçoit un vent monde en m/s, une saturation de surface de 0 à 1 et un état phénologique. Les températures, précipitations, vents globaux ou locaux et horloges restent des données des systèmes d’environnement. Le profil de neige est un état dormant avec masque d’exposition disponible. Les assets `ADULT`, `SLOPE` et `YOUNG` sont des entrées planifiées. `AUTUMN` désigne le profil saisonnier du HERO.
