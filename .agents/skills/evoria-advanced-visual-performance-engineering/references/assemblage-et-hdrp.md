# Du modèle à l’environnement

## Détail selon la distance

Appliquer ce volet LOD dans une mission distincte et explicitement autorisée lorsqu’une variante peut modifier l’apparence. Le mode [NON_DESTRUCTIVE_OPTIMIZATION](../../../../docs/art/PERFORMANCE_STANDARD.md#optimisation-non-destructive) conserve la représentation approuvée dans la source et à l’ouverture.

| Niveau | Rôle |
|---|---|
| `SOURCE` / `HERO` | Maître éditable ou inspection proche avec les détails et comportements de référence. |
| `LOD0` | Représentation proche exploitable, fidèle à sa distance de jeu et dimensionnée selon le coût observé. |
| `LOD1` | Distance intermédiaire, simplification des détails sous la taille résolue avec silhouette et raccords stables. |
| `LOD2` | Distance lointaine, maintien des volumes et de la couverture avec matières adaptées. |
| `LOD3` / proxy | Très grande distance si utile, masse, couleur, silhouette et ombre représentatives. |

Déterminer les transitions par famille, taille projetée, FOV, résolution et mouvement de caméra. Garder pivot, orientation, attaches, emprise et paramètres de placement. Vérifier l’ombre, la couverture, la stabilité et les reflets pendant les transitions. Tester hystérésis, fondu ou dithering seulement si le chemin de rendu le supporte et borner le coût du chevauchement. Produire les variantes nécessaires au périmètre. Une source simple peut aussi être sa représentation efficace. [Estimation de taille projetée](../../evoria-advanced-soil-earth-engineering/references/quality-and-performance.md#dimensionner-le-niveau-de-détail)

## Budgéter les occurrences et les chunks

Partir des IDs et représentations approuvés dans le [registre](../../../../docs/ASSET_REGISTER.md#bibliothèque-blender-prête). Pour chaque population, relever surface, densité par zone et occurrences attendues. Additionner séparément les données uniques par référence réellement chargée et les coûts qui croissent par occurrence ou par zone visible, dont triangles représentés, ombrage, transparence, animation, instances et allocations temporaires. Vérifier un chunk puis plusieurs chunks adjacents à densité cible avant extension. L’augmentation de surface change aussi la visibilité, les caches et les contributions hors champ.

Séparer placements déterministes et ressources partagées. Dimensionner les chunks d’après raccords, densité, mobilité de la caméra, visibilité et coût observé. Pour un essai, 8 à 32 m constitue une plage exploratoire. Les petites unités augmentent la gestion, les grandes unités diminuent la précision de la visibilité. Garder champs métriques, masques et graines cohérents sur les bords. Attribuer une seule tuile à chaque occurrence et contrôler les doubles densités, joints, matériaux et répétitions visibles. [Génération](../../evoria-procedural-generation/SKILL.md) · [Placement écologique](../../evoria-ecological-placement-intelligence/SKILL.md)

Prévoir des zones proches, intermédiaires et distantes, avec une sélection de LOD et de résidence qui conserve positions, densité et composition écologique. Préparer bounds, voisins, dépendances et granularité de chargement côté données. Réutiliser géométries et matières entre chunks. Dimensionner frustum, occlusion, distance et streaming en gardant les objets hors champ dont les ombres, reflets ou connexions restent perceptibles. Vérifier la libération réelle de la mémoire lorsqu’un ensemble quitte la zone. Ces décisions guident l’assemblage et le futur moteur selon le périmètre demandé.

## Préparer l’intégration Unity 6 HDRP

Livrer les métadonnées utiles avec la source Blender. Garder unités, IDs, pivots, bounds, ports, UV, slots, attributs, variantes, ancrages et limites de placement. Prévoir des colliders simples pour les éléments solides qui interagissent. Les brins et grains placés partagent données et rendu par population, sans GameObject individuel requis. Les shaders, Geometry Nodes, simulations et animations Blender demandent une représentation explicitement compatible à l’export et un contrôle à l’import.

Lors d’une intégration demandée, résoudre la version depuis [ProjectVersion](../../../../ProjectSettings/ProjectVersion.txt), le [manifest](../../../../Packages/manifest.json) et le [lock](../../../../Packages/packages-lock.json). En cas d’écart, confirmer la version de l’éditeur et du package réellement chargés avant de choisir la documentation et le chemin. Préserver les GUID et appliquer les [règles d’export Model First](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#export-et-intégration-demandés). Vérifier sur l’HDRP résolu les conditions de GPU instancing, SRP Batcher, GPU Resident Drawer/BatchRendererGroup ou rendu indirect. Choisir les mécanismes compatibles ensemble et mesurer le repli utile. Tester la compatibilité des shaders, de l’animation par instance et des transitions LOD avec le chemin retenu. Vérifier aussi culling, compression, mips et streaming, ombres, reflets et éclairage. [GPU Resident Drawer HDRP 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/gpu-resident-drawer.html) · [Compatibilité des objets HDRP 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/make-object-compatible-gpu-rendering.html) · [Optimisation GPU Unity](https://unity.com/how-to/gpu-optimization)

Exprimer les cibles en temps de trame, 16,67 ms à 60 images/s ou 33,33 ms à 30 images/s. Le 1080p à 60 images/s est une hypothèse exploratoire du projet. Les profils tels qu’Ultra ont leurs propres objectifs et réglages. Vérifier matériel, résolution interne, qualité, parcours et marge CPU/GPU dans le Player réellement mesuré. Les résultats Blender renseignent la production et la sélection des sources. [Prévision de projet](../../../../README.md#5-choix-techniques) · [Profilage Player](../../evoria-performance-engineering/SKILL.md)
