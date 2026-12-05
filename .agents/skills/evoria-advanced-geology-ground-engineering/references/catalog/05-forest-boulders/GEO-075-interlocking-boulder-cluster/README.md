---
id: GEO-075
category: 05-forest-boulders
priority: P1
---

# GEO-075 — Amas de blocs imbriqués

**EN** Interlocking boulder cluster (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Volumes indépendants avec points d'appui, vides réels.
- **Usage** Pente et ravin.
- **Parent, composants ou comparateurs** GEO-063/GEO-068, matrice GEO-135 et éboulis GEO-136.
- **Fiches liées** [GEO-063 Bloc anguleux isolé](../../05-forest-boulders/GEO-063-isolated-angular-block/README.md) · [GEO-068 Bloc allongé](../../05-forest-boulders/GEO-068-elongated-block/README.md) · [GEO-135 Dépôt colluvial](../../10-sediments/GEO-135-colluvial-deposit/README.md) · [GEO-136 Éboulis grossier](../../10-sediments/GEO-136-coarse-talus-scree/README.md)

## Diagnostic et échelle

Un groupe de blocs stable possède quelques appuis dominants, des vides et une base liée au dépôt. Les fragments voisins peuvent partager la lithologie et des axes de cassure.

- **Échelle de production** Emprise 2,8 × 2,2 m, blocs cibles 0,35–1,15 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Relever un amas depuis dessus et deux ensembles de contacts. Noter vides, taille relative et points d’appui en photo GeoScenic.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Composer pièces indépendantes en partant de trois appuis. Réserver cavités et réduire les intersections irréalistes via vérification Blender de recouvrement.
- **PBR, UV et bake** Se servir de matériaux parents partagés et masques de patine propres à l’exposition. Garder lumière réelle dans les vides.
- **Variantes** Amas ouvert en pied, groupes serrés au ravin et petit lot de raccord.

## Implantation, états et rendu Unity

- **Placement** En ravin ou au pied de la pente, densité suivant rupture source et pente. Sédiments et litière s’accumulent en poches, surface d’appui respectée.
- **Représentation et collisions** Cellule de culling par amas. Colliders pour volumes principaux ou enveloppe composite suivant accès, mesure set de scènes.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Inspecter dessous et vues obliques. Refuser fusion monolithique, rangement pyramidal, volumes pendus ou invisible collider de vide.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)

Pour engager cette production, utiliser le [prompt de GEO-075](PROMPT.md).
