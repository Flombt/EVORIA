# Mesure et budgets du peuplement d’arbres

## Décider à partir d’un build

La cible de travail Ultra est de 60 images/s sur RTX 5070 Ti Laptop 12 Go, Core Ultra 7 255HX, 32 Go de RAM et écran QHD+ 240 Hz. La documentation graphique fixe un essai Ultra en 2560 × 1440 et une cible indicative de base en 1080p. Note la résolution de rendu réelle et la résolution d’écran. Le temps de trame cible est d’environ 16,67 ms au goulot. Terrain, eau, atmosphère, faune et autres ressources HDRP utilisent aussi la mémoire et le temps de calcul. [Pipeline graphique Evoria](../../../../docs/GRAPHICS_PIPELINE.md)

| Qualité | Leviers à tester |
|---|---|
| Performance | LOD et animation simplifiés plus tôt, ombres et détails proches bornés, identité des essences conservée |
| High | Échelle, silhouette et rugosité correctes sur le parcours avec nombre de passes contenu |
| Ultra | Richesse du sol et de la couronne, ombres, transmission et vent mesurés en jeu |
| Cinematic | Vues fixes ou plans de capture avec géométrie et détails supplémentaires, résultats conservés sous la configuration de capture |

## Isoler les coûts avant optimisation

1. Relève commit, build, API, qualité, AA, upscaling, résolution, météo, seed, profils, nombre d’instances et parcours. Après échauffement, collecte temps CPU main/render, GPU et trame, p50/p95/p99, nombre d’images, SetPass et mémoire. Fixe un statut pour chaque mesure et écarte les effets de cadence forcée ou de profiler si pertinents.
2. Compare végétation désactivée et scène de référence dans le même build. Puis isole ombres, clipping alpha, volumes, vent et LOD. Une vue sous une canopée pleine et une vue de lisière à contre-jour peuvent avoir des goulots différents. Unity Profiler mesure, Frame Debugger localise l’ordre et les lots, et un outil GPU compatible complète.
3. Budgète meshes, textures et buffers. Une texture 8K RGBA8 brute représente environ 256 MiB de base avant mips. Une chaîne complète 2D peut ajouter environ un tiers. Compression, formats, import et streaming modifient la résidence effective. Vérifie VRAM, pic de streaming, métriques matérielles et aller-retour de zones.
4. Réduis le calcul des micro-organismes, gouttes, collisions souples et vent précis à leurs zones utiles. Utilise quantités actives, cadence et sortie de seuil mesurées. Évite les réallocations au passage des LOD et garde l’état d’habitat disponible. Réévalue au pic de vent ou de pluie.

Pour le relief ligneux, profiler un HERO en inspection proche, un groupe et une forêt dense sur le même trajet en Player. Isoler tronc et racines, ombres, déplacement ou parallax, couches et microgéométries d’organismes. Suivre triangles par LOD, matériaux, draw calls, textures résidentes et pics de streaming, VRAM et mémoire système du build. Tester les variantes à géométrie, lumière et caméra comparables avant d’étendre un choix à la forêt. Les comptes d’objets Blender, poids FBX et mesures éditeur renseignent le coût de production et le diagnostic d’import. Le budget de jeu se conclut après la mesure en Player. [Standard du tronc](workflows/trunk-bark-standard.md)

[Unity Profiler 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/profiler) · [Protocole Evoria](../../evoria-performance-engineering/references/profiling-run.md) · [Instanciation](tree-gpu-instancing.md)
