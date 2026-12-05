# Choisir les références utiles pour une mission arbres

Charge la [fiche et le prompt du taxon](catalog-index.md), puis les guides de l’intervention. Pour un alias ou un ID de variante, retrouver sa fiche avec `rtk proxy python scripts/tree_catalog.py show TREE_OAK_HERO_01` depuis la racine du skill.

| Intervention | Références |
|---|---|
| Référence, taxon, âge, observation, photogrammétrie | [Preuves botaniques](evidence/proof-selection.md), [atlas exploratoire](dendrology-species-atlas.md), [anatomie](tree-anatomy.md), [âge](tree-age-variations.md), [photogrammétrie](tree-photogrammetry.md) |
| Modèle existant, état réel, correction ou optimisation | [Inventaire](migration/inventory.md), [modes et composants](workflows/reuse-modes.md), [compatibilité](migration/reuse-and-compatibility.md), [audit](tree-quality-audit.md) |
| Tronc, écorce et appuis en vue rapprochée | [Standard de production](workflows/trunk-bark-standard.md), [références et retours de revue](evidence/trunk-bark-review.md), [matériaux](bark-materials.md), [éclairage avancé](../../evoria-advanced-lighting-engineering/SKILL.md) |
| Port, croissance, ramification, tronc et bois | [Morphologie](tree-morphology.md), [croissance](tree-growth.md), [architecture](branching-architecture.md), [tronc](trunk-generation.md), [bois](wood-anatomy.md) |
| Collet, pente, racines aériennes, contreforts et érosion | [Racines](root-system-fundamentals.md), [architectures](advanced-root-morphology.md), [racines visibles](exposed-roots.md), [contact terrain](terrain-root-integration.md) |
| Écorce, liège, cavité et bois exposé | [Supports et couches](bark-materials.md), [liège](cork-oak-rendering.md), [cavités](tree-cavities.md), [bois mort](tree-decay-deadwood.md), [blessures](tree-disease-damage.md) |
| Unités de feuillage, organes, forme, hiver | [Feuilles](leaves-microstructure.md), [aiguilles](needles-conifers.md), [canopée](tree-canopy.md), [organes](flowers-fruits-seeds.md), [phénologie](tree-seasonal-transitions.md) |
| Microhabitat et sockets | [Interfaces](tree-microhabitats.md), [mousses](moss-bryophytes.md), [lichens](lichens.md), [champignons](fungi-mushrooms.md), [épiphytes](epiphytes-climbing-plants.md), [nids](bird-nests.md), [insectes](beehives-insect-colonies.md), [faune](tree-wildlife.md) |
| Vent, neige, immersion, résine et contacts | [Vent](tree-wind-simulation.md), [météo](tree-weather-interactions.md), [neige](tree-snow-ice.md), [résine](resin-sap.md), [physique](tree-interaction-physics.md), [audio](tree-audio.md) |
| Fabriquer, contrôler les passes, exporter | [Pipeline V2](workflows/asset-pipeline.md), [Blender](blender-tree-pipeline.md), [SpeedTree si disponible](speedtree-integration.md), [HDRP](tree-hdrp-rendering.md), [shaders feuilles](leaf-shaders.md), [transmission](tree-lighting-transmission.md) |
| Génération, station alpine, placement déterministe | [Alpes et sélection](workflows/alpine-placement.md), [écologie](forest-ecology.md), [procédural](procedural-tree-generation.md), [contrats](workflows/data-contracts.md) |
| Studio, laboratoire, LOD, performance et remise | [Revue et handoff](workflows/review-handoff.md), [Tree Laboratory](tree-laboratory.md), [LOD](tree-lod-impostors.md), [instanciation](tree-gpu-instancing.md), [performance](tree-performance.md), [T01–T48](validation/scenarios.md) |

L’[ancien atlas](../assets/atlas/tree-species.json) reste une ressource d’identification et d’exploration. Pour une mission de production, le catalogue V2 et le [registre des modèles](../../../../docs/art/trees/README.md) indiquent les références et preuves de l’asset.
