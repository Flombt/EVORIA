---
id: GEO-026
category: 02-sedimentary
priority: P3
---

# GEO-026 — Grès quartzique

**EN** Quartz sandstone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains cimentés, stratification si présente.
- **Usage** Massif gréseux, chemins compatibles.
- **Parent, composants ou comparateurs** Sédiment consolidé riche en grains quartz, comparer GEO-045 et GEO-129.
- **Fiches liées** [GEO-045 Quartzite](../../03-metamorphic/GEO-045-quartzite/README.md) · [GEO-129 Sable grossier](../../10-sediments/GEO-129-coarse-sand/README.md)

## Diagnostic et échelle

Grains quartz distincts liés par ciment. Pores intergranulaires et lits selon témoin. La cassure peut contourner ou couper les grains selon cohésion et ciment.

- **Échelle de production** Témoin 0,24 × 0,16 × 0,11 m, grains cibles 0,25–0,75 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** SW7 et SW8 donnent des comparateurs de texture. Retenir un témoin quartzique déterminé, macro calibrée du ciment et du grain de cassure.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter pans de rupture en couches de résistance différente seulement si source. Générer une population de grains 3D qui se termine dans le ciment.
- **PBR, UV et bake** Bake micro-normal à l’échelle réelle. Masques grain et ciment séparés. Orienter UV de litage et vérifier la pente d’éclairement.
- **Variantes** Grès massif et surface à lits accessibles selon témoin, même taille de grain mesurée.

## Implantation, états et rendu Unity

- **Placement** Socle gréseux, granulats et sables locaux dérivés. Garder mêmes bandes sur interfaces des modules.
- **Représentation et collisions** Matériau parent + témoin. Éliminer micro-grains géométriques du LOD1 avec conservation du profil de lit.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `preferred` · carbonate-karst = `alternate` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer grains cimentés au sable meuble et au quartzite recristallisé. Refuser les pixels billes agrandis.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-11](../../../validation/scenarios.md#rg-11). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Échantillon de la collection Saltwells avec lame. Réemploi à vérifier. [Virtual Microscope — SW7 Bedded sandstone](../../../sources.md#ou-sandstone)
- Témoin de tri de grains dans un grès. Réemploi à vérifier. [Virtual Microscope — SW8 Well-sorted sandstone](../../../sources.md#ou-sorted)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)

Pour engager cette production, utiliser le [prompt de GEO-026](PROMPT.md).
