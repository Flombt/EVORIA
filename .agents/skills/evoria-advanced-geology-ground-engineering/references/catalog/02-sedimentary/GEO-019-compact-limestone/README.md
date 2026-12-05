---
id: GEO-019
category: 02-sedimentary
priority: P3
---

# GEO-019 — Calcaire compact

**EN** Compact limestone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Masse fine claire, fractures, dissolution superficielle.
- **Usage** Socle carbonaté alternatif.
- **Parent, composants ou comparateurs** Socle à calcite dominante, comparer GEO-020 GEO-023 GEO-046.
- **Fiches liées** [GEO-020 Calcaire oolithique](../../02-sedimentary/GEO-020-oolitic-limestone/README.md) · [GEO-023 Dolomie](../../02-sedimentary/GEO-023-dolostone-dolomite-rock/README.md) · [GEO-046 Marbre](../../03-metamorphic/GEO-046-marble/README.md)

## Diagnostic et échelle

Calcaire dense à texture fine selon témoin, avec joints et corrosion superficielle possible. Matière fine distincte des mosaïques recristallisées du marbre.

- **Échelle de production** Témoin 0,24 × 0,16 × 0,12 m, cavités cibles 1–8 mm seulement en peau. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre un calcaire massif BGS et une macro mesurée de rainures de dissolution et de face fraîche.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire un volume simple débité par joints irréguliers. Sculpter les rainures sur faces exposées avec interruptions au joint.
- **PBR, UV et bake** Base gris crème diffuse, petite variation de porosité. Masquer dissolution séparément et conserver les normales entre épaulements.
- **Variantes** Cassure compacte et surface anciennement exposée à microcuvettes non uniformes.

## Implantation, états et rendu Unity

- **Placement** Socle carbonaté continu, relief de dissolution local si attesté. Vérifier l’eau sans dépôt déduit de la seule couleur.
- **Représentation et collisions** Matériau + témoin. Garder les rainures qui coupent le bord au LOD1, collider géré par le module hôte.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `alternate` · carbonate-karst = `preferred` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer craie et marbre à exposition égale, vérifier profils et aucune blancheur brûlée.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-019](PROMPT.md).
