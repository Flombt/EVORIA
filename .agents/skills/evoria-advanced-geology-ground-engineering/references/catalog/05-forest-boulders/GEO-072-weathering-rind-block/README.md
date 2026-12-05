---
id: GEO-072
category: 05-forest-boulders
priority: P2
---

# GEO-072 — Bloc à patine altérée

**EN** Weathering-rind block (alias de production). **Type** mesh. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Croûte et cœur différent sur face cassée.
- **Usage** Forêt humide.
- **Parent, composants ou comparateurs** GEO-001 et GEO-066 ou autre parent à cortex attesté.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-066 Bloc arrondi d'altération](../../05-forest-boulders/GEO-066-spheroidally-weathered-corestone/README.md)

## Diagnostic et échelle

La croûte ou patine peut modifier couleur, rugosité et friabilité autour d’un cœur moins altéré. La cause doit rester à vérifier si non documentée.

- **Échelle de production** Bloc 0,78 × 0,54 × 0,43 m, bord altéré cible mm–cm local. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer cassure récente et peau du même bloc au réglet. Isoler l’oxyde ou salissure lorsque le dossier de spécimen le permet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Définir profondeur variable de peau dans un champ distance et éroder localement. Casser tard pour exposer la tranche, retoucher les lambeaux de bord.
- **PBR, UV et bake** Matériau cœur/cortex lié à la tranche en 3D. Ne pas réutiliser l’état mouillé ou un masque de mousse pour figurer l’altération intrinsèque.
- **Variantes** Croûte peu épaisse, zones écailleuses et cœur ouvert sur une rupture récente.

## Implantation, états et rendu Unity

- **Placement** Les faces exposées portent l’altération observée. Le pied peut être sali et plus humide via masques séparés.
- **Représentation et collisions** LOD conserve les bords qui coupent l’éclat, bake microcroûte, collider proche du cœur stable.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Contrôler la présence de peau sur côtés et coupe. Refuser salissure uniforme ou sel blanc arbitraire.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-27](../../../validation/scenarios.md#rg-27). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-072](PROMPT.md).
