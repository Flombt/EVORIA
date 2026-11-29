# Budgets, qualité et échelles

Le profil Ultra est la référence jouable du cahier des charges. La cible de mesure est 60 images/s à 2560 × 1440 (16,67 ms), sur RTX 5070 Ti Laptop 12 Go, Core Ultra 7 255HX et 32 Go. L’écran QHD+ 240 Hz peut afficher une résolution distincte. Consigne la résolution réelle, l’upscaling, les paramètres de puissance, le build et l’API. Le README contient aussi une cible générale à 1080p. Le cadre de mesure est celui du [pipeline graphique](../../../../docs/GRAPHICS_PIPELINE.md).

| Poste | Cible GPU provisoire à confirmer en ms |
|---|---:|
| Nuages | 0,85 |
| Brouillard et rayons | 0,60 |
| Surcoût d’ombres atmosphériques et célestes | 0,50 |
| Précipitations et particules proches | 0,45 |
| Actualisations de réflexions, amorties | 0,30 |
| Aurores et optique locale | 0,25 |
| Simulation locale compute | 0,25 |

La somme indicative de 3,20 ms sert à organiser la première campagne. Mesure aussi les pointes, notamment le rafraîchissement d’une probe et le premier épisode. Identifie CPU principal et rendu, VRAM, allocations, lecture GPU et ensemble des systèmes en concurrence. Compare Player même pose, mêmes seeds et mêmes autres systèmes avec et sans fonctionnalité. Relève distribution, médiane et p95/p99, avec capture du Profiler/Frame Debugger et durée identifiées. [Profilage Evoria](../../evoria-performance-engineering/SKILL.md)

| Qualité envisagée | Ajustement |
|---|---|
| Performance | Couverture distante et volumes locaux allégés, portée et fréquence de probes limitées, particules proches réduites |
| High | Référence intermédiaire à caler sur les mesures, ombres et brouillard dépendant du profil |
| Ultra | Rendu volumétrique ciblé avec cadence et délais mesurés, captures jouables |
| Cinematic | Pas et distances supérieurs si nécessaires, cadences et exposition adaptées aux captures |

Traite le ciel astronomique en direction et interpolation, le régional par champs, le local par tuiles/volumes et le proche à la frame. Comme points de départ, simule les cibles météo à basse fréquence, interpole le rendu chaque frame et resample la géométrie céleste selon l’erreur angulaire et l’échelle de temps. Mets à jour ciel d’éclairage, reflets et dépôts quand leurs seuils sont franchis. Les profils simplifient la présentation tout en conservant horloge, vents, causes et conséquence utiles.
