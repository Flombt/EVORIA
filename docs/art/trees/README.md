# Bibliothèque botanique d’Evoria

Le [catalogue JSON](catalog.json) est le registre principal. Il classe les entrées par famille, genre, espèce et individu. Les chemins sont relatifs à la racine du dépôt et les dimensions sont en mètres. Les identifiants, catégories, stades, biomes et tags sont stables pour un futur navigateur Unity. Une entrée peut être créée à l’état `Planned` avant de disposer de fichiers ou de mesures.

Pour lancer une mission structurée, ouvrir le [catalogue de travail arbres V2](../../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/catalog-index.md), puis la fiche et le prompt de l’ID concerné. [Inventaire de disponibilité](../../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/migration/inventory.md) · [Audit V2 du chêne](../../validation/trees/TREE_OAK_HERO_01_V2_READONLY.md)

| Espèce | Fiche et mesures | Production |
|---|---|---|
| Mélèze d’Europe, *Larix decidua* | [Fiche botanique](TREE_LARCH_HERO_01.md) · [Revue Blender et HDRP](../../validation/trees/TREE_LARCH_HERO_01.md) | [Source, bake et prefab](../../validation/trees/TREE_LARCH_HERO_01.md#reproduction) |
| Châtaignier commun, *Castanea sativa* | [Fiche botanique](TREE_CHESTNUT_HERO_01.md) · [Revue et mesures](../../validation/trees/TREE_CHESTNUT_HERO_01.md) | [Source et export](../../validation/trees/TREE_CHESTNUT_HERO_01.md#reproduction) |
| Séquoia géant, *Sequoiadendron giganteum* | [Fiche botanique](TREE_GIANT_SEQUOIA_HERO_01.md) · [Revue Blender et HDRP](../../validation/trees/TREE_GIANT_SEQUOIA_HERO_01.md) | [Reproduction](../../validation/trees/TREE_GIANT_SEQUOIA_HERO_01.md#reproduction) |
| Hêtre commun, *Fagus sylvatica* | [Fiche botanique](TREE_BEECH_HERO_01.md) · [Revue Blender et HDRP](../../validation/trees/TREE_BEECH_HERO_01.md) | [Blender, FBX et Unity](BEECH_PIPELINE.md) |
| Chêne pédonculé, *Quercus robur* | [Fiche botanique](TREE_OAK_HERO_01.md) · [Revue Blender et HDRP](../../validation/trees/TREE_OAK_HERO_01.md) | [Blender, FBX et Unity](PIPELINE.md) |
| Saule blanc, *Salix alba* | [Fiche botanique](TREE_WHITE_WILLOW_HERO_01.md) · [Rapport d’intégration](../../validation/trees/TREE_WHITE_WILLOW_HERO_01.md) | [Blender, FBX et Unity](WILLOW_PIPELINE.md) |
| Merisier, *Prunus avium* | [Fiche botanique](TREE_WILD_CHERRY_HERO_01.md) · [Revue et mesures](../../validation/trees/TREE_WILD_CHERRY_HERO_01.md) | [Source, export et prefab](../../validation/trees/TREE_WILD_CHERRY_HERO_01.md#reproduction) |
| Olivier ancien, *Olea europaea* | [Fiche botanique](TREE_OLIVE_HERO_01.md) · [Revue Blender et HDRP](../../validation/trees/TREE_OLIVE_HERO_01.md) | [Source, export et prefab](../../validation/trees/TREE_OLIVE_HERO_01.md#reproduction) |

Ouvrir [TreeLaboratory](../../../Assets/_Project/Scenes/TreeLaboratory.unity) pour parcourir les stations de revue. Les nouvelles ressources suivent l’arborescence `Famille/Genre/epithet` sous `ArtSource/Trees` pour les sources et sous `Assets/_Project/Environment/Trees` pour Unity. Le premier chêne conserve ses chemins historiques. Les licences et les fichiers tiers se retrouvent dans le [registre des assets](../../ASSET_REGISTER.md).
