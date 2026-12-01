# GEO-115 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sol limoneux forestier** dans EVORIA. Ouvre le [README de GEO-115](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Patch 1 × 1 m, classe limoneuse de terre fine issue d’une mesure. Matériau fin, liens GEO-110 et GEO-131 selon environnement. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Façonner matrice fine, petites mottes et plages encroûtées uniquement si observées. Garder fentes et ondulations de faible ampleur.
2. **Prépare ses variantes et sa matière.** A régulier agrégé et surface encroûtée locale après séchage, si deux contextes étayés. Relief plus fin que GEO-114, mips et variation de texture liée au tassement. Ajuster mat sec et état humide via provider.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Layer de sol, patch si croûte particulière, collider du terrain. Mesurer normal et variation en rase lumière. Bas de pente ou profil à apport fin avéré. Tester la transition du dépôt récent au sol développé avec organique.
4. **Vérifie le résultat spécifique.** Comparer matrice à GEO-114 et GEO-131. Refuser grains grossiers peints ou craquelures argileuses partout.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
