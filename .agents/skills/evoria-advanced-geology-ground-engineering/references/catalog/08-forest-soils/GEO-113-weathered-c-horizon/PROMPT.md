# GEO-113 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Horizon C altéré** dans EVORIA. Ouvre le [README de GEO-113](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe 0,90 × 0,60 m avec fragments cibles 5–80 mm pour témoin granitique. Matériau parental altéré GEO-001 ou alternatif, transition GEO-102 et R. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Construire matrice avec fragments hérités et zones à structure du parent conservée quand attestées. Ouvrir la coupe à différents niveaux d’altération.
2. **Prépare ses variantes et sa matière.** Granite désagrégé et C à fragments d’un parent alternatif sourcé. Roche parent et fraction meuble à grain cohérent, transition de rugosité graduée. Bake matrice et réelles silhouettes de fragments.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Patch de coupe, collider de terrain et limites conservées au LOD. Texture de fond à l’échelle de fragments. Au bas de coupe ou talus, lier à source de dépôts compatibles. Continuer vers roche intacte ou transition exposée documentée.
4. **Vérifie le résultat spécifique.** Vérifier passage matériau altéré–socle et absence de tracé universel de niveau. Comparer aux colluvions transportées.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-10](../../../validation/scenarios.md#rg-10), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
