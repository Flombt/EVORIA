# Optimiser selon la famille d’assets

## Herbes et couvert

Partir d’une touffe ou de quelques variantes de brins, puis d’un coupon représentatif avec couverture, fleurs et vent. Réutiliser les brins, graminées et fleurs de la bibliothèque, en conservant taxons, formes et matériaux distincts. Concentrer les segments sur les courbures utiles et préserver fines silhouettes, nervures visibles et bases ancrées. Instancier les touffes ou structures répétées avec densité, orientation, hauteur et phase stables. Évaluer les instances et les géométries uniques séparément.

Conserver masse, couverture basale, couleurs, hauteur et ombres à distance équivalente. Recycler les calculs statiques de terrain et de placement. Pour le vent, tester un champ commun et des attributs individuels, puis mesurer une solution par touffe si la déformation demande un maillage réalisé. En optimisation non destructive, garder la densité de référence dès l’ouverture, jusque dans un mode de travail facultatif. Pour un LOD de jeu susceptible de changer l’apparence, ouvrir une mission distincte. [Herbes NAT-02](../../evoria-grass-ground-cover/SKILL.md) · [LOD](assemblage-et-hdrp.md#détail-selon-la-distance)

Comparer la finesse, la courbure et les reflets des limbes à hauteur humaine en plus du nombre de points conservés. Une décimation peut changer la surface lue à l’écran même avec un décompte identique. Séparer les appuis invariants du vent lorsque le profilage indique un gain et vérifier la stabilité du collet aux images représentatives.

## Sol et microstructure

Suivre Soil Microstructure First V2. Modéliser un support continu et les agrégats, pores, clastes enchâssés et matières organiques dont le relief, les contacts ou les ombres sont perceptibles. Réutiliser des sources de grains à tailles physiques cohérentes. Combiner géométrie locale, displacement évalué et cartes optiques fines, en tenant compte de la tessellation. Garder des zones macro inspectables avec vraie profondeur et lumière rasante. Vérifier le sol à nu de 5 à 20 cm suivant le standard SOIL, à hauteur humaine et à 20–50 cm si cette distance fait partie de l’usage, depuis le même état. Conserver les propriétés des sols secs, humides, tassés, caillouteux ou organiques.

Projeter les racines, brins, fleurs et débris sur le support évalué utile pour leurs contacts. Éviter les raycasts et collisions au niveau de chaque grain. Coudre relief métrique, granulométrie et champs de matière entre tuiles. Tester le substrat sans couvert puis le réactiver pour valider l’ensemble. [Sols naturels et appuis](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#sols-et-substrats-naturels)

## Arbres, flore et autres composants

| Famille | Détail à conserver et représentation à privilégier |
|---|---|
| Arbres | Garder diamètre, houppier, collet, contreforts, racines et fissures structurantes en géométrie. Mutualiser feuilles, aiguilles et matières d’écorce. Transférer les fréquences fines compatibles et simplifier les ramifications secondaires en préservant les axes, pivots et poids de flexion. [Arbres](../../evoria-advanced-tree-ecosystem-engineering/SKILL.md) |
| Plantes, fougères et fleurs | Protéger morphologie, transmission, nervures, bords et pétales lisibles. Partager les organes semblables en conservant les variantes, attaches et déformations du taxon. [Flore](../../evoria-advanced-forest-flora-engineering/SKILL.md) |
| Rochers et bois morts | Garder silhouette irrégulière, cassures, strates, fissures, cavités et écorces détachées. Mutualiser formes et textures compatibles, transférer les petites fréquences optiques et limiter les maillages internes sans fonction. [Géologie](../../evoria-advanced-geology-ground-engineering/SKILL.md) · [Bois mort](../../evoria-deadwood-engineering/SKILL.md) |
| Mousses, lichens, champignons et microdétails | Assembler en colonies ou petits modules réutilisables. Garder le volume rapproché, les caractères biologiques et attaches. Grouper litière, graines et détails par support, sans collisions individuelles inutiles. [Mousses et lichens](../../evoria-moss-lichen-microflora/SKILL.md) · [Champignons](../../evoria-fungal-ecosystem/SKILL.md) · [Microdétails](../../evoria-forest-micro-details/SKILL.md) |

## Eau et fluides

Préserver les observables Physics First, dont continuité, ports, niveaux, sens, animation, fragmentation, interactions et optique. Employer des géométries animées et champs de courant pour les tronçons compatibles, avec des domaines de simulation locaux pour les impacts et phénomènes qui le requièrent. Garder le fluide fonctionnel et inspectable en géométrie et mouvement. [Physics First](../../evoria-advanced-waterways-engineering/references/production/physics-first.md)

Réduire l’étendue des domaines et la charge des effets avant de modifier l’apparence de l’écoulement. Distinguer collision simplifiée, eau visible, mousse, embruns et objets de revue. Réserver le détail coûteux aux interactions visibles. Garder le cache requis et ses dimensions physiques, vérifier la réouverture et contrôler mouvement et raccords avant réutilisation, changement de cadence ou d’échelle. Reprendre les conditions de résolution, versions et entrées originales. [Vérifier l’eau en vue 3D](../../evoria-advanced-waterways-engineering/references/validation/viewport.md) · [Solveurs et performance](../../evoria-advanced-fluid-engineering/references/fluid-performance.md)
