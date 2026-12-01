# GEO-109 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Sol à humus de type mor** dans EVORIA. Ouvre le [README de GEO-109](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Coupe témoin 0,70 × 0,50 m, épaisseur de couche organique relevée. GEO-104/GEO-105 et horizon minéral du profil, possible GEO-111. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Modéliser une nappe organique distincte aux épaisseurs variables. Garder les détails de décomposition, racines et limites relevées.
2. **Prépare ses variantes et sa matière.** Témoin avec épaisseur relevée et variante locale plus mince si attestée. Textures par types organiques, contrastes de matrice et détail fibreux, pas de noir uniforme. Masques d’état séparés.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Éprouvette stratifiée et layer de surface si demandé. Collision du terrain, LOD conserve discontinuité de section. Réserver à station compatible et profil confirmé. Documenter couvert, drainage, matière et interprétation du site.
4. **Vérifie le résultat spécifique.** Comparer à GEO-108 et GEO-138 en coupe et contexte. Vérifier les critères structuraux de la nomenclature.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-27](../../../validation/scenarios.md#rg-27) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
