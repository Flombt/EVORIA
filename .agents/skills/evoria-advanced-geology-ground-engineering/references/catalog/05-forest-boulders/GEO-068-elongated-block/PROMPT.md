# GEO-068 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc allongé** dans EVORIA. Ouvre le [README de GEO-068](README.md), puis les méthodes nécessaires. [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md)

**Échelle et matériau parent** Bloc 1,20 × 0,49 × 0,38 m. Parent local GEO-001, GEO-037 ou GEO-026 suivant profil. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Tracer axe directeur légèrement infléchi et sections polygonales différentes. Rompre une extrémité plus aiguë et décentrer la masse à l’autre bout.
2. **Prépare ses variantes et sa matière.** Cale, lame épaisse allongée et forme longue à extrémité en biseau. Texture en mètres et grain constant d’un bout à l’autre. UV contrôler étirement le long de l’axe, microrelief hérité.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Proxy allongé à une enveloppe ou deux volumes simples, LOD préserve les deux extrémités et la face basse. Distribuer en pied de rupture en orientant suivant pente et appui, pas tous vers l’aval si observation manque.
4. **Vérifie le résultat spécifique.** Refuser extrusion répétée ou bloc juste mis à l’échelle. Vérifier proportions et assise aux deux bouts.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
