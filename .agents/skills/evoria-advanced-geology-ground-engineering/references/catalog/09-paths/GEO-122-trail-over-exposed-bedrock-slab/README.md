---
id: GEO-122
category: 09-paths
priority: P1
---

# GEO-122 — Sentier à dalle affleurante

**EN** Trail over exposed bedrock slab (alias de production). **Type** surface/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Roche mère visible sous surface mince.
- **Usage** Pente rocheuse.
- **Parent, composants ou comparateurs** Dalle GEO-140 et matière GEO-001, GEO-037 ou GEO-026 selon profil.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-140 Dalle de roche mère](../../11-outcrops/GEO-140-exposed-bedrock-slab/README.md)

## Diagnostic et échelle

La dalle correspond à un socle continu et recoupe le sol aminci localement. Joints et litage ou foliation proviennent du même massif.

- **Échelle de production** Coupon 3,2 × 1,9 m, dalle émergente cible 1,2 × 0,8 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher une dalle affleurante avec bord du sol, coupe de pente, plan des joints et mesure du chemin.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Installer terrain reconstruit autour de la dalle, moulurer les limites comme profondeur et non ruban. Relier la dalle au repère des structures voisines.
- **PBR, UV et bake** Matériau roche aux UV structurales, sol par blend de hauteur et masques de fissures. Détail méso de contrepente en géométrie.
- **Variantes** Dalle incisée par joint et arête latérale couverte de terre.

## Implantation, états et rendu Unity

- **Placement** Pente avec sol mince et socle compatible. Réserver litière aux niches et herbes aux poches de vraie terre.
- **Représentation et collisions** Mesh de dalle raccordée, collider unifié ou deux surfaces propres sans chevauchement utile. Test marche et stabilité LOD.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier dalle/terrain en rasant, passage entre proxies, normale de détail et structure qui continue hors chemin.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-14](../../../validation/scenarios.md#rg-14), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-36](../../../validation/scenarios.md#rg-36). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-122](PROMPT.md).
