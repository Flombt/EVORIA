# Performances, représentation adaptative et budgets

## Cibles et échelles

Le profil Ultra de travail vise 60 images/s à 2560 × 1440 sur RTX 5070 Ti Laptop 12 Go, Intel Core Ultra 7 255HX et 32 Go de RAM. Le README donne aussi 60 images/s à 1080p comme cible indicative. 60 images/s implique environ 16,67 ms par trame côté goulot CPU ou GPU. Une part de cette enveloppe sert déjà au terrain, à la végétation, à la faune, aux ombres, à l’éclairage et aux volumes. Calcule la marge à partir de la référence effectivement mesurée. [Profils Evoria](../../../../docs/GRAPHICS_PIPELINE.md)

| Niveau | Observables et représentation | Transition |
|---|---|---|
| 1 · Microdétails | Calottes, films, filaments et petites interactions au premier plan | Remplacer progressivement la géométrie par normales, roughness ou couverture quand elle devient sous-pixel |
| 2 · Simulation locale | Rides de flaque, petits volumes d’impact, écoulement visqueux rapproché | Tuiles actives et taux de mise à jour adapté. Conserver le stock ou l’état partagé aux limites. |
| 3 · Simulation environnementale | Rivière, lac, pluie et drainage, niveau et courant | Champs agrégés interpolés, sources et délais cohérents quand un consommateur s’éloigne ou revient |
| 4 · Lointain | Océan, cours d’eau, cascade, pluie et atmosphère à grande distance | Bandes spectrales et silhouettes stables, moins de normales et détails, zones volumétriques agrégées |

Évite les seuils secs de culling à l’échelle du parcours. Utilise marges, hystérésis, fondu et état persistant. Un domaine centré sur la caméra échange les données de persistance entre pages ou les relit d’un état agrégé. La distance peut réduire la fréquence de visualisation, tandis qu’une conservation quantitative continue au rythme requis.

## Budgéter et mesurer

| Poste | Unité à fixer par qualité | Essai d’isolement |
|---|---|---|
| Solver et interactions | ms CPU et GPU, ticks/s, nombre de sous-pas, cellules ou particules actives, octets par état | Geler la simulation en gardant le rendu puis rejouer le pic |
| Surfaces et rendu | ms GPU pour eau, transparences, reflets, caustiques, ombres et passes personnalisées | Comparer variantes dans le même Player et inspecter les passes |
| Particules | Nombre vivant, capacité, octets par particule, événements/s, temps simulate/render | Visée proche au débit et vent maximaux, avec et sans rendu |
| Mémoire | MiB des buffers, textures, historiques, tuiles, marge de redimensionnement et copies CPU | Comparer avant chargement, au pic et après plusieurs sorties/retours |
| Volumes et audio | ms volumétrie, distance, recouvrement des volumes, nombre de voix et charge audio | Même pluie ou cascade avec chaque couche isolée, vue rasante et déplacement |

Pour estimer le budget brut d’une texture, compte largeur × hauteur × profondeur × octets/texel × copies. Deux `RG16F` de 512² demandent 2 MiB pour les niveaux de base, avant mipmaps et alignement. Deux `RGBA16F` de 128³ demandent 32 MiB. Un buffer de 100 000 entrées de stride 48 octets utilise environ 4,58 MiB, avant tri, index et buffers de reconstruction. Mesure le pic global réel lorsque les anciennes allocations attendent la fin d’une passe ou d’une lecture. Pour une étude de système demandée, renseigne la [fiche de conception](../assets/templates/fluid-design-review.md) avec budget total et enveloppes de coût. Une allocation provisoire peut par exemple limiter l’ensemble « fluides » à 2 ms GPU sur Ultra si la référence est suffisamment sous la cible. Affecte ensuite une part à chaque poste après captures. Cet exemple constitue un budget d’expérience.

1. Fais un build identifié, fixe résolution interne et affichée, qualité, API, AA/upscaling, VSync/limiteur, état météo, seed et trajectoire. Rejoue après échauffement. Compare une vue de référence et un passage de forte charge, dont l’approche du pied de cascade.
2. Relève temps CPU main et render, GPU et trame, percentile médian, p95 et p99 si échantillons suffisants, pics et nombre de trames. Note les temps d’attente de présentation et le type de build. Vérifie ressources actives et stabilité mémoire.
3. Utilise le Profiler CPU/GPU pour les temps, le Frame Debugger pour l’ordre et la contribution des passes, et les outils mémoire et GPU compatibles avec l’API pour les allocations et captures spécialisées. Mesure séparément l’effet de connexion du profiler ou de l’outil de capture.
4. Optimise le goulot confirmé. Réduis d’abord les points éloignés, le surdessin des volumes, les résolutions trop hautes, les bandes et réflexions coûteuses. Recycle et compacte les particules, évite les readbacks synchrones, et compare le résultat au même parcours. Vérifie les aplats d’écume, les coutures et le ghosting après chaque changement.

[Unity Profiler 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/profiler) · [Water et coûts 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/water-quality-and-performance-decisions.html) · [Protocole de profilage Evoria](../../evoria-performance-engineering/references/profiling-run.md)
