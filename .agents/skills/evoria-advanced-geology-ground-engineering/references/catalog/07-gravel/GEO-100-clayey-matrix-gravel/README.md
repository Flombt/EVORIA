---
id: GEO-100
category: 07-gravel
priority: P2
---

# GEO-100 — Gravier à fines argileuses

**EN** Clayey-matrix gravel (alias de production). **Type** granulat/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Matrice cohésive et grains saillants.
- **Usage** Chemin humide si sol adapté.
- **Parent, composants ou comparateurs** GEO-116 et GEO-092/GEO-094, contraste GEO-099.
- **Fiches liées** [GEO-092 Gravillon fin 4–8 mm](../../07-gravel/GEO-092-fine-gravel-4-8-mm/README.md) · [GEO-094 Gravier grossier 16–32 mm](../../07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md) · [GEO-099 Gravier mêlé au sable](../../07-gravel/GEO-099-sand-matrix-gravel/README.md) · [GEO-116 Sol argileux forestier](../../08-forest-soils/GEO-116-clayey-forest-soil/README.md)

## Diagnostic et échelle

Une matrice à fines argileuses peut consolider l’apparence de clastes saillants. La teneur d’argile se mesure, aucune déduction par brillance.

- **Échelle de production** Patch 0,90 × 0,70 m, b 5–30 mm cibles, texture de matrice à vérifier. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher coupe d’un chemin humide avec matrice analysée, repère de grain et comparaison sec/humide.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire base cohésive et grains qui la percent. Sculpter petites arêtes de matrice autour d’agrégats, éviter des sillons partout.
- **PBR, UV et bake** Masque de lissage humide de matrice seulement, contraste de stone parent. Profondeurs modérées comme cibles. Craquelures seulement au séchage attesté.
- **Variantes** Cohésif friable en sec, compact humide et quelques grains à surface libre.

## Implantation, états et rendu Unity

- **Placement** Terrain compatible et bas-fonds limités. Eau en circulation séparée, gérer transition vers terre et gravier.
- **Représentation et collisions** Terrain collision, patch de détail, tag boue ou gravier selon contact. Test d’humidité et densité en Player futurs.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer GEO-099 et GEO-116. Refuser visibilité de boue spéculaire uniforme et clastes collés.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26), [RG-30](../../../validation/scenarios.md#rg-30), [RG-37](../../../validation/scenarios.md#rg-37). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Descripteurs de texture, structure, délimitations, pierres, racines et drainage. Vérifier droits des figures. [FAO — Guidelines for Soil Description](../../../sources.md#fao-soils)

Pour engager cette production, utiliser le [prompt de GEO-100](PROMPT.md).
