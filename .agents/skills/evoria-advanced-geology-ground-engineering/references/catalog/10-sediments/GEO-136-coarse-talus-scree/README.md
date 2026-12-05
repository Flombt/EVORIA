---
id: GEO-136
category: 10-sediments
priority: P1
---

# GEO-136 — Éboulis grossier

**EN** Coarse talus scree (alias de production). **Type** dépôt/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Fragments anguleux et vides irréguliers.
- **Usage** Ravin et pente du sommet.
- **Parent, composants ou comparateurs** Débit GEO-139, GEO-141 et blocs GEO-063/GEO-075.
- **Fiches liées** [GEO-063 Bloc anguleux isolé](../../05-forest-boulders/GEO-063-isolated-angular-block/README.md) · [GEO-075 Amas de blocs imbriqués](../../05-forest-boulders/GEO-075-interlocking-boulder-cluster/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [GEO-141 Paroi de ravin](../../11-outcrops/GEO-141-ravine-wall-kit/README.md)

## Diagnostic et échelle

Éboulis grossier à fragments anguleux et vides liés aux points d’appui. Pente et tailles varient. Ne pas transformer le dépôt en amas de sphères.

- **Échelle de production** Module 3,0 × 2,2 m, clastes b cibles 0,12–0,70 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher un éboulis au pied du même mur, macro d’appuis avec réglet et photo d’organisation en versant.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Assembler lots de solides issus de la même fracture, ancrer quelques gros et combler localement de plus petits. Préparer pièces terminales de pente.
- **PBR, UV et bake** PBR parent, patine et fines rares conditionnées au site. Garder vraies ombres dans les interstices, LOD simplifie cavités invisibles.
- **Variantes** Langue étroite, zone plus ouverte et lisière à fines du pied.

## Implantation, états et rendu Unity

- **Placement** Sous la zone de chute et hors trajectoire accessible si obstacles trop sévères. Ajuster densité et tri selon topo testée.
- **Représentation et collisions** Secteurs pour culling, colliders des masses seulement ou exclusion navigable à régler via terrain. Mesurer draw/ombre.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter empilement sans appui et zone de marche bloquée par colliders invisibles. Comparer pente de l’éboulis à la source.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-35](../../../validation/scenarios.md#rg-35), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)
- Coupes et photos de pied de versant boisé, provenance et barres d’échelle par figure. Ne pas assimiler toute colluvion à un glissement. [USGS Bulletin 2059-B — Landslides in Colluvium](../../../sources.md#usgs-slope-photo)

Pour engager cette production, utiliser le [prompt de GEO-136](PROMPT.md).
