---
name: evoria-advanced-tree-ecosystem-engineering
description: >-
  Concevoir, générer et valider des arbres identifiables et leurs microhabitats dans Evoria. Utiliser pour l’anatomie, les racines, l’écorce, le feuillage, le vent et les saisons, ou pour le rendu et l’optimisation des arbres sous Blender et Unity 6 HDRP.
---

# Arbres et écosystèmes forestiers

Utilise [Végétation des paysages](../evoria-vegetation-engineering/SKILL.md) pour composer les strates, répartir la végétation et régler un peuplement. Ouvre ce guide pour produire une essence ou un arbre remarquable, résoudre une particularité anatomique, assembler ses microhabitats ou qualifier son rendu et ses variantes.

## Concevoir avant de produire

1. Lis le [jalon actif](../../../docs/ROADMAP.md). Identifie l’espèce, la station, le stade de développement et les distances d’observation. Pour chaque trait discriminant, note source, habitat et échelle. Les choix artistiques et les traits à confirmer restent explicites. [Atlas et profils](references/dendrology-species-atlas.md)
2. Bloque silhouette, couronne, axes, collet et racines. Observe un tour du sujet et ses coupes dans le terrain. Donne du volume aux grosses racines exposées et réserve la géométrie souterraine aux coupes, berges ou déracinements qui la révèlent. [Morphologie](references/tree-morphology.md) · [Racines et terrain](references/terrain-root-integration.md)
3. Calibre écorce, feuillage et transmission sous le même éclairage. Produis les variantes et LOD qui conservent l’identité. Fais hériter les rameaux du vent des axes porteurs, avec des phases propres aux individus. Vérifie la cohérence des passes, la densité à l’écran et les budgets dans le Player. [HDRP](references/tree-hdrp-rendering.md) · [Vent](references/tree-wind-simulation.md) · [LOD](references/tree-lod-impostors.md)
4. Associe les organismes aux supports et conditions du biome. Le terrain fournit les surfaces, la météo fournit le vent et les précipitations, les fluides fournissent leurs niveaux et stocks, la faune gère les organismes mobiles. L’arbre publie géométrie, attaches et réponses aux états reçus. [Microhabitats](references/tree-microhabitats.md) · [Contrats de génération](references/procedural-tree-generation.md)
5. Compare au moins une silhouette, un contact au sol et une vue en mouvement. Inspecte séparément identité botanique, matériaux et passes, puis les mesures au pic d’un peuplement dense. Consigne les preuves réelles et les cas encore à observer. [Audit](references/tree-quality-audit.md) · [Tree Laboratory](references/tree-laboratory.md)

Pour la bibliothèque initiale, propose le chêne adulte et son individu vétéran, un bouleau, un pin, un saule de berge, un chêne-liège et un olivier ancien. Vérifie leur adéquation à la carte avant le placement. Priorise silhouette et racines, puis écorce et feuilles, lumière, vent, LOD et microhabitats. Développe les extensions écologiques au rythme des biomes demandés.

## Choisir les références utiles

| Intervention | Références |
|---|---|
| Identifier l’essence, les tissus ou le stade | [Atlas](references/dendrology-species-atlas.md), [anatomie](references/tree-anatomy.md), [port](references/tree-morphology.md), [croissance](references/tree-growth.md), [âge](references/tree-age-variations.md) |
| Définir les axes ligneux | [Tronc](references/trunk-generation.md), [branches](references/branching-architecture.md), [bois](references/wood-anatomy.md) |
| Concevoir un enracinement | [Fondements](references/root-system-fundamentals.md), [architectures avancées](references/advanced-root-morphology.md), [racines apparentes](references/exposed-roots.md), [terrain et ancrage](references/terrain-root-integration.md) |
| Créer les surfaces ligneuses | [Écorces et couches](references/bark-materials.md), [chêne-liège](references/cork-oak-rendering.md), [bois mort](references/tree-decay-deadwood.md), [blessures et états](references/tree-disease-damage.md) |
| Construire feuillage, couronne et organes saisonniers | [Morphologie des feuilles](references/leaves-microstructure.md), [shaders](references/leaf-shaders.md), [conifères](references/needles-conifers.md), [fleurs et fruits](references/flowers-fruits-seeds.md), [canopée](references/tree-canopy.md), [saisons](references/tree-seasonal-transitions.md) |
| Peupler les supports et la litière | [Mousses](references/moss-bryophytes.md), [lichens](references/lichens.md), [champignons](references/fungi-mushrooms.md), [épiphytes et grimpantes](references/epiphytes-climbing-plants.md), [microhabitats](references/tree-microhabitats.md) |
| Rendre les structures utilisées par la faune | [Abeilles et autres colonies](references/beehives-insect-colonies.md), [nids d’oiseaux](references/bird-nests.md), [cavités](references/tree-cavities.md), [faune, insectes et toiles](references/tree-wildlife.md) |
| Relier l’arbre à l’environnement et au joueur | [Résine et sève](references/resin-sap.md), [pluie et sécheresse](references/tree-weather-interactions.md), [neige et glace](references/tree-snow-ice.md), [vent](references/tree-wind-simulation.md), [collisions et flexion](references/tree-interaction-physics.md), [sons](references/tree-audio.md) |
| Générer un individu, exporter un asset ou peupler une station | [Architecture des données](references/procedural-tree-generation.md), [Blender](references/blender-tree-pipeline.md), [SpeedTree](references/speedtree-integration.md), [photogrammétrie](references/tree-photogrammetry.md), [écologie forestière](references/forest-ecology.md) |
| Intégrer et mesurer le rendu | [Rendu HDRP](references/tree-hdrp-rendering.md), [transmission et lumière](references/tree-lighting-transmission.md), [instanciation](references/tree-gpu-instancing.md), [LOD et imposteurs](references/tree-lod-impostors.md), [performance](references/tree-performance.md) |
| Contrôler un signe botanique, un asset ou une forêt | [Audit botanique et graphique](references/tree-quality-audit.md), [Tree Studio et Tree Laboratory](references/tree-laboratory.md) |

L’[atlas JSON](assets/atlas/tree-species.json) fournit les fiches initiales et les taxons candidats. Le [validateur](scripts/validate_tree_atlas.py) contrôle l’échange hors Unity. La [fiche de conception](assets/templates/tree-design-review.md), le [rapport d’audit](assets/templates/tree-audit-report.md) et l’[exemple HLSL de flexion](assets/examples/TreeWindSegment.hlsl) servent aux essais ciblés.
