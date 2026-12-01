# Alpes suisses et sélection déterministe des ressources

## Stations de travail

Les profils se lisent à partir du substrat, du drainage, de l’eau, de la pente, de l’exposition, du vent, de la neige, de la compétition et de la région. La topographie locale et l’altitude absolue sont deux entrées distinctes. Les limites forestières du Stillberg illustrent l’interaction entre enneigement, altitude, microtopographie et concurrence. Ces résultats décrivent ce site expérimental et son histoire. [WSL, régénération montagnarde](https://www.wsl.ch/en/projects/mountain-forest-regeneration/) · [SLF, Stillberg](https://www.slf.ch/en/mountain-ecosystems/forest-lines/long-term-study-at-stillberg/)

| Station | Ressources à qualifier | Contrôles de milieu et de port |
|---|---|---|
| Forêt feuillue tempérée, lisière et clairière | Chêne, hêtre, bouleau, érable et merisier selon station | Comparer lumière, profondeur et humidité du sol, port libre et compétition. |
| Ripisylve et alluvions | Saule blanc ou aulne selon perturbation, engorgement et niveau | Lire hauteur de berge, saturation, fluctuations et racines immergées. Varier couronnes et zones d’érosion. |
| Forêt montagnarde mixte | Hêtre, sapin pectiné, érable, pin sylvestre dans zones appropriées, épicéa candidat | Relier substrat, ventilation et exposition de versant à la composition. Réutiliser les taxons déjà qualifiés avec leurs variantes autorisées. |
| Pessière subalpine | Épicéa commun candidat, espèces accompagnatrices du profil régional | Contrôler enneigement, drainage, concurrence, port élancé ou exposé. Comparer cônes pendants, aiguilles et rameaux à sapin distinct. |
| Mélèzes et aroles | Mélèze existant et arolle candidat | Conserver le mélèze caduc et les aiguilles persistantes groupées par cinq de l’arolle. Tenir compte de dynamique régionale et ouverture. [TypoCH](https://www.infoflora.ch/fr/milieux/typoch/6.6.3-foret-de-melezes-et-d-aroles.html) |
| Pinède de montagne et limite supérieure | Pin à crochets dressé candidat selon habitat, pin sylvestre sur station adaptée, mélèze et arolle selon profil | Vents, roche, durée de neige, ancrage et déformation des sujets documentés. Faire la différence avec les formes prostrées du complexe. [Info Flora, pin à crochets](https://www.infoflora.ch/fr/flore/pinus-mugo-subsp-uncinata.html) |

Les espèces méditerranéennes, nord-américaines, tropicales et sèches ont leurs profils de production distincts. Arolle, épicéa et pin à crochets restent des projets HERO à confirmer. Les entrées exploratoires de l’atlas décrivent des taxons. Les variantes d’âge, pente et exposition gardent leur taxon. [WSL, portrait de l’arolle](https://www.wsl.ch/en/publications/swiss-stone-pine-portrait-of-a-mountain-forest-tree/)

## Contrat du générateur futur

1. Charger une liste approuvée avec version de catalogue, profil d’asset, révision, prefab GUID résoluble et variantes approuvées. Toute combinaison inconnue ou simplement présente sur disque déclenche une lacune.
2. Filtrer station, taxon, âge, altitude si le profil la justifie, exposition, sol, pente, humidité et intervalle de distance à l’eau. Filtrer dimensions, empreinte racinaire locale, clearance de colliders et couronne, budgets, sentiers, exclusion et voisinage.
3. Utiliser pivot métrique au collet et profil d’emprise. Ajuster la station avec adaptations racinaires autorisées. Respecter orientation et échelles qualifiées par la fiche, et garder le fût vertical sauf orientation d’un individu dérivé validée. Les sockets d’accessoires restent locaux.
4. Rejouer à partir des entrées versionnées, seed, ordre stable et liste de placements, avec révision de carte et positions/rotations/variant IDs. Pour un échec, renvoyer motif et contraintes qui ont éliminé les candidats, et conserver un signal de manque pour le registre. Aucun solveur ne fabrique ou n’approuve un asset implicitement.

Le [profil de placement](../../assets/templates/placement-profile.json) donne la forme des données, à remplir avec les mesures et les autorisations de l’asset. Les [tests T43–T45](../validation/scenarios.md) contrôlent un cas admis, une liste vide et la station alpine. [Terrain](../../../evoria-terrain-worldbuilding/SKILL.md) · [Végétation](../../../evoria-vegetation-engineering/SKILL.md) · [Génération](../../../evoria-procedural-generation/SKILL.md)
