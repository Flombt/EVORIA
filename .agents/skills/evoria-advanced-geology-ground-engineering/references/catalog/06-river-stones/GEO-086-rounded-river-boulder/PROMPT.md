# GEO-086 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Bloc de rivière émoussé** dans EVORIA. Ouvre le [README de GEO-086](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 0,92 × 0,67 × 0,51 m. Parent du bassin GEO-001 ou GEO-037. Surface et immersion relatives au fluide. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Conserver zones de contact et bord en creux. Sculpter quelques pans émoussés et asymétrie, garder une section crédible immergée.
2. **Prépare ses variantes et sa matière.** Volume majoritairement immergé et variante avec plus de surface exposée à même géométrie. Matière sèche neutre, variation humide par hauteur locale de l’eau et produits météo, sans ligne d’eau en Base Color. LOD conserve dégradés.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Proxy simplifié du bloc et collider d’obstacle. LOD garde volume émergé à plusieurs niveaux d’eau, benchmark proche. Ancrer sur le lit avec amont/aval lisibles et vérifier niveau/ombres. L’eau reçoit la géométrie d’obstacle compatible.
4. **Vérifie le résultat spécifique.** Tester ligne d’immersion évolutive et contact au fond. Refuser reflet doublé et base plate visible au rasant.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-14](../../../validation/scenarios.md#rg-14), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
