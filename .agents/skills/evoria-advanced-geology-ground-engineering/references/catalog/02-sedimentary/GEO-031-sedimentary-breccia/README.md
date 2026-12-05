---
id: GEO-031
category: 02-sedimentary
priority: P3
---

# GEO-031 — Brèche sédimentaire

**EN** Sedimentary breccia (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Fragments anguleux cimentés, joints et cassures.
- **Usage** Dépôt consolidé documenté.
- **Parent, composants ou comparateurs** Clastes anguleux cimentés. Différencier GEO-030 et GEO-136.
- **Fiches liées** [GEO-030 Conglomérat à galets](../../02-sedimentary/GEO-030-pebble-conglomerate/README.md) · [GEO-136 Éboulis grossier](../../10-sediments/GEO-136-coarse-talus-scree/README.md)

## Diagnostic et échelle

Les fragments anguleux dominent la lecture. Une origine sédimentaire doit être renseignée car des brèches peuvent avoir d’autres origines. Matrice ou clastes porteurs selon témoin.

- **Échelle de production** Témoin 0,35 × 0,25 × 0,20 m avec fragments 10–70 mm comme cibles. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher une brèche sédimentaire nommée BGS et deux faces à l’échelle où la matrice s’intercale sans jour.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire éclats aux cassures préexistantes, varier face et taille, les sceller dans la matrice et recouper par une fracture plus récente.
- **PBR, UV et bake** Matière hôte et matériaux clastiques par masques distincts. Limiter contraste entre ciment et clastes aux données, bake coutures localisées.
- **Variantes** Clastes presque jointifs ou fragments séparés par des poches de matrice selon référence.

## Implantation, états et rendu Unity

- **Placement** Produire banc analogue ou témoin, pas du talus meuble. Imposer continuité de la matrice aux coutures du banc.
- **Représentation et collisions** Collider de volume consolidé. Retopo avec densité sur saillies et pointes entaillées, petits joints au bake.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier angles cassés non ronds et absence de rochers collés par-dessus la surface.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10), [RG-13](../../../validation/scenarios.md#rg-13). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-031](PROMPT.md).
