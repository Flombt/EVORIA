---
name: evoria-advanced-waterways-engineering
description: Concevoir, produire, inspecter ou raccorder les références aquatiques d’EVORIA dans Blender. Utiliser pour un ID WAT, une source, un ruisseau, une rivière, une cascade, un bassin, un lac, un milieu humide ou côtier, ainsi que leurs états, effets, interfaces et futurs raccords hydrologiques.
---

# Cours d’eau et hydrologie modulaire d’EVORIA

1. Confirmer la racine du jeu et le jalon. Pour un WAT ou un nom, ouvrir la fiche et le prompt via l’[index](references/index.md). Depuis la racine, `python -X utf8 .agents/skills/evoria-advanced-waterways-engineering/scripts/waterway_catalog.py show WAT-047` donne les chemins et le statut.
2. Appliquer le [standard WAT V2](references/production/physics-first.md). Fixer le phénomène à prouver, les coupes, les cotes, le débit lorsqu’il s’applique, les supports utiles et les limites. Partir de la géométrie et du mouvement du fluide et choisir une simulation locale, une approximation hydrodynamique ou une animation visuelle d’après les observables.
3. En production, livrer le `.blend` éditable et visible dans la vue 3D avec l’[aperçu Blender commun](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md). Pour un effet, un état, un profil ou une interface, animer le phénomène sur un hôte simple dans cette même source. Ajouter les seuls caches externes indispensables avec chemins relatifs. La [validation viewport](references/validation/viewport.md) porte sur plusieurs instants et angles. Une exécution de script seule ne vaut pas validation.
4. Appliquer le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, intégrer les champs modifiables, ports, sens, cotes et résultats utiles dans le `.blend`. En `FULL_PIPELINE`, limiter l’export et les essais aux opérations explicitement demandées. La [compatibilité HDRP](references/unity/hdrp-and-queries.md) prépare une mission d’intégration distincte. Pour une consultation ou un audit, travailler avec les preuves disponibles.

Pour le volet Blender, suivre la ligne **Cours d’eau, cascade, fluide** du [coordinateur professionnel](../evoria-blender-professional-toolkit/SKILL.md#selon-le-sujet). Choisir les méthodes publiques après le calage Physics First et les appliquer à la géométrie animée, aux interactions et à l’optique.

| Besoin | Ressource à charger |
| --- | --- |
| Fluide, pression, débit, seuils et choix de solveur | [Hydraulique et échelles](references/physics/open-channel-and-solvers.md) |
| Débit de réseau, précipitations, résurgences, réservoirs et marées | [Hydrologie](references/hydrology/network-and-states.md) |
| Cascade et interaction volumique | [Approche, lame, impact et reprise](references/modeling/waterfalls.md) |
| Source Blender, animation, cache et budget de prévisualisation | [Animation](references/animation/blender-and-runtime.md) |
| Reflets, absorption, caustiques et immersion | [Optique](references/optics/water-optics.md) |
| Ports, données intégrées, limites d’ajustement, catalogue fermé | [Contrat de connexion](references/modular/ports-and-profiles.md) · [Assemblage](references/modular/assembly.md) |
| Audit, problèmes connus, essais | [Viewport](references/validation/viewport.md) · [Scénarios](references/validation/scenarios.md) · [Audit V2](../../../docs/validation/WATERWAYS_PHYSICS_FIRST.md) |

Suivre le [standard commun des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md) pour les couches et l’éclairage. Les propriétés, lois et solveurs partagés relèvent des [fluides avancés](../evoria-advanced-fluid-engineering/SKILL.md). [Eau des paysages](../evoria-water-simulation/SKILL.md) couvre le placement et les réglages d’assets existants. Reprendre les données et supports de leurs [propriétaires](references/integration/ownership.md).
