# GEO-137 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Dépôt de crue à débris** dans EVORIA. Ouvre le [README de GEO-137](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Emprise cible 2,2 × 1,0 m, taille des débris selon espèces et événement source. Sédiment GEO-131, GEO-134 + débris organiques GEO-150. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire base de sédiment variable et débris modulaires orientés par obstacles attestés. Placer fragments et bois dans couches séparées.
2. **Prépare ses variantes et sa matière.** Laisse discontinue locale et petite accumulation derrière obstacle avec même événement. Masques de dépôt, patine des clastes et matériaux de débris distincts. Aucune ligne de crue permanente dans la Base Color.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Patch sédiment et modules débris réutilisés, collider selon taille réelle de l’obstacle. Performance par cellule. Berge après crue et retenues d’obstacles, selon histoire de zone fournie. Préserver la capacité de retirer la laisse sans modifier le sol.
4. **Vérifie le résultat spécifique.** Vérifier cohérence historique et pas de bande hivernale uniforme. Exécuter test ligne d’eau distinct du dépôt.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-40](../../../validation/scenarios.md#rg-40) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
