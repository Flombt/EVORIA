# Localiser les écarts de simulation et de rendu

Commence par un état daté reproductible. Capture heure, seed, profil, direction céleste, zones et stocks avant l’entrée dans les volumes. Isole ensuite le consommateur et vérifie la passe HDRP active. Time seek, mode auteur, couche d’abri ou exposition peuvent faire apparaître plusieurs causes distinctes.

| Symptôme | Premier comparatif |
|---|---|
| Disque et ombre divergent | Comparer vecteur vers l’astre, light forward, nord de scène et gnomon à exposition fixe |
| Changement de zone brutal | Visualiser distance signée, poids et priorités. Vérifier rayon, abri, unités et latence du relevé. |
| Fausses pluies ou dépôts | Mesurer flux en altitude, flux au sol, infiltration et transfert d’eau. Rejouer sans VFX. |
| Flash ou tonnerre désynchronisé | Liste d’événements datés, délai acoustique, horloge de présentation et historique d’exposition |
| Traînées ou instabilité en tournant | Exécuter même passage avec historiques distincts et vérifier Frame Debugger, probes et volume résolu |
| Delta performance inattendu | Comparer Player même pose, profiler culling, pixels transparents, dispatch et transferts |

Enregistre un témoin clair à exposition fixe et un scénario avec transitions combinées. Utilise les sorties des sources de vérité indépendamment des captures. Pour un écart visuel, capture stable et mouvement sur une version identifiée. Pour un défaut CPU/GPU, relève appels, passes et coût reproductible dans le build demandé. Relie les preuves au [laboratoire](weather-laboratory.md), à l’[audit](visual-quality-audit.md) et aux [tests Unity](../../evoria-testing-debugging/SKILL.md).
