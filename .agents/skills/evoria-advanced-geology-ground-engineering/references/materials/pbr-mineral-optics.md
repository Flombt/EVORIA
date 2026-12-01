# Matière PBR et optique minérale

Commencer avec la matière sèche sous réglage neutre et lumière diffuse puis rasante. Associer échelle réelle, éclairage, rugosité et traits d’identification du témoin. Pour la Base Color, l’AO et l’encodage des cartes, suivre le [standard commun de production des assets naturels](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#base-color-sans-éclairage-incrusté).

Pour les minéraux, cartographier les phases, la peau d’altération et les zones de rupture dans le même repère. Distinguer patine intrinsèque, teinte du sol de contact et masques d’humidité ou de colonisation. Les propriétés Terrain Lit et leurs remappages se vérifient dans le package résolu. Conserver en géométrie les creux et éclats visibles de profil.

## Optique au grain

- **Quartz.** Cassure vitreuse localisée, zones troubles et fines variations d’épaisseur selon échantillon. Tester transmission seulement si observée et si la configuration HDRP le permet.
- **Feldspaths.** Faces de clivage avec reflets différents des zones altérées. Éviter la transparence et les valeurs arbitraires. Vérifier si macles/stries sont réellement visibles sous lumière de jeu.
- **Micas.** Plaques dont certains angles accrochent la lumière. Donner une réponse directionnelle sur masque local et filtrer les paillettes au mip. Un éclat vif ne change pas la nature diélectrique de la phase.
- **Calcite, marbre, verre.** Distinguer plans de clivage ou cassures, texture de phase et éventuelle transmission dépendante de l’épaisseur. Laisser l’IOR et autres propriétés physiques à vérifier si la source manque.

## Densité et fréquences

Utiliser `texels/m = pixels de la zone utile / longueur couverte en m` au lieu d’attribuer une résolution universelle. Sur un bloc de grande taille, coupler matériau tileable pour grains et rugosité, masque méso non périodique pour patine, joints et cavités, et vraie géométrie aux bords. Réserver UV uniques aux motifs qui dépendent du modèle et aux bakes. Triplanaire si l’étirement le justifie, avec directions liées à la structure et coût mesuré. Comparer 1K/2K/4K selon usage, contrôler compression, résidences mips et rendu en mouvement avant une augmentation. Rogner les répétitions par variation basse fréquence plutôt que bruit de grain plus fort.

Vérifier la scène en blanc puis sa lumière de jeu. Ajouter état humide et reflets du système eau dans des essais séparés, puis comparer ensemble. [Terrain et matériaux](terrain-blends.md) · [États](../environment/water-weather-and-erosion.md) · [Performance](../unity/performance.md)
