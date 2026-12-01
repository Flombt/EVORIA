# GEO-023 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Dolomie** dans EVORIA. Ouvre le [README de GEO-023](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,23 × 0,16 × 0,12 m, détail cristallin mesuré en macro. Roche à dolomite, comparer la roche GEO-022 et le minéral calcite GEO-058. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Organiser une mosaïque microcristalline plus ou moins nette et découper des joints sans supposer de cristaux délimités à l’œil dans tous les cas.
2. **Prépare ses variantes et sa matière.** Texture fine et faciès cristallin sous la même lumière, à partir de deux témoins. Rugosité et teinte liées à la texture documentée. Éviter les map spéculaires issues de l’image non corrigée.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau parent et bloc de référence, LOD conserve cassure porteuse. Comparer à l’échelle de texture du calcaire compact. Massif dolomitique ou niveaux cartographiés. Qualifier fissures et écoulement séparément des propriétés visuelles.
4. **Vérifie le résultat spécifique.** Refuser calcaire teinté comme méthode d’identification et porosité uniforme ajoutée. Confirmer matière dominée par dolomite.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
