# Budgets et performances

## Plateforme et budget de départ

Le poste relevé le 29 novembre 2026 dispose d’une RTX 5070 Ti Laptop (12 227 MiB annoncés par le pilote), d’un Core Ultra 7 255HX, d’environ 32 Go de RAM et d’un affichage 2560 × 1600. Évaluer un build Windows DX12 à résolution interne et exposition consignées. Le README donne une cible de 60 FPS à 1080p, et le cahier propose une mesure QHD/QHD+. Prendre 16,67 ms comme budget total à 60 Hz, commencer à 1080p, mesurer aussi QHD+ si demandé et régler la part de la flore après mesure du terrain, des arbres, des fluides et de la lumière. Qualifier Mac Metal séparément.

Les ordres de grandeur ci-dessous servent à construire un premier comparatif. Réviser ces plages d’art après les tests caméra/LOD. La performance réelle dépend du nombre d’instances, de pixels couverts, de passes et de surfaces visibles.

| Unité de mesure | LOD0 de départ, triangles | LOD1/LOD2 à essayer | À regarder avant de multiplier |
|---|---:|---|---|
| Petite herbacée fleurie | 600 à 3 000 | 20–50 % / groupe de silhouette | Stabilité des fleurs, coût de leur ombre |
| Fougère à plusieurs frondes | 3 000 à 12 000 | 25–50 % / patch selon couverture | Silhouette ajourée, rachis, overdraw sous TAA |
| Touffe de graminée ou laîche | 200 à 1 800 | 20–50 % / tuile ou groupe | Taille des brins en pixels, lisibilité des épis, ombres |
| Arbuste de lisière | 3 000 à 18 000 | 20–45 % / masse de couronne ou imposteur | Transparence des vides, bornes de vent |
| Mousse ou thalle | Par unité ou patch défini en m² | Dupliquer seulement les pousses de la zone macro, relief en matériau pour le fond | Couverture, coutures, mémoire de texture et z-fighting |
| Sporophore ou colonie aquatique | Mesurer séparément selon cadrage et taille | Préserver dessous diagnostique ou interface air/eau | Surfaces résidentes, passes d’eau, densité en mouvement |

Un atlas 4096 × 4096 en BC7 ou BC5 (8 bits/pixel) prend théoriquement 16 MiB au mip de base, environ 21,3 MiB avec chaîne de mips complète. Trois cartes de ce format font environ 64 MiB, avant duplication de variantes et différences par plateforme. Confirmer les formats, mips et streaming dans le build avec les outils Unity. Le ratio triangle/qualité ne remplace pas ces mesures. La cible de VRAM laisse de la place à l’éclairage, à l’eau, aux textures de terrain et aux arbres. Définir une limite mesurée à partir de la scène de référence et vérifier les pires transitions et déplacements.

## Comparaison des stratégies

1. Enregistrer l’asset isolé et la parcelle mixte d’environ 30 × 30 m. Au même chemin et mêmes seeds, mesurer une base sans flore, la géométrie proche, puis LOD et densité représentative. Garder version, résolution interne, upscaler, VSync/cap, distance d’ombres, vent, Volume et éclairage constants. Faire un échauffement et plusieurs passages de même durée. Publier médiane et p95/p99 des temps CPU/GPU avec durée et nombre d’échantillons.
2. Relever CPU main/render thread, GPU, temps d’ombre/depth/forward/GBuffer, triangles, instances, batches/draw calls, overdraw (capture ou diagnostic selon la version), allocations/GC, VRAM et RAM du build et streaming. Utiliser Unity Profiler et Frame Debugger, Memory Profiler seulement si présent et utile, ainsi qu’une mesure du pilote pour le GPU dédié. Distinguer un temps de frame en développement d’un résultat en build cible.
3. Comparer SRP Batcher, instancing, GPU Resident Drawer ou rendu par cellule si compatibles avec shader, structures et version. Dans la doc Unity 6000.2, vérifier les priorités du SRP Batcher et de l’instancing pour les renderers GameObject. Un `MaterialPropertyBlock` peut modifier le chemin SRP Batcher selon le cas. Évaluer le réel avec Frame Debugger, y compris vent, propriété par instance, atlas et ombres. L’intérêt d’une voie indirecte dépend du coût d’édition, du culling et des plateformes.
4. Optimiser d’abord le diagnostic dominant. Si le GPU paie transparence et ombres, réduire surface des cartes et nombre de couches que traverse chaque pixel. Si CPU, regrouper brins et patches en unités de visibilité, limiter les GameObjects, supports et colliders, et réduire l’actualisation hors caméra. Si mémoire, partager atlases et limiter les dimensions, résidences ou duplication. Pour un goulot de streaming, tester déplacement rapide, changement de cellule et temps de chargement.
5. Évaluer les seuils de LOD en taille relative à l’écran et distance joueur. Revoir vent, TAA, mip alpha coverage et diffusion là où la forme est sous-pixel. Rendre la silhouette stable au changement de LOD, puis regarder le fade s’il coûte des doubles passes. Garder les valeurs d’actifs liées à un prefab, un build, un profil CPU/GPU et une captation reproductible. [Instancing Unity 6000.2](https://docs.unity3d.com/6000.2/Documentation/Manual/GPUInstancing.html)

## Profils à mesurer

| Profil | Intentions de mesure |
|---|---|
| Performance | Couvert lisible, distances d’ombre et de détail réduites, densité et instancing calibrés |
| High | Parcelle représentative à distance de jeu, feuilles fines stables, ombres modestes |
| Ultra | Plus de macro, de végétation ou de surface détaillée uniquement si la VRAM et le GPU gardent une marge mesurée |
| Cinematic | Proximité et échantillonnage de capture, vérifier le coût séparément du profil jouable |

Vérifier la [matrice du laboratoire](laboratory-scenarios.md#série-mixte-et-performance) et remplir un [rapport reproductible](../assets/validation-report.template.md).
