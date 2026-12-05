# Stade calculé, événements et états superposés

| Entrée ou sortie | Fournisseur et règle |
|---|---|
| Temps canonique et calendrier | [Horloge EVORIA](../../evoria-advanced-atmosphere-weather-engineering/references/world-time-system.md). Conserver le jour biologique dans le calendrier configuré et séparer le temps d’observation locale. |
| Station et climat | Biome et terrain fournissent la station. Météo fournit les séries requises pour le profil, par exemple température moyenne, durée du jour et humidité du support. Préciser version, couverture et règle en cas de donnée absente. |
| Profil du taxon | ID de taxon, version, fenêtres et états possibles, preuves, paramètres artistiques bornés, variantes autorisées, positions ou cohortes et familles d’organes. |
| État de l’individu | ID stable, stade, progression, variante, visibilité ou densité d’organes, éligibilité à la chute ou à la dispersion. Garder l’évaluation indépendante du nombre d’images écoulées. |
| Dépôt et effets | NAT-05 et NAT-06 consomment les apports et la saison. NAT-08 anime un organe déjà éligible. VFX consomme des déclencheurs datés si la mission les prévoit. |
| Surface | NAT-10 applique humidité, givre ou neige à l’organe présent. L’éclairage calcule la réponse de scène. |

Pour rejouer, les mêmes date, profil, station, ID et historique climatique donnent le même état. Pour des événements transitoires, donner un ID stable à une occurrence par individu, type et fenêtre. Une reconstruction après retour de date retrouve le stock persistant et reprend les événements vivants dans leur intervalle, selon le [contrat d’horloge](../../evoria-advanced-atmosphere-weather-engineering/references/world-time-system.md). Adapter la cadence au temps biologique, mutualiser par cellule ou cohorte quand approprié et réserver le pas d’animation à la transition visible.
