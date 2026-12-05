# TRL-072 — Tronçon forestier maître

**Assemblage candidat · P1**

Premier scénario de production lorsque ce modèle est demandé. Composer un sentier sinueux de sous-bois avec deux courbes douces, une légère montée et des épaules irrégulières. Réunir le tracé, la matière, les appuis et le couvert dans un corridor compact.

## Réemploi

[Sentier plat du registre](../../../../../../../ASSETS_3D_READY/Ground/sentier_plat.blend) · [Sentier courbe et en montée du registre](../../../../../../../ASSETS_3D_READY/Ground/sentier_courbe_montee.blend) · [Workflow SOIL V2](../../../../../evoria-advanced-soil-earth-engineering/references/blender-procedural-workflow.md) · [Sources SOIL du dépôt](../../../../../evoria-advanced-soil-earth-engineering/references/sources-and-reuse.md) · [Maître d’herbes du dépôt](../../../../../../../ASSETS_3D_READY/Grass/EVORIA_ADVANCED_GRASS_LIBRARY_MASTER_01.blend) · [Maître de prairie fleurie](../../../../../../../ASSETS_3D_READY/Grass/EVORIA_ADVANCED_WILDFLOWER_MEADOW_MASTER.blend) · [Intégration des racines et du terrain](../../../../../evoria-advanced-tree-ecosystem-engineering/references/terrain-root-integration.md) · [NAT-05-17](../../../../../evoria-forest-micro-details/references/catalog/NAT-05-17/README.md) · [TRL-001](../../01-layout/TRL-001/README.md) · [TRL-062](../TRL-062/README.md)

## Réglage et vérification

- **Paramètres.** Repères initiaux de 15 à 20 m de parcours et 0,70 à 1,20 m de largeur utile. Contrôler deux profils de surface proches, la courbe et le raccord droit–courbe, les ports, la hauteur, les masques et la densité des épaules.
- **Incompatibilités.** Forêt complète, dépendances lourdes importées sans tri, nouvelles espèces ou nouveaux grands assets, fusion du maître en un seul maillage. Une humidité visible exige un profil local plausible.
- **Coût.** Caler la terre, les clastes et le couvert sur un mètre représentatif. Mesurer l’aperçu et les pics lors des extensions, garder chaque collection isolable et les réglages de densité réversibles.
- **Contrôle.** Sol nu lisible à 5–20 cm, appuis cohérents à 50 cm, chemin crédible à hauteur humaine. Contrôler lumière rasante, taille du grain aux ports et continuité des épaules. Rouvrir la source avec géométrie, courbes, profils et masques éditables.

## Composition et fichier maître

- Prendre la terre brune de référence du système V2 et deux profils proches. Ajouter de rares pierres saillantes, la litière et les brindilles dans les zones de rétention. Varier l’humidité selon la pente et le profil disponibles. Employer des fleurs déjà produites et des plantes adaptées à la station. Si une source manque, ajuster la composition et consigner sa limite.
- Conserver des collections distinctes pour le terrain, la marche, le minéral, les racines et débris, la végétation et le studio. Garder sections, courbes, ports et masques modifiables localement. Les composants de base viennent des sources existantes. La surface de marche et l’adaptation locale du terrain relèvent du livrable demandé.
- Garder le test expérimental dans l’espace de travail Model First jusqu’à admission. Une fois la source vérifiée comme ressource réutilisable, utiliser `ASSETS_3D_READY/Ground/EVORIA_NATURAL_FOREST_TRAIL_TEST_01.blend`, catégorie Ground déjà utilisée par le registre. Livrer le `.blend` et ses seules dépendances indispensables. Qualifier les vues et performances réellement observées dans Blender.

[Soil Microstructure First et PBR](../../../soil/surface-and-materials.md) · [Bordures et usure](../../../ecology/edges-and-wear.md) · [Construction et aperçu Blender](../../../blender/assembly-and-preview.md) · [Contrat modulaire](../../../modular/assembly-contract.md) · [Contrôles de coût](../../../performance/production-gates.md) · [Admission](../../../validation/acceptance.md)

[Prompt de production](PROMPT.md) · [Catalogue TRL](../../../index.md#trl-072)
