# GEO-104 — Prompt de production

Utilise $evoria-advanced-geology-ground-engineering pour produire **Litière d'aiguilles** dans EVORIA. Ouvre le [README de GEO-104](README.md), puis les méthodes nécessaires. [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md)

**Échelle et matériau parent** Éprouvette 1 × 1 m, longueur et largeur d’aiguilles selon espèce source. Organes arbre de conifère, substrats GEO-105/GEO-106. Si l’échelle réelle ou la provenance diffère, reporte la mesure et le choix dans le profil avant de poursuivre.

1. **Construis la référence.** Distribuer courbes et aiguilles avec regroupements irréguliers et orientations par sous-zone. Limiter grandes instances aux organes reconnaissables.
2. **Prépare ses variantes et sa matière.** Poche récente sous arbre et mélange dégradé vers GEO-105 en périphérie. Texture de base fondue avec fines, normal fine adaptée au mip, teintes issues de l’état mort et absorptions documentées pour quelques organes.
3. **Intègre la représentation utile dans la copie de travail EVORIA.** Matériau dominant à mi-distance, géométrie regroupée pour aiguilles proches et cônes rares. Collider du sol seul. Sous conifères du biome, densité guidée par couronne, vent et abri lorsque données disponibles, pas uniformément sous toutes les essences.
4. **Vérifie le résultat spécifique.** Contrôler le relief en rase lumière et éviter spaghettis rectilignes, tapis uniforme et spec scintillante.

Présente sur [fond blanc et plateau blanc mat](../../../validation/white-stage.md), avec gros plan à l’échelle, argile grise et wireframe. Livre le .blend éditable, les cartes et exports nécessaires, et le prefab, matériau, Terrain Layer ou kit requis par le type. Contrôle les objets réellement exportés. Joue les scénarios [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-27](../../../validation/scenarios.md#rg-27), [RG-39](../../../validation/scenarios.md#rg-39) applicables et le [benchmark](../../../unity/performance.md) à l’échelle de cet usage. Consigne les observations dans le [rapport](../../../../assets/validation-report.template.md) et renseigne le manifeste et le catalogue d’après les preuves.

En cas de fournisseur ou source insuffisante, consigne le champ précis à vérifier et produis le témoin ou le test isolé que les données autorisent. Limite la production à cette référence et aux composants explicitement nécessaires.
