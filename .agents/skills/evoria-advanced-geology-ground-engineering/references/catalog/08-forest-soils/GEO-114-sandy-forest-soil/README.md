---
id: GEO-114
category: 08-forest-soils
priority: P1
---

# GEO-114 — Sol sableux forestier

**EN** Sandy forest soil (alias de production). **Type** matériau/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains visibles et faible cohésion relative.
- **Usage** Substrat siliceux compatible.
- **Parent, composants ou comparateurs** GEO-102 et GEO-110 selon site, distinguer GEO-129.
- **Fiches liées** [GEO-102 Arène granitique graveleuse](../../07-gravel/GEO-102-gravelly-granitic-grus/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-129 Sable grossier](../../10-sediments/GEO-129-coarse-sand/README.md)

## Diagnostic et échelle

Sol à dominance sableuse dans le système de texture choisi, avec cohésion et drainage relatifs dépendant aussi de structure et compaction. Organique et racines possibles.

- **Échelle de production** Patch 1 × 1 m, classe texturale pédologique vérifiée sur terre fine. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher sable organo-minéral à réglet et analyse/triangle, photographier coupe et surface sèche ou humide.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer surface faiblement cohésive à grains et faibles traces, hauteurs discrètes et petits débris de litière hors matrice.
- **PBR, UV et bake** Normal granulaire fine, teinte du parent et masque d’organique. Moduler roughness humide de façon non uniforme selon profil.
- **Variantes** Sable grain visible en clairière et sable avec litière en bord, texture du site conservée.

## Implantation, états et rendu Unity

- **Placement** Substrat compatible, zones sans engorgement durable sauf conditions locales démontrées. Raccord vers O ou sentier arène.
- **Représentation et collisions** Terrain Layer et patch de macro. Collider terrain, pas de grain séparé. Contrôler mips et échelle.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier à proximité que sol garde structure et organique, sans ressembler à plage uniforme.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-26](../../../validation/scenarios.md#rg-26), [RG-37](../../../validation/scenarios.md#rg-37). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descripteurs de texture, structure, délimitations, pierres, racines et drainage. Vérifier droits des figures. [FAO — Guidelines for Soil Description](../../../sources.md#fao-soils)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Illustrations et profils pour comparer couleur, texture et épaisseur. Vérifier la licence de l’image choisie et sa provenance. [USDA NRCS — A Soil Profile](../../../sources.md#nrcs-horizon-photo)

Pour engager cette production, utiliser le [prompt de GEO-114](PROMPT.md).
