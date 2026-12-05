---
id: GEO-064
category: 05-forest-boulders
priority: P1
---

# GEO-064 — Bloc subanguleux

**EN** Subangular block (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Faces de fracture conservées et coins émoussés.
- **Usage** Sous-bois et talus.
- **Parent, composants ou comparateurs** Même unité que GEO-063, comparer GEO-065.
- **Fiches liées** [GEO-063 Bloc anguleux isolé](../../05-forest-boulders/GEO-063-isolated-angular-block/README.md) · [GEO-065 Bloc subarrondi](../../05-forest-boulders/GEO-065-subrounded-block/README.md)

## Diagnostic et échelle

Les faces des ruptures restent lisibles. Un émoussé partiel traduit altération ou abrasion, sans fixer le mécanisme par la seule forme.

- **Échelle de production** Bloc 0,64 × 0,47 × 0,39 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher trois profils d’un bloc à coins émoussés et gros plan de transition pan frais–peau.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Partir d’une forme à pans séparés. Ajuster rayon d’adoucissement par orientation et exposition, garder au moins un éclat franc.
- **PBR, UV et bake** Mettre en contraste masque de peau et surface cassée. Retopo avec densité vers ruptures de courbure, bake aspérités.
- **Variantes** Émoussé sur un sommet, coin encore franc et variante à demi enfouie.

## Implantation, états et rendu Unity

- **Placement** Appui sur pan secondaire le long d’un talus. Répartir variantes par zones de chute et de dépôt, pas à l’espacement uniforme.
- **Représentation et collisions** LOD1 garde les ruptures entre pans, collision enveloppe partielle raccordée au sol.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer par silhouettes au GEO-063 et GEO-065, sans attribuer une durée d’usure. Contrôler appui en pente.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-064](PROMPT.md).
