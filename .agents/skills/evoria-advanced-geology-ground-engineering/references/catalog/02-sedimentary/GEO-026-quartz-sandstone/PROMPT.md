# GEO-026 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Grès quartzique** dans EVORIA. Ouvre le [README de GEO-026](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,24 × 0,16 × 0,11 m, grains cibles 0,25–0,75 mm. Sédiment consolidé riche en grains quartz, comparer GEO-045 et GEO-129. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter pans de rupture en couches de résistance différente seulement si source. Générer une population de grains 3D qui se termine dans le ciment.
2. **Prépare ses variantes et sa matière.** Grès massif et surface à lits accessibles selon témoin, même taille de grain mesurée. Bake micro-normal à l’échelle réelle. Masques grain et ciment séparés. Orienter UV de litage et vérifier la pente d’éclairement.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau parent + témoin. Éliminer micro-grains géométriques du LOD1 avec conservation du profil de lit. Socle gréseux, granulats et sables locaux dérivés. Garder mêmes bandes sur interfaces des modules.
4. **Vérifie le résultat spécifique.** Comparer grains cimentés au sable meuble et au quartzite recristallisé. Refuser les pixels billes agrandis.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-11](../../../validation/scenarios.md#rg-11) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
