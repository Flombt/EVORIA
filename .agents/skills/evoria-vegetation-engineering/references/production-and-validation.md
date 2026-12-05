# Produire et valider la végétation de la vallée

Ce guide s’applique à la composition ou à la validation demandée d’une parcelle. Pour un modèle isolé, suivre le [standard Model First](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first).

## Construire une parcelle de référence

1. Choisis un tronçon à la jonction du sous-bois et de la clairière, traversé au rythme de la caméra. Garde une vue rasante du sol, une vue de lisière et un panorama communs à toutes les itérations. [Protocole de capture](../../../../docs/GRAPHICS_PIPELINE.md#vues-et-parcours-de-référence)
2. Positionne les grands feuillus et conifères en groupes de silhouette, avec des trouées et des arbres repères. Donne aux troncs et racines un point d’appui crédible et réserve la géométrie fine aux silhouettes et aux contacts vraiment visibles.
3. Compose les strates selon les conditions locales. Associe jeunes arbres et arbustes aux ouvertures, fougères aux secteurs ombragés et humides, mousses au bois mort et aux roches adaptées. Dans la prairie, groupe graminées et fleurs par sol et lumière. Positionne plantes émergentes ou aquatiques d’après la ligne d’eau.
4. Prépare des variantes de forme, hauteur et ramification. Favorise des différences de silhouette à moyenne distance et des nuances d’albédo modérées. Fixe spécimens, trouées et bords de chemin à la main, puis règle l’agrégation et les exclusions du reste. [Génération déterministe](../../evoria-procedural-generation/references/deterministic-placement.md)

## Du modèle au matériau

| Partie | À vérifier avant diffusion |
|---|---|
| Tronc, racines, branches | Pivot commun et base au terrain. Simplification graduelle des branches qui dessinent le contour. Variation d’écorce à l’échelle du sujet. |
| Feuilles et aiguilles | Cartes de découpe ajustées au contour. À contre-jour, l’épaisseur et la transmission varient de façon plausible. Comparer l’occultation par les ombres avec la couleur rendue. |
| Arbustes et fougères | Distribution irrégulière, feuilles sans tranches visibles sur le parcours. Vérifier que les mips gardent une couverture vers la distance de bascule. |
| Herbes, fleurs et plantes d’eau | Hauteurs en mètres, palettes par espèce, pied immobile au vent. Contrôler l’overdraw par bande de distance lorsque la densité augmente. |
| Mousse, litière et bois mort | Répartir entre géométrie de contact, détail matériau et débris isolés selon la distance. Vérifier la transition avec le sol à hauteur d’yeux. |

Calibre import, couleurs, transmission et cartes de découpe sur le même prélèvement d’éclairage. Si des feuilles deviennent opaques en contre-jour, contrôle type de matériau, épaisseur, paramètres double face et normales. Si une couronne s’amincit en s’éloignant, inspecte la couverture des mips et les seuils par LOD. [Matériaux HDRP](../../evoria-shaderlab-materials/SKILL.md)

## Vent, visibilité et coût

1. Échantillonne direction et amplitude partagées dans une position monde stable, puis ajoute une variation locale bornée par espèce. Distingue mouvement lent du tronc, déphasage de branche et mouvement des extrémités. Fixe la base à poids nul et préserve une phase cohérente entre LOD.
2. Visualise les poids de déformation et vérifie les enveloppes du mesh. Compare pause puis mouvement dans la couleur, la profondeur, les ombres et les vecteurs de mouvement utiles. Un sujet qui disparaît aux rafales indique des bornes trop étroites, une traînée indique un historique temporel à examiner.
3. Prépare des LOD avec la même orientation et des seuils vérifiés dans le FOV du jeu. Compare une version avec transition progressive et surveille son surcoût de rendu sur la zone commune. Évalue les imposteurs ou billboards aux angles de vue qui révèlent leurs limites et réserve-les aux distances adéquates.
4. Chronomètre sur une parcelle dense les solutions d’instanciation réellement disponibles. Examine les objets, les matériaux distincts, les draw calls, le temps de rendu et les ombres. Compare Terrain details, `LODGroup` et instances partagées selon le contenu. Évalue SpeedTree ou un outil équivalent selon ses possibilités d’export, son coût total, sa licence et sa portabilité avant toute adoption.

## Critères d’acceptation

- Au sol et dans la lisière, les racines, tiges et débris touchent le terrain. Les groupements révèlent un gradient de milieu et la silhouette se conserve au changement de LOD.
- En marchant et en regardant vers le ciel, les ombres et le vent restent cohérents. Le changement de qualité, le culling et les mips évitent les ruptures visibles sur le parcours.
- Le nombre d’instances, les niveaux de LOD, le coût CPU et GPU, le coût des ombres et les réglages d’instanciation sont consignés avec les captures. Le test inclut la scène dense et le panorama. [Profilage du Player](../../evoria-performance-engineering/references/profiling-run.md)
