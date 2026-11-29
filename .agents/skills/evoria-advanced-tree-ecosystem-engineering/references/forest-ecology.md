# Écologie forestière, stations et distribution

## Dessiner le peuplement à partir du milieu

Décris climat, altitude, exposition, substrat, humidité, pente, eau, lumière, perturbations et gestion historique du secteur. Sélectionne les espèces sur un inventaire ou une référence de station pertinente. Deux essences d’un même atlas peuvent relever de régions ou stades distincts. Les microhabitats et organismes associés s’interprètent à la parcelle et à l’arbre. [Atlas européen JRC](https://forest.jrc.ec.europa.eu/en/european-atlas/atlas-download-page/) · [Atlas Evoria](dendrology-species-atlas.md)

| Échelle | Informations et décision |
|---|---|
| Biome et parcelle | Strates, expositions, clairières, lisières, taillis, sites ripariens, bois mort et mosaïque d’âges |
| Cellule de placement | Pente, hauteur relative, lumière accessible, profondeur et humidité, distances au chemin et à l’eau |
| Individu | Port ouvert ou en concurrence, classe de hauteur, diamètre, âge apparent et variantes d’espèce |
| Collet | Contact avec sol, état de litière, supports et zones à préserver pour le parcours |

## Répartir, simuler et composer

1. Crée des cartes de convenance par essence, avec exclusions dures pour surfaces incompatibles et variations souples selon sol, humidité et exposition. Garde leur provenance. Les choix de direction artistique peuvent créer une clairière ou un point fort et sont distingués des observations écologiques.
2. Génère les candidats avec une seed et des sous-graines stables. Utilise une séparation variable d’après taille de couronne ou classe d’âge et maintiens des groupes irréguliers. Un échantillonnage Poisson ou une grille bruitée règle les distances, mais les gradients de densité et les perturbations évitent une plantation régulière.
3. Estime la compétition locale par occupation et proximité si utile. Recalibre le port des individus isolés ou dominés. Crée des îlots de jeunes arbres, vieux sujets et bois mort selon la référence. Garde corridors, clairières et niches de régénération.
4. Stocke placements peints, exclusions et Hero Trees indépendamment des sorties générées. Pour retester, rejoue la même seed et compare coupes et silhouettes. Change une carte à la fois, observe station, collisions et performances.

À la lisière, vérifie densité et orientation de couronne et la lecture depuis le regard humain. Pour le placement généralisé des strates, associe [Végétation](../../evoria-vegetation-engineering/SKILL.md) et [Génération procédurale](../../evoria-procedural-generation/SKILL.md). [Données d’arbres](procedural-tree-generation.md) · [Validation dense](tree-laboratory.md)
