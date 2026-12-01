# GEO-053 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Quartz fumé** dans EVORIA. Ouvre le [README de GEO-053](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Fragment 0,08 × 0,055 × 0,045 m, limites de couleur à relever sur témoin. Quartz GEO-052, filon ou cavité granitique GEO-059. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire un fragment cassé avec bord mince, bases incomplètes et une face prismatique seulement si le témoin la justifie.
2. **Prépare ses variantes et sa matière.** Brun léger et gris plus dense à partir de spécimens distincts. Assombrissement dépendant de l’épaisseur et petites zones internes. Gérer la roughness par type de surface. Aucun effet métallique.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Mesh témoin avec repli opaque si transmission coûteuse. Collision d’un éventuel hôte uniquement. Occurence rare, scénario de filon compatible validé par le profil de site. Garder état sec de référence.
4. **Vérifie le résultat spécifique.** Refuser noir opaque uniforme ou saturation ambre vive. Comparer épaisseurs et texture à GEO-052.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-07](../../../validation/scenarios.md#rg-07), [RG-08](../../../validation/scenarios.md#rg-08), [RG-33](../../../validation/scenarios.md#rg-33) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
