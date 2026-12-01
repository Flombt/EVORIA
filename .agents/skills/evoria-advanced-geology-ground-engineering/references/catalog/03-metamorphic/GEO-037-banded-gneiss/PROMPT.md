# GEO-037 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Gneiss rubané** dans EVORIA. Ouvre le [README de GEO-037](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,28 × 0,20 × 0,14 m, bandes mm–cm selon témoin. Socle gneissique, comparer GEO-038 et GEO-039. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Plier des domaines 3D d’épaisseur et de continuité variables. Casser le volume après leur construction, ajouter joints obliques et quelques plans d’arrachement liés à la foliation.
2. **Prépare ses variantes et sa matière.** Bandes faiblement courbées et domaine à boudinage attesté sur référence. Projections orientées selon le repère du massif. Petits micas masqués et filtrés et quartz-feldspath à variation de grain sans aplats.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau orienté et témoin, LOD préserve rubanement et grands décrochements. Proxy de massif sur module. Réutiliser le repère structural de la paroi. Géométrie de blocs isolés et galets GEO-082 dérivée sans tourner les lits du massif.
4. **Vérifie le résultat spécifique.** Comparer granite et calcaire sous même lumière. Le test doit montrer la continuité d’au moins trois faces et du raccord choisi.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
