# GEO-129 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sable grossier** dans EVORIA. Ouvre le [README de GEO-129](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Wentworth 0,5–<1 mm en diamètre nominal, coupon 0,8 × 0,8 m. Grains de provenance du bassin, notamment quartz GEO-051 si présent, usage GEO-099. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer population calibrée d’arêtes et arrondis, baker hauteur en texture et ajouter grandes traces de dépôt si le témoin en montre.
2. **Prépare ses variantes et sa matière.** Lot sec bien trié et sable mêlé de grains plus fins d’un secteur voisin sourcé. Normal grain calibrée par mètres UV, roughness et capillarité représentées par états visuels. Retenir densité adaptée à la distance.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau/patch, collider de surface. Aucun mesh runtime par grain. Mesurer aliasing et mémoire des normals. Déposer dans zones où les conditions du cours sont cohérentes. Accumulations et interstices selon relief, pas de sable partout en rive.
4. **Vérifie le résultat spécifique.** Vérifier taille sur macro et distinguer GEO-130 et GEO-114. Refuser grains occupant plusieurs cm.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-24](../../../validation/scenarios.md#rg-24), [RG-26](../../../validation/scenarios.md#rg-26), [RG-39](../../../validation/scenarios.md#rg-39) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
