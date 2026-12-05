# Substrat, granulométrie et matériaux

## Construire la microstructure sur le sol nu

1. Choisir la [fiche SOIL](../../../evoria-advanced-soil-earth-engineering/references/catalog/index.md) et la lithologie GEO de la station. Comparer à l’échelle la terre brune organo-minérale, l’humus de sous-bois, l’arène granitique, le limon ou la matrice caillouteuse selon le cas. Caler d’abord le milieu de part et d’autre du chemin. Réemployer le matériau parent et faire évoluer le degré d’exposition, de compaction et d’incorporation des débris.
2. Partir du profil et de la peau SOIL V2. Étager la section, les creux et ressauts de marche, les dépressions centimétriques, les mottes fracturées, les agrégats, les grains, les pores et les fibres. Donner un volume distinct aux mottes, des cavités réelles aux pores perceptibles et un contact aux fractions enchâssées. Passer par la géométrie ou un displacement évalué dès qu’il y a changement de silhouette, de contact ou d’ombre perceptible. Réserver bump et normales au détail optique trop fin pour porter une silhouette. [Relief et granulométrie SOIL](../../../evoria-advanced-soil-earth-engineering/references/granular-geometry-and-aggregates.md)
3. Contrôler le sol dégarni dans `PREVIEW_SOIL`. En cas de terre tassée, réduire certains vides entre agrégats et fragments libres tout en conservant la granularité. Jauger la distinction entre mottes cassées, grains plus clairs ou plus sombres selon le parent, fissures courtes et taches d’organique. Corriger la pâte lisse, les bosses sphériques et les répétitions à partir du substrat lui-même. [Inspection SOIL](../../../evoria-advanced-soil-earth-engineering/references/quality-and-performance.md#inspection-dans-blender)

## Terres tassées

Choisir la matrice selon la station. Un limon compact forme un matériau continu à pores résiduels. Une argile tassée peut garder une croûte et des fissures de retrait selon son état. Une matrice forestière durcie présente des fractions incrustées, des fibres ou des radicelles, avec une texture moins meuble sur la ligne de passage qu’à l’épaule. Garder des variantes sèches, fraîches, érodées et minérales qui changent la structure et les appuis.

Représenter les plaques de tassement, les creux, les pores perceptibles et les fissures significatives dans le support évalué. Comparer les cotes et l’émergence des grains avant et après compaction. Garder une granularité optique fine et conserver la taille réelle des éléments à travers une transition, même sur une trace de 20 cm. Réutiliser GEO et NAT pour les clastes et débris.

Décrire le mouillage par un champ spatial distinct de la Base Color. Utiliser compaction, infiltration, granulométrie et relief pour distinguer réserve locale, terre mate en séchage, lisière capillaire, boue et film d’eau. Laisser une part mate entre les zones saturées. Appliquer le même état aux fractions exposées et aux débris partiellement immergés, avec leurs matériaux parents encore accessibles.

## Répartir les fractions et ancrer les composants

Les classes de travail EVORIA organisent la représentation. Utiliser des bornes disjointes dans un histogramme et les unités du profil. Le [catalogue GEO](../../../evoria-advanced-geology-ground-engineering/references/catalog-index.md) fait autorité pour ses propres classes et axes de mesure.

| Taille de lecture indicative | Représentation à privilégier en fonction de la distance et de l’appui |
|---|---|
| Fines submillimétriques et matrice | Texture ou procédural PBR métrique. Publier ou mesurer la fraction selon le profil si elle sert à la décision. |
| Grains de 1 à 3 mm et fragments de 3 à 8 mm | Relief composé, displacement local ou instances partagées lorsqu’un fragment se détache réellement de la matrice. Appliquer GEO-091/092 à leurs tailles de référence. |
| Petits gravillons de 8 à 20 mm | Facettes, silhouette et enfouissement mesurables. Employer des instances de quelques formes du parent. Vérifier les classes GEO-093/094 pour la taille et la morphologie retenues. |
| Cailloux de 2 à 6 cm et pierres plus grosses | Volumes réels avec appuis. Réserver les grandes saillies aux points crédibles qui laissent le passage demandé. |

Les classes artistiques décrivent des tailles cibles. Pour calculer un histogramme, établir explicitement le traitement des tailles intermédiaires, des valeurs limites et des fractions hors intervalle. GEO-091 à GEO-102 couvrent plusieurs provenances, formes et associations matrice-gravier. Choisir selon roche locale, origine des fragments, pente, transport et usure. Renseigner la base de fraction (masse, volume ou couverture) et la surface pour les densités. Faire varier l’émergence, l’orientation et la terre qui affleure sur les clastes. Éviter un lit uniforme de grains en surface et le réemploi statique d’un gros rocher dont les strates ou le shader deviennent hors échelle.

Poser les éléments sur la peau évaluée selon [le contrat SOIL](../../../evoria-advanced-soil-earth-engineering/references/vegetation-contact-and-transitions.md). Enregistrer le point d’appui, la normale et l’enfouissement à l’échelle du composant. Vérifier la plus grande emprise en coupe lorsque le pivot seul peut cacher un vide. Laisser la vraie géométrie et le matériau produire l’occlusion de contact. Si le displacement change un appui ou la marche, l’intégrer à la surface évaluée ou adapter la représentation. Consigner ce que la surface de pose peut échantillonner quand un détail reste optique.

Pour une racine visible, vérifier sa continuité avec l’arbre et le collet, ou identifier un reste ligneux plausible. Préserver son volume, ajuster la coupe et dévier le tracé si l’appui gêne. Laisser le sol amincir graduellement sur la portion exposée, puis rejoindre la matrice de part et d’autre. Une radicelle utile peut rester une courbe ou une instance courte avec extrémités intégrées. Les matières ligneuses et l’anatomie appartiennent aux [arbres](../../../evoria-advanced-tree-ecosystem-engineering/SKILL.md) et au [bois mort](../../../evoria-deadwood-engineering/SKILL.md).

## Garder une matière cohérente au raccord

- Projeter les cartes et procéduraux dans un repère métrique stable du terrain, UV calés en mètres ou projection adaptée aux pentes. Utiliser la même origine et phase sur les ports. Modifier la portion échantillonnée quand la courbe, la longueur ou la largeur change. Garder la taille des grains, des fissures et des organes. Vérifier l’intérieur des virages et les normales à chaque raccord.
- Fournir Base Color intrinsèque en sRGB, normal, height et masques en données Non-Color, rugosité selon le matériau et un AO local séparé si utile. Terre et minéraux ordinaires utilisent la réponse diélectrique du parent. Caler indépendamment relief, couleur et rugosité selon structure et état. La Base Color reste libre des ombres, reflets, dominantes d’éclairage et vignettages. Contrôler au solide, puis sous lumière diffuse, latérale et rasante, y compris à l’abri du couvert.
- Choisir une densité de texels selon taille projetée et budget, puis partager textures répétables, atlas et nœuds utiles. Un PBR de source autorisée ou un bake mesuré peut porter le détail optique. Une photo documentaire guide formes, échelles et matériaux. Construire le volume, les appuis et les transitions sur le terrain. Conserver les sources, les encodages et les licences. [PBR métrique SOIL](../../../evoria-advanced-soil-earth-engineering/references/pbr-microrelief-and-scale.md) · [Standard commun](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#base-color-sans-éclairage-incrusté)
