# GEO-078 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Galet moyen aplati** dans EVORIA. Ouvre le [README de GEO-078](README.md), puis les méthodes nécessaires. [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md)

**Échelle et matériau parent** a,b,c cibles 85 × 57 × 23 mm. Parent siliceux GEO-001/GEO-045 ou autre parent du bassin. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Sculpter disque incomplet non circulaire, sections aux épaisseurs changeantes et lèvre qui ne ferme pas une symétrie parfaite.
2. **Prépare ses variantes et sa matière.** Aplati souple, un côté plus épais et lèvre à légère cassure. UV à travers le chant sans étirement du grain. Brillance de l’usure limitée selon témoin, petites dépressions à la normal.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** LOD protège le chant en vue rase, motif en patch au loin. Collider de banc pour la marche, aucun dans le galet. Poser sur grande face ou en imbrication attestée. Ruissellement et film humide viennent du système fluide.
4. **Vérifie le résultat spécifique.** Contrôler rapport d’axes et effet 'pancake'. Comparer aux plaques anguleuses GEO-043.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-08](../../../validation/scenarios.md#rg-08), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-35](../../../validation/scenarios.md#rg-35) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
