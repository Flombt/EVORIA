# GEO-001 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Granite à grain moyen** dans EVORIA. Ouvre le [README de GEO-001](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,24 × 0,16 × 0,12 m, grains dominants de 2–5 mm. Socle granitique, composants GEO-051 GEO-054 GEO-055 GEO-057. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un volume minéral 3D à domaines imbriqués puis tailler un joint oblique qui traverse les domaines. Éroder sélectivement le bord des feldspaths en peau.
2. **Prépare ses variantes et sa matière.** Cassure fraîche, peau mate altérée, bord de joint taché sans changement de grain. Lier couleur, relief et rugosité aux mêmes domaines. Quartz gris vitreux, feldspath plus diffus, reflets discrets des lames de mica. UV cacher la couture sur la face de pose.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau parent et un témoin inspectable. Bake les grains, conserve les éclats de contour. Chaque bloc consommateur décide de sa collision. Appliquer GEO-063 ou GEO-073 selon les points d’appui. Joints et variantes humides en espace objet commun, arène GEO-102 au pied si observée.
4. **Vérifie le résultat spécifique.** Refuser les points noirs uniformes et les taches de quartz décollées en tranche. Comparer les tailles de grains à GEO-002 à dimensions égales.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
