---
id: GEO-033
category: 02-sedimentary
priority: P3
---

# GEO-033 — Argilite

**EN** Argillite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Roche fine consolidée, cassure et débit variables.
- **Usage** Affleurement sédimentaire compatible.
- **Parent, composants ou comparateurs** Roche argileuse consolidée. Comparer GEO-032 et GEO-043.
- **Fiches liées** [GEO-032 Siltite](../../02-sedimentary/GEO-032-siltstone/README.md) · [GEO-043 Schiste ardoisier](../../03-metamorphic/GEO-043-slate/README.md)

## Diagnostic et échelle

Une argilite peut être massive ou présenter un débit selon la fabrique. Documenter la convention retenue avec claystone/mudstone et distinguer litage du clivage tectonique ardoisier.

- **Échelle de production** Témoin 0,20 × 0,14 × 0,09 m, lamines de l’ordre du mm à vérifier. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher une argilite nommée avec coupe, orientation de lit et surfaces qui se débitent. Contraster avec une lame d’ardoise Leeds.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Conserver une masse fine. Disposer fractures de tailles progressives et faiblesses locales au lit si observées. Bonne lisibilité de l’émoussé sec.
- **PBR, UV et bake** Matériau mat à grain peu résolu, masque humidité lié à l’exposition et à la matière. Bake empreintes seulement si leur origine est sourcée.
- **Variantes** Témoin massif et variant à débit attesté, sans imposer de fissilité générale.

## Implantation, états et rendu Unity

- **Placement** Unité sédimentaire fine, cohésion de surface intégrée au relief. Accumulations d’argile meuble restent à part.
- **Représentation et collisions** Module continu ou témoin. Les fines du débit restent par patch, collider unique si accessible.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `conditional` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer au clivage traversant de GEO-043 et aux fissures de boue sèche GEO-133.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-30](../../../validation/scenarios.md#rg-30). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Lames dont Leeds 14 Slate, 15 Impure marble, 16 Oolitic limestone. Réemploi à vérifier. Les teintes en lumière polarisée renseignent l’identification plutôt que l’albédo. [University of Leeds et Open University — Leeds collection](../../../sources.md#ou-leeds)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-033](PROMPT.md).
