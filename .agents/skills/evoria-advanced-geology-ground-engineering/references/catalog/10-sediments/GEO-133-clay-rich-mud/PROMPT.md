# GEO-133 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Boue argileuse** dans EVORIA. Ouvre le [README de GEO-133](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** Patch 1 × 0,8 m, cases de fissure cibles 2–12 cm seulement si relevées. Dépôt à fines argileuses, GEO-116 GEO-124 comme comparateurs. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire état humide agrégé avec creux lissés, puis coupe sèche avec réseaux irréguliers interrompus, forme de plaques conditionnelle.
2. **Prépare ses variantes et sa matière.** Masse humide, peau sèche partiellement fendue et coupe de dépôt si témoin. Masques d’état et variation lente de roughness, séparation des reflets d’eau. LOD1 conserve grandes fentes visibles, micro-pore au bake.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Couche et patch statique de dessiccation, collision de terrain. Coupler un solver seulement si fluides le fournit. Mesurer le delta des états. Bas-fonds et creux sur substrat compatible. Maintenir le même datum pour immersion et saturation via fluides/météo.
4. **Vérifie le résultat spécifique.** Comparer humidité/rugosité et changement géométrique. Rejeter craquelure hexagonale universelle ou faux solver par matériau.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26), [RG-27](../../../validation/scenarios.md#rg-27), [RG-30](../../../validation/scenarios.md#rg-30), [RG-38](../../../validation/scenarios.md#rg-38) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
