# GEO-021 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Calcaire coquillier** dans EVORIA. Ouvre le [README de GEO-021](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,24 × 0,17 × 0,10 m, fragments cibles 2–25 mm selon bioclastes choisis. Calcaire bioclastique, matrice GEO-019 selon référence. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Épaissir les morceaux de coquille, placer quelques coupes et disloquer les contours, sans étaler de coquilles entières dessus. Relier les fragments à un plan de dépôt si documenté.
2. **Prépare ses variantes et sa matière.** Forte concentration de débris et niveau à fragments dispersés, avec même famille de coquilles attestées. Masques coquille/ciment/matrice. Normal des lamelles fines et occlusion des creux localisée. UV traversants aux ruptures et aucun reflet nacré systématique.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Conserver les déchaussements marquants au LOD. Collider continu au niveau du banc. Uniquement banc bioclastique sélectionné, pas d’incrustations sur chaque calcaire. Érosion peut dégager localement certaines coquilles.
4. **Vérifie le résultat spécifique.** Vérifier que les sections de coquilles se lisent sur arête et que la roche reste consolidée au clay.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
