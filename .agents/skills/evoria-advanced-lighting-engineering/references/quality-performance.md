# Qualité, budgets GPU et protocole de mesure

Utilise le même snapshot et le même contenu pour les quatre profils cibles. Varie la résolution, l’échantillonnage, les distances, l’historique, les méthodes et les budgets. Dans le projet inspecté, High et Ultra existent comme réglages Unity. Les profils ci-dessous sont des politiques d’essai, à associer à des assets de qualité après calibration.

| Profil | Point de départ en rastérisation | Options à qualifier et sens du repli |
|---|---|---|
| Performance | Une priorité d’ombre céleste, atlas et distance concentrés près de la caméra, ciel et sondes ciblées, volumes locaux bornés | Réduire les passes hors champ ou à faible contribution. Garder contacts, reflets d’environnement et transitions de lumière lisibles. |
| High | Distance d’ombre et qualité volumétrique plus élevées où on les distingue. Récepteurs PBR et transmission sur les zones proches. | Tester SSGI ou APV selon la couverture, puis SSR selon le matériau. Prévoir des sondes pertinentes et un ciel à jour. |
| Ultra | Référence jouable. Priorité à la stabilité de la canopée et de l’eau, au contact à courte distance, aux transitions et à l’équilibre sous-bois/clairière. | Ajouter chaque passe coûteuse si son gain sur le trajet vaut son coût. DXR facultatif. Garder la branche raster validée. |
| Cinematic | Distance et précision accrues pour un plan documenté, plus grand budget historique en capture. | Évaluer RT ou path tracing sur matériel et scène compatibles, avec cas eau, VFX, volumes et végétation. Chiffrer le temps image et relever les différences de résultat. |

La cible proposée à étudier est 60 i/s à QHD ou QHD+ pour l’Ultra sur RTX 5070 Ti Laptop 12 Go, Ultra 7 255HX et 32 Go de RAM. Indique les dimensions exactes du mode QHD+ si retenu. 60 i/s correspond à ~16,67 ms par trame pour le jeu entier. La cible historique du README est à 1080p. Établis une enveloppe par passe après un premier profilage dans un Player représentatif. [Pipeline graphique](../../../../docs/GRAPHICS_PIPELINE.md)

## Trouver le poste limitant

1. Rejoue la traversée de forêt dense, la lisière avec brume, la rive et un travelling près de l’eau. Garde des mesures fixes de comparaison. Prépare le [gabarit de benchmark](../assets/templates/benchmark.md) avec le build, l’API, le matériel, le driver, les résolutions et la vitesse du trajet.
2. Préchauffe les passes, shaders, caches et la machine. Relève alimentation, mode GPU, VSync/cap, température, fréquence et consommation accessibles. Enregistre séparément les chargements et les séquences stabilisées. Répète le même parcours plusieurs fois et garde les traces par run.
3. Distingue CPU main/render, GPU, mémoire résidente et pic de VRAM, GC et attente de présentation. CPU et GPU se recouvrent, donc leurs temps ne s’additionnent pas comme budget de trame. Rapporte médiane et p95 des temps, taille d’échantillon et pics récurrents. Si une métrique GPU manque, note l’outil et la disponibilité. Les mesures de la vue éditeur sont des diagnostics.
4. Isole une passe avec Rendering Debugger et Frame Debugger. Mesure ensuite son coût avec un GPU Profiler ou un outil compatible sans capture intrusive, sur un trajet identique. Pour les comparaisons de qualité, garde aussi un témoin natif TAA et les résolutions de rendu et de sortie.
5. Conserve une amélioration si elle préserve les observables du scénario. Ajuste d’abord la répartition des cascades et le culling de cast/far LOD, la fréquence des sondes, les zones impliquées, les distances et la résolution volumétrique. Surveille la mémoire APV, le stockage des scénarios, l’overshading, les layers transparents et les variantes shaders.

À instrumenter selon le résultat attendu : cascades et draw calls de cast, effets écran et denoise, captures de sondes, intégration et reprojection volumes, eau/particules/transparences, GGX aliasing et géométrie, I/O des tuiles et pics de cache après changement d’état. La capture Frame Debugger sert à identifier les passes. Prends la mesure de performance sur un run adapté et identifié. [Performance EVORIA](../../evoria-performance-engineering/SKILL.md) · [Compatibilité](compatibility.md)
