# Échelle écran, budgets et mesure

Le protocole de référence relève build, éditeur/package résolu, API graphique, machine, profil HDRP, résolution de sortie/interne, upscaler, exposition, scène et trajet. L’objectif initial de l’équipe performance est 60 i/s autour du QHD sur RTX 5070 Ti Laptop 12 Go, Core Ultra 7 255HX et 32 Go. Le budget total correspondant est d’environ 16,67 ms par image. Vérifier la cible réelle avec le propriétaire du jalon avant d’en dériver une enveloppe géologie. Réserver du temps aux arbres, fluides, flore et météo. [Protocole EVORIA](../../../evoria-performance-engineering/references/profiling-run.md)

| Représentation | Choix à comparer |
|---|---|
| Grand bloc, falaise | Mesh LOD orienté, collider simplifié et partitions de culling par secteur. Décimer des détails avant les grandes fractures et zones d’appui. |
| Petites pierres visibles | Instances ou meshes groupés proches, réutilisation de slots et atlas. Conserver silhouette et densité perçue lors de la bascule. |
| Granules/micrograins | Normales, height, textures et Terrain Layers en premier. Contrôler mips, overdraw et accès mémoire. |
| Interface ou dépôt | Patch ou decals ciblés, couches réellement utiles. Contrôler fusion de normales, ombres de contact et coût de l’accumulation de couches. |

## Protocole comparatif

1. Fixer la scène, le trajet et une référence sans l’asset. Faire chauffer shaders et ressources puis exécuter le même parcours avec intérêt de contact, lumière rasante et panorama. Enregistrer durée et le nombre de répétitions.
2. Comparer bloc isolé, groupes de 10/100/1000 selon taille, patch de gravier et scène mixte de référence de 30 × 30 m. Relever nombre de colliders actifs quand pertinent, géométrie rendue au moment mesuré et répartition de tailles du patch. Documenter p50/p95 du temps de trame, CPU main/render, GPU, mémoire textures/meshes, triangles, SetPass/draws et différences ombre/decal/shader. Utiliser mêmes positions et résolutions pour tout delta.
3. Vérifier chemins d’instanciation, batching, GPU Resident Drawer ou culling selon pipeline, matériel et contexte réels. Utiliser Frame Debugger pour établir le chemin réellement pris. Le SRP Batcher réduit notamment le coût des changements de données pour shaders compatibles. Mesurer son delta et celui des draws instanciés selon cas au lieu de cumuler des gains supposés.
4. Dimensionner la transition à la taille écran et FOV de jeu. Passer devant le bloc et un galet au pas, changer profil et angle. Contrôler grandes fractures, points d’appui, silhouettes, disparition stable des micrograins, ombres et densité. Pour un gros ensemble mesurer le culling et éviter un mesh à bounds de vallée entière.
5. Pour comparer une compression ou 2K/4K, observer les mips réels, la résidence mémoire et la stabilité au rasant. Noter le premier détail qui se dégrade de façon visible. Reporter ce compromis et le budget choisi dans le rapport plutôt que promettre un nombre universel de triangles.

Rapporter build ou éditeur, configuration, entrées, médianes/pointes, échantillon et limites. Un essai en éditeur et une mesure Player sont identifiés séparément. [RG-35](../validation/scenarios.md#rg-35) · [RG-39](../validation/scenarios.md#rg-39) · [RG-40](../validation/scenarios.md#rg-40)
