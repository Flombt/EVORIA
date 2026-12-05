# Rapport d’audit lumière

Utiliser ce gabarit pour un rapport d’étude, d’intégration ou d’audit explicitement demandé.

## Périmètre et état

Indiquer le phénomène, la scène et le profil, l’autorité des entrées, les versions et l’état initial. Associer la fiche de test JSON et le [journal de capture](capture-log.md).

## Résultats

| Scénario | Précondition et variable isolée | Attendu et tolérance | Observation et mesures | Preuve | Statut |
|---|---|---|---|---|---|
| | | | | | |

Pour une mesure, relever valeur, unité, méthode et incertitude disponible. Dans la fiche JSON, utiliser les clés `name`, `value`, `unit`, `method`. La valeur peut décrire une observation qualitative et l’unité vaut alors « qualitative ». Une preuve locale comporte `kind` (`image`, `video`, `data` ou `log`) et `path` (relatif à la fiche ou absolu). Enregistrer le cas simulé comme fixture.

## Décision

Expliquer correction, limites, repli et scénario de retest. Pour BLOCKED, indiquer le prérequis. Pour la performance, joindre le [relevé Player](benchmark.md).
