# Fiche de conception d’un fluide

Utiliser ce gabarit pour une étude de système ou une revue de conception demandée. En `MODEL_ONLY`, conserver les paramètres du phénomène dans le `.blend`.

## Besoin dans le paysage

- Jalon, scène, biome, responsable et identifiant du profil
- Phénomène, échelle en mètres, interaction et observable qui motive le travail
- Vues proche, rasante, lointaine et trajectoire pertinente. Lien vers les références naturelles et leurs conditions
- Valeurs attendues à l’état calme et au pic. Critère de réussite physique ou perceptuel

## Choix technique

| Paramètre | Valeur et unité | Provenance, température, pression ou contexte |
|---|---|---|
| Géométrie, niveau et frontières | | |
| Masse volumique, viscosité et loi de comportement | | |
| Tension d’interface, support et mouillabilité | | |
| Température, diffusion et phase | | |
| Absorption, diffusion optique et indice | | |
| Règles de flux, d’humidité et de mélange | | |
| Réglages artistiques | | |

| Méthode envisagée | Observable couvert | Limite, coût estimé et condition de choix |
|---|---|---|
| Voie native ou représentation de référence | | |
| Variante si l’observable manque | | |

- Méthode retenue, pas et résolution, propriétaire du stock, gestion des frontières et des ressources
- Champs et événements publiés avec unités, repère, cadence, capacité, consommateur et comportement hors zone
- Shader, passages HDRP et technique d’épaisseur, qualité du Player et repli par API graphique
- Budgets provisoires en ms CPU et GPU, MiB, capacité particulaire et volumes visibles. Consigner la part de budget disponible après la mesure de référence
- Essais à reproduire dans le [laboratoire](../../references/validation-benchmarks.md) et critères à relever dans le [rapport d’essai](fluid-validation-report.md)
