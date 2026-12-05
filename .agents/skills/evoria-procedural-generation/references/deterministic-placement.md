# Placement déterministe avec retouches artistiques

Pour une parcelle à substrat naturel, lire le [contact SOIL](../../evoria-advanced-soil-earth-engineering/references/vegetation-contact-and-transitions.md) et le [raccord métrique SOIL](../../evoria-advanced-soil-earth-engineering/references/modular-surface-contract.md). Consommer le support évalué et sa révision avant la pose. Conserver la graine et les IDs de candidats avec un propriétaire unique aux frontières.

## Entrées et règles

| Entrée | Origine et interprétation |
|---|---|
| Seed et révision des règles | Enregistrées avec la configuration de la zone, pour reproduire la liste de sorties |
| Relief et normales | Terrain en coordonnées monde, hauteur en mètres et pente en degrés |
| Densité, humidité, ombre, exposition | Masques alignés sur la même origine, valeurs linéaires bornées et interpolation documentée à l’import |
| Restrictions | Eau, chemin, objets permanents et zones d’exclusion peintes en priorité |
| Éléments imposés | Positions artistiques qui participent aux exclusions locales et restent sous contrôle manuel |

1. Découpe en cellules stables en coordonnées de zone. Dérive les flux pseudo-aléatoires de la seed, des coordonnées entières et d’une clé d’espèce stable. Choisis un hachage déterministe documenté. Préserve les clés lorsque les assets sont réordonnés. Une chaîne dont le hachage dépend du processus ne convient pas comme identifiant.
2. Évalue les exclusions, la densité locale, puis l’affinité des espèces et leurs espacements. Pour un Poisson Disk ou une autre contrainte entre voisins, traite la zone ensemble ou définis une marge et une priorité stable pour les candidats des tuiles adjacentes. Teste les points à cheval sur la limite.
3. Conserve pour chaque sortie un identifiant de zone, cellule et candidat, muni d’une clé de règle si nécessaire. Trie avant application et compare à l’état existant. Une prévisualisation doit rendre visibles les entrées, retouches et écarts. Fais les opérations autorisées via l’éditeur. [Outils Unity dans Evoria](../../evoria-editor-tooling/SKILL.md)

## Jeu de contrôle pour la lisière

1. Prends deux parcelles contiguës avec chemin, berge et quelques plantes placées à la main. Augmente densité et humidité dans une bande autour de la rive. Force une ouverture dans un masque artistique.
2. Produis deux listes triées avec les mêmes entrées en sessions distinctes. Compare identifiants, espèces et transformations. Énonce la tolérance si des opérations sur flottants varient selon la plateforme, ou conserve une sortie d’éditeur versionnée lorsqu’une identité stricte est nécessaire.
3. Relance la zone complète puis les parcelles dans l’ordre inverse si le générateur promet leur indépendance. Vérifie espacement, absence de doublons, zones exclues et retour des retouches. Change seulement la seed puis seulement l’humidité, et vérifie que leurs effets correspondent aux règles.
4. Pour un motif de bandes, affiche le masque et les coordonnées d’échantillonnage. Pour une densité inattendue, compte les candidats rejetés par raison. Mesure coût de génération et coût de rendu sur des résultats représentatifs avant de changer l’algorithme.
