# Coût de l’eau selon scène et profil

Pour une mission distincte de performance en jeu, mesurer un Player à résolution, qualité, API graphique, GPU, CPU, options HDRP et caméra identifiés. La production Blender utilise le budget de lecture du [standard V2](../production/physics-first.md). Le poste de référence vérifié possède une RTX 5070 Ti Laptop GPU (12 227 MiB rapportés par le pilote), Intel Core Ultra 7 255HX et 32 Go de RAM installée. Une cible de 60 images/s à 2560×1440 ou 2560×1600 représente 16,67 ms partagées. L’eau reçoit un budget déterminé à partir du coût de la scène, des usages et des percentiles mesurés. Vérifier l’API cible et le profil Apple Silicon séparément s’ils sont requis.

| Profil | Fonction du budget |
| --- | --- |
| Performance | Surface continue, champ léger, faibles coûts de particules et de résolution de réflexion. Utiliser des replis stables. |
| High | Microrelief, contrastes et effets locaux proches, mise à jour limitée des réflexions. |
| Ultra | Candidats haute qualité pour optique, caustiques, impact et certains volumes. Comparer contribution et coût séparément. |
| Cinematic | Mesure isolée de haute qualité. Autoriser caches locaux et budgets supérieurs si le plan ou le matériel le permet. |

Garder hauteur de référence, sens, joints et événements significatifs lors des transitions de LOD. Les effets sortent de la pleine résolution par importance écran, distance et occultation. Réduire fréquence, nombre ou taille des particules, résolution/reflets et caustiques avec fades. Ne pas arrêter un état global de débit quand son rendu sort du cadre. Grouper la surface pour les segments contigus, réutiliser buffers et matériaux, limiter transparences chevauchées et respecter la portée des requêtes CPU. Dans les domaines locaux, mesurer la résolution utile et les pointes lors d’une crue. [Fluides, performance](../../../evoria-advanced-fluid-engineering/references/fluid-performance.md)

## Protocole comparatif

Sur une prise reproductible, faire plusieurs passages après warm-up. Relever baseline sans couche aquatique, rendu avec surface seule, puis ajouts séparés des reflets, caustiques, particules, brume, requêtes CPU et cache. Comparer 3/10/30 modules stables, une chute proche et plusieurs lointaines, une vue forestière avec météo, ainsi que l’ouverture des menus et la reprise de mouvement si pertinente. Relever médiane et p95 des temps CPU/GPU, VRAM, allocations, appels et passes, overdraw et coût de cache. Chronométrer la pose et la mise à jour séparément. Enregistrer profil, version, scène, résolution de sortie/interne, API, VSync, limite et éventuel DLSS/FSR. Comparer les modes à point de vue identique et consigner la contribution de chaque couche. Dans le rapport, l’objectif reste une cible tant que les mesures ne sont pas produites. [T59 à T62](../validation/scenarios.md#t59)
