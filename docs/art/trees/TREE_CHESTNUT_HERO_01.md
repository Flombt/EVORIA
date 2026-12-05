# TREE_CHESTNUT_HERO_01 · Châtaignier commun

*Castanea sativa* Mill., famille des Fagaceae. Individu adulte non greffé, en lisière d’une forêt tempérée humide sur sol drainant. Le profil vise 25 m de haut, un diamètre nominal de 1,25 m à 1,30 m et environ 17 m d’envergure. Le JRC et Kew situent l’espèce parmi les feuillus caducs pouvant atteindre 30 à 35 m. Les dimensions retenues décrivent cet individu. [Atlas européen des espèces forestières](https://forest.jrc.ec.europa.eu/media/atlas/Castanea_sativa.pdf) · [Plants of the World Online, Kew](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:295349-1/general-information)

| Organe | Observation | Traduction dans le modèle |
|---|---|---|
| Port | Charpentes obliques et houppier irrégulier. Les individus libres occupent davantage d’espace latéral. | Fût dominant et neuf charpentières éditables. Deux étages hauts ramifiés, une branche plus basse côté lisière et des trouées entre les étages. |
| Collet | Le relief et l’érosion influencent l’apparition des grosses racines au-dessus de la litière. | Six départs principaux et deux subdivisions. Emprise du réseau apparent liée au profil de station. Des scènes Blender éprouvent le plan, le versant irrégulier et une surface bosselée. |
| Écorce | Périderme adulte brun-gris, sillonné, avec entrelacements sur certains individus. | Grandes ondulations de section et sillons tournants. Les axes fins ont une écorce plus lisse et de petites lenticelles. Colonies localisées de bryophytes et de lichens près de la base. |
| Limbe | Feuilles simples alternes, allongées, dentées, face supérieure verte et nervures latérales convergeant vers les dents. | Quatre gabarits à pétiole court, 14 à 17 paires de dents et longueurs nominales de 16,4 à 26,8 cm. Atlas estival et automnal avec normales et épaisseur. |
| Floraison | L’espèce monoïque porte des chatons mâles et des chatons mixtes avec des fleurs femelles regroupées à la base. | Deux modules de floraison. Chatons géométriques de 13 à 17 cm avant courbure, glomérules crème et styles localisés en partie basale. [Alhinho et al., 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8398726/) |
| Fructification | Les bogues portent de nombreuses longues épines et s’ouvrent en valves. Le péricarpe de la châtaigne est brun et luisant. | Bogue jeune, mûre et ouverte à quatre valves. Trois fruits au fond du module ouvert. Fruit individuel avec hile basal et feuille de litière indépendants. |

## Planche de références

Consultation le 29 novembre 2026. Les liens ouvrent les photographies et les fiches d’origine. Leurs observations guident les proportions et les formes du modèle.

| Port et station | Collet, écorce et échelle | Organes et saisons |
|---|---|---|
| Individu entier à Karlsruhe, H. Zell, CC BY-SA 3.0. [Habitus](https://commons.wikimedia.org/wiki/File:Castanea_sativa_0001.JPG) | Sillons adultes à Karlsruhe, H. Zell, CC BY-SA 3.0. [Écorce](https://commons.wikimedia.org/wiki/File:Castanea_sativa_0008.JPG) | Recto et revers à Karlsruhe, H. Zell, CC BY-SA 3.0. [Limbe](https://commons.wikimedia.org/wiki/File:Castanea_sativa_0007.JPG) |
| Peuplement dans la vallée de Bregaglia, Patrik Krebs, CC BY selon l’Atlas. Photo de plantation pour la lecture des espacements et de l’architecture interne. [JRC, p. 78](https://forest.jrc.ec.europa.eu/media/atlas/Castanea_sativa.pdf#page=1) | Collet et racines d’un châtaignier vétéran dans le dossier VETcert. Droits de reproduction selon la publication consultée. [Étude de terrain](https://www.vetcert.eu/sites/default/files/2019-11/Case%20Studies%20all%20trees.pdf) | Glomérules mâles, base femelle, fruit vert et bogue ouverte à Karlsruhe, H. Zell, CC BY-SA 3.0. [Série photographique](https://commons.wikimedia.org/wiki/Valued_image_set:Castanea_sativa_(Sweet_Chestnut)) |
| Arbre d’automne et feuillage de collection, Andrew McRobb, © RBG Kew. [Kew](https://powo.science.kew.org/taxon/urn:lsid:ipni.org:names:295349-1) | Feuilles séchées avec règle de l’Herbier de Neuchâtel, CC BY-SA 3.0. [Spécimen NEU000046024](https://commons.wikimedia.org/wiki/File:Neuch%C3%A2tel_Herbarium_-_Castanea_sativa_-_NEU000046024.jpg) | Floraison documentée en photographies et par stade, Alhinho et al. 2021, CC BY 4.0. [Figures de l’étude](https://www.mdpi.com/2223-7747/10/8/1538) |

Les cartes des limbes et rameaux sont originales Evoria. La microstructure haute fréquence de l’écorce réutilise la hauteur CC0 de Rob Tuytel, filtrée et recombinée avec le profil longitudinal du châtaignier. Le sol de revue réemploie le matériau de laboratoire issu de *Mud Forest*. [Registre central des assets](../../ASSET_REGISTER.md) · [Bark Brown 02](https://polyhaven.com/a/bark_brown_02) · [Mud Forest](https://polyhaven.com/a/mud_forest)

## Production et placement

- Profil `chestnut_hero.json`, seed `862508`, générateur `1`, mètres. Les guides éditables contrôlent positions, rayons et orientations des axes. Les 95 226 placements foliaires sont visibles dans le groupe Geometry Nodes `Chestnut botanical leaf instances`.
- [Source Blender prête](../../../ASSETS_3D_READY/Trees/TREE_CHESTNUT_HERO_01.blend). Les collections `SOURCE_GUIDES`, `HIGH_POLY`, `FOLIAGE_MODULES`, `ACCESSORIES` et les scènes de station exposent les données d’édition. `GAME_LOD` porte les trois niveaux évalués pour le jeu.
- Pivot au collet. Les stations de pente modifient les racines dans Blender en fonction du sol et conservent le fût. Examiner le contact de deux branches racinaires de chaque côté avant d’utiliser une pente avec le prefab de station plane.
- `Anchor_Fork`, `Anchor_Perch`, `Anchor_DampBark` et `Anchor_Debris` fournissent les attaches facultatives. Le sujet sain porte un collet colonisé et une trace de branche ancienne. Le sujet ancien creux relève d’une future variante.

[Registre des arbres](README.md) · [Rapport d’exécution](../../validation/trees/TREE_CHESTNUT_HERO_01.md)
