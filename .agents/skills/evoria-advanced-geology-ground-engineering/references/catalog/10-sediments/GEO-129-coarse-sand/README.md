---
id: GEO-129
category: 10-sediments
priority: P2
---

# GEO-129 — Sable grossier

**EN** Coarse sand (alias de production). **Type** dépôt/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains visibles, texture non uniforme.
- **Usage** Dépôt de rivière compatible.
- **Parent, composants ou comparateurs** Grains de provenance du bassin, notamment quartz GEO-051 si présent, usage GEO-099.
- **Fiches liées** [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md) · [GEO-099 Gravier mêlé au sable](../../07-gravel/GEO-099-sand-matrix-gravel/README.md)

## Diagnostic et échelle

Sable grossier selon la subdivision Wentworth. Rondeur, tri, teinte et composition dépendent du dépôt. Un banc local peut inclure plusieurs classes mesurées.

- **Échelle de production** Wentworth 0,5–<1 mm en diamètre nominal, coupon 0,8 × 0,8 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Macro sèche et humide à règle mm, vue de banc et détails des grains pour identifier phases quand possible.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer population calibrée d’arêtes et arrondis, baker hauteur en texture et ajouter grandes traces de dépôt si le témoin en montre.
- **PBR, UV et bake** Normal grain calibrée par mètres UV, roughness et capillarité représentées par états visuels. Retenir densité adaptée à la distance.
- **Variantes** Lot sec bien trié et sable mêlé de grains plus fins d’un secteur voisin sourcé.

## Implantation, états et rendu Unity

- **Placement** Déposer dans zones où les conditions du cours sont cohérentes. Accumulations et interstices selon relief, pas de sable partout en rive.
- **Représentation et collisions** Matériau/patch, collider de surface. Aucun mesh runtime par grain. Mesurer aliasing et mémoire des normals.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier taille sur macro et distinguer GEO-130 et GEO-114. Refuser grains occupant plusieurs cm.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-24](../../../validation/scenarios.md#rg-24), [RG-26](../../../validation/scenarios.md#rg-26), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Vue de banc sable-gravier, zone d’écoulement et dépôt. Droits fédéraux US usuels sous réserve du crédit local de la figure. [USGS Open-File Report 2018-1012 — Fig. 32](../../../sources.md#usgs-bars)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-129](PROMPT.md).
