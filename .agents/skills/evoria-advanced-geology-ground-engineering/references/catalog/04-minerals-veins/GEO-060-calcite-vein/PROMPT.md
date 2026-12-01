# GEO-060 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Veine de calcite** dans EVORIA. Ouvre le [README de GEO-060](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Hôte 0,42 × 0,30 × 0,22 m, veine cible 4–25 mm. GEO-058, hôte carbonaté GEO-019 ou autre hôte documenté. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Créer un ruban à bords irréguliers et, si documenté, de petits ponts dans fissure partiellement remplie. Casser la forme hôte et filon ensemble.
2. **Prépare ses variantes et sa matière.** Filon fermé frais et variante à bord altéré ou fente résiduelle justifiée. Contraste de rugosité minéral/matrice, clivage au bake, hauteur uniquement si altération différentielle visible. Pas de trait purement peint.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau parent et masque de veine, collider du module hôte. LOD protège intersections majeures. Conditionner au site et à la minéralogie constatée. Ne pas déduire une veine de calcite d’une trace blanche ou d’eau.
4. **Vérifie le résultat spécifique.** Vérifier continuité et nature du matériau par la preuve. Comparer le quartz sans copier sa conque.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
