---
id: GEO-132
category: 10-sediments
priority: P2
---

# GEO-132 — Vase organique

**EN** Organic mud (alias de production). **Type** dépôt/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Sédiments fins et matière organique, sans noir artificiel.
- **Usage** Bassin lent ou marais.
- **Parent, composants ou comparateurs** Dépôt fin mêlé de matière organique, comparer GEO-131 et GEO-138.
- **Fiches liées** [GEO-131 Limon alluvial](../../10-sediments/GEO-131-alluvial-silt-deposit/README.md) · [GEO-138 Tourbe](../../10-sediments/GEO-138-peat/README.md)

## Diagnostic et échelle

Sédiments fins meubles avec matière organique variable, milieu lent ou protégé. La couleur sombre peut dépendre de l’état humide et ne prouve pas une tourbe.

- **Échelle de production** Patch 1,1 × 0,8 m, texture et fraction organique vérifiées, profondeur visible cible 1–8 cm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher bord exondé de bassin calme et coupe de vase au réglet, identifier types de restes organiques et teinte sèche séparée.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Faire une masse fine peu rugueuse entre microdébris. Créer bords irréguliers plus fermes et petites dépressions, ne pas simuler une dynamique non demandée.
- **PBR, UV et bake** Moduler mat vs film humide, masque des restes organiques, éviter noir pur et highlights artificiels. Eau optique externe.
- **Variantes** Vase saturée et bord en séchage partiel, état sombre et zone plus minérale.

## Implantation, états et rendu Unity

- **Placement** Bassin, marais analogue en hors courant fort. N’implanter qu’en secteur avec rétention et indices de dépôt documentés.
- **Représentation et collisions** Terrain Layer et patch souple visuel. Collider d’interface terrain, aucune géométrie mobile sans cas fluides.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier profondeur apparente et non ajoutée à la physique. Différencier vase, limon et tourbe en coupe.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-20](../../../validation/scenarios.md#rg-20), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-30](../../../validation/scenarios.md#rg-30). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Profils photographiés, dont Spodosols et Histosols. Approche USDA, aucune correspondance automatique avec la carte. Vérifier le crédit de chaque photo. [USDA NRCS — The Twelve Orders of Soil Taxonomy](../../../sources.md#nrcs-profiles)

Pour engager cette production, utiliser le [prompt de GEO-132](PROMPT.md).
