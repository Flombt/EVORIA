---
id: GEO-061
category: 04-minerals-veins
priority: P2
---

# GEO-061 — Concrétion ferrugineuse

**EN** Ferruginous concretion (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Nodule et cortex ocre/brun ; aspect non métallique.
- **Usage** Sol ou dépôt riche en fer documenté.
- **Parent, composants ou comparateurs** Sol, matrice ou dépôt ferrugineux documenté, à comparer GEO-027 GEO-112.
- **Fiches liées** [GEO-027 Grès ferrugineux](../../02-sedimentary/GEO-027-ferruginous-sandstone/README.md) · [GEO-112 Horizon B d'accumulation ou transformation](../../08-forest-soils/GEO-112-b-horizon-of-accumulation-or-alteration/README.md)

## Diagnostic et échelle

Concentration ferreuse ferruginisée dans matrice sédimentaire ou pédologique, selon contexte. Coupe peut montrer cortex, noyau et gradation. Aucun aspect métal requis.

- **Échelle de production** Nodule cible 0,065 × 0,045 × 0,038 m, cortex mm à relever. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher nodule in situ identifié et coupe, échelle mm. Utiliser guide NRCS pour distinguer concrétions, nodules et concentrations de sol.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Générer nodule irrégulier avec cortex aux épaisseurs variables et dérivés fragmentés. Trancher pour lire le cœur et sa relation à la matrice.
- **PBR, UV et bake** Opaque diélectrique pour oxydes choisis, zones ocres masquées, rugosité du cortex et du cœur séparées. Bake le relief faible.
- **Variantes** Nodule entier et coupe avec cortex discontinu, matrice environnante séparée.

## Implantation, états et rendu Unity

- **Placement** Conserver une occurrence localisée liée au profil ou dépôt riche en fer attesté, désaturer les teintes hors support documenté.
- **Représentation et collisions** À petite échelle, nodule en patch ou matériau. Variante section à géométrie visible, collision du terrain.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter globule brillant, profondeur uniformément ocre et identification chimique par albédo.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10), [RG-20](../../../validation/scenarios.md#rg-20). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-061](PROMPT.md).
