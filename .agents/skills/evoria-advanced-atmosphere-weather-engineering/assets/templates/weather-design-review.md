# Fiche de conception atmosphérique

## Entrées

| Champ | Valeur |
|---|---|
| Phénomène, objectif et statut du jalon | |
| Site, repère, altitude et chronologie UTC ou fictive | |
| Biome, données sources, versions et licences | |
| Déclencheur, témoins et fin naturelle | |
| Time step, seed, mode auteur ou procédural | |
| Échelle, poses, champ de vision et résolution | |
| Données physiques, règles approchées et choix artistiques | |
| Systèmes consommateurs et propriétaire de l’état persistant | |

## Données partagées

Renseigne sources d’autorité, types et unités, fréquence, pas de temps, priorités de mélange, seuils et durées. Indique les entrées de sauvegarde et les conséquences de la pause, de l’accélération, du seek ou du changement de zone. Décris les sorties distinctes en altitude, en surface et sous abri si le scénario le demande.

## Rendu et validation

Renseigne les fonctionnalités de la version HDRP, alternatives en fonction de la qualité, profil du Player, plafond de coût, preuves scientifiques, cas d’audit graphique et témoins. Si le cas doit être rejoué, enregistre une chronologie et les poses. Utilise le [compte rendu](weather-validation-report.md) pour les résultats.

Le [JSON fourni](weather-scenario.json) est une colonne liquide de démonstration, avec interpolation linéaire des valeurs entre clés. Les temps sont des secondes d’environnement après `startUtc` et le vent est le vecteur vers sa destination en m/s. Le flux au sol reste compris entre zéro et le flux en altitude dans ce modèle local sans convergence. Le premier palier représente une pluie en altitude privée d’apport au sol à t=60 s. La valeur attendue d’eau au sol est l’intégrale des taux, soit 0,95 mm avant ruissellement, dépôt ou infiltration. Voir [le contrat météo](../../references/weather-data-models.md).
