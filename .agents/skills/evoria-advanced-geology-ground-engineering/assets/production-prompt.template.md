# Modèle de prompt de production par référence

Utilise $evoria-advanced-geology-ground-engineering pour l’ID et l’intitulé de la fiche. Lis son README et ses guides routés depuis le [catalogue](../references/catalog-index.md).

1. Décris la matière parent, le contexte et les dimensions étayées ou cibles. Réutilise les références et relève celles qui guident la forme et la matière.
2. Produis la représentation demandée en Blender, en détaillant la forme spécifique, sa variation réelle, la structure, les propriétés de surface et le contact. Décline les variantes utiles et calibre grain, UV et bake à l’échelle de l’usage.
3. Intègre dans le `.blend` les paramètres physiques, repères et contraintes de pose. Pour une intégration Unity demandée, assemble la représentation prévue et vérifie matériaux, collider et LOD utiles.
4. Rouvre la source sous le profil d’aperçu roches ou macro. Vérifie dimensions, silhouettes, matière et contacts à plusieurs angles. Corrige les défauts importants. Choisis les scénarios RG utiles au périmètre demandé.
5. Livre en `MODEL_ONLY` le `.blend` avec l’aperçu et les textures intégrées. En `FULL_PIPELINE`, livre les éléments explicitement demandés. Précise les contrôles exécutés et les limites utiles. [Standard Model First](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first)

Pour chaque fiche, remplacer les consignes générales par les cibles propres à l’asset, au parent, à la géométrie et au test.
