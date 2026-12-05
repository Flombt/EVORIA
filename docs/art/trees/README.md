# Bibliothèque botanique d’Evoria

Le [catalogue JSON](catalog.json) est le registre principal. Il classe les entrées par famille, genre, espèce et individu. Les chemins sont relatifs à la racine du dépôt et les dimensions sont en mètres. Les identifiants, catégories, stades, biomes et tags sont stables pour un futur navigateur Unity. Une entrée peut être créée à l’état `Planned` avant de disposer de fichiers ou de mesures.

Pour créer ou corriger un arbre, appliquer le [standard Model First](../ASSET_PRODUCTION_STANDARD.md#model-first). Ouvrir le [catalogue de travail arbres V2](../../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/catalog-index.md), puis la fiche et le prompt de l’ID concerné. [Inventaire de disponibilité](../../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/migration/inventory.md) · [Audit V2 du chêne](../../validation/trees/TREE_OAK_HERO_01_V2_READONLY.md)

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

Ouvrir [TreeLaboratory](../../../Assets/_Project/Scenes/TreeLaboratory.unity) pour parcourir les stations de revue. Les modèles prêts se trouvent dans [ASSETS_3D_READY/Trees](../../../ASSETS_3D_READY/Trees/), avec leurs identifiants dans le catalogue. L’arborescence `Famille/Genre/epithet` des ressources Unity reste sous `Assets/_Project/Environment/Trees`. Les licences et les fichiers tiers se retrouvent dans le [registre des assets](../../ASSET_REGISTER.md).

## Sources Blender et variantes

Chaque arbre a son fichier `.blend` autonome. Instancier la collection marquée comme asset pour réutiliser l’arbre. La scène `EVORIA_PREVIEW` contient les vues de contrôle et l’éclairage. Les trois conifères ajoutés restent candidats au placement dans les biomes alpins.

| Taxon | Source Blender | Variantes créées |
|---|---|---|
| Chêne pédonculé, *Quercus robur* | [TREE_OAK_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_OAK_HERO_01.blend) | — |
| Hêtre commun, *Fagus sylvatica* | [TREE_BEECH_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_BEECH_HERO_01.blend) | — |
| Bouleau verruqueux, *Betula pendula* | [Birch_Mission.blend](../../../ASSETS_3D_READY/Trees/Birch_Mission.blend) | — |
| Pin sylvestre, *Pinus sylvestris* | [TREE_SCOTS_PINE_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_SCOTS_PINE_HERO_01.blend) | — |
| Saule blanc, *Salix alba* | [TREE_WHITE_WILLOW_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_WHITE_WILLOW_HERO_01.blend) | — |
| Aulne glutineux, *Alnus glutinosa* | [TREE_BLACK_ALDER_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_BLACK_ALDER_HERO_01.blend) | — |
| Érable sycomore, *Acer pseudoplatanus* | [TREE_SYCAMORE_MAPLE_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_SYCAMORE_MAPLE_HERO_01.blend) | — |
| Châtaignier commun, *Castanea sativa* | [TREE_CHESTNUT_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_CHESTNUT_HERO_01.blend) | — |
| Chêne-liège, *Quercus suber* | [TREE_CORK_OAK_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_CORK_OAK_HERO_01.blend) | — |
| Olivier ancien, *Olea europaea* | [TREE_OLIVE_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_OLIVE_HERO_01.blend) | — |
| Sapin pectiné, *Abies alba* | [TREE_SILVER_FIR_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_SILVER_FIR_HERO_01.blend) | — |
| Mélèze d’Europe, *Larix decidua* | [TREE_LARCH_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_LARCH_HERO_01.blend) | — |
| Séquoia géant, *Sequoiadendron giganteum* | [TREE_GIANT_SEQUOIA_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_GIANT_SEQUOIA_HERO_01.blend) | — |
| Banian indien, *Ficus benghalensis* | [TREE_BANYAN_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_BANYAN_HERO_01.blend) | — |
| Palétuvier rouge, *Rhizophora mangle* | [TREE_RED_MANGROVE_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_RED_MANGROVE_HERO_01.blend) | — |
| Kapokier / fromager, *Ceiba pentandra* | [TREE_KAPOK_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_KAPOK_HERO_01.blend) | — |
| Baobab africain, *Adansonia digitata* | [TREE_BAOBAB_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_BAOBAB_HERO_01.blend) | — |
| Cerisier sauvage / merisier, *Prunus avium* | [TREE_WILD_CHERRY_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_WILD_CHERRY_HERO_01.blend) | — |
| Épicéa commun, *Picea abies* | [TREE_NORWAY_SPRUCE_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_NORWAY_SPRUCE_HERO_01.blend) | Peuplement étroit |
| Pin cembro / arolle, *Pinus cembra* | [TREE_SWISS_STONE_PINE_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_SWISS_STONE_PINE_HERO_01.blend) | Arolle exposé, cime en candélabre · Arolle de peuplement |
| Pin à crochets, *Pinus mugo subsp. uncinata* | [TREE_MOUNTAIN_PINE_HERO_01.blend](../../../ASSETS_3D_READY/Trees/TREE_MOUNTAIN_PINE_HERO_01.blend) | Pin à crochets de versant venté |

Les planches locales sont accompagnées de leurs crédits. [Hêtre](beech-references/README.md) · [Pin sylvestre](scots-pine-references/README.md) · [Registre des références](../../../.agents/skills/evoria-advanced-tree-ecosystem-engineering/references/evidence/curated-references.json)
