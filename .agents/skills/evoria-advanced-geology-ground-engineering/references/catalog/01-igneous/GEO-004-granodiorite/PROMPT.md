# GEO-004 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Granodiorite** dans EVORIA. Ouvre le [README de GEO-004](README.md), puis les méthodes nécessaires. [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Témoin 0,22 × 0,15 × 0,10 m avec lecture millimétrique. Plutonique à quartz, plagioclase dominant parmi les feldspaths, GEO-055. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Distribuer domaines clairs souvent subautomorphes et quartz à contours complexes. Faire une fracture traversante puis isoler en masque la surimpression d’altération.
2. **Prépare ses variantes et sa matière.** Deux témoins à contraste variable de minéraux sombres d’après photos, à échelle constante. Employer une rugosité distincte par phase. Garder les macles observées en lame comme preuve d’identification, avec stries en surface seulement si visibles en photo.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Même UV matérielle que les témoins plutoniques, pas de collider du matériau. Les LOD réduisent les échardes du témoin en gardant la cassure principale. Massif granodioritique déclaré ou échantillon de comparaison. Identifier le corps géologique à la place d’une variation de couleur du granite.
4. **Vérifie le résultat spécifique.** Comparer à granite et tonalite, et faire vérifier la dominance relative sur la source. Une photo seule ne donne pas les proportions modales.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
