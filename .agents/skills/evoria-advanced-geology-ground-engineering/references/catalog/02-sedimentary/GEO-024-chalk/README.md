---
id: GEO-024
category: 02-sedimentary
priority: P3
---

# GEO-024 — Craie

**EN** Chalk (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Masse fine claire, cassures friables, salissures.
- **Usage** Terrain crayeux alternatif.
- **Parent, composants ou comparateurs** Carbonate tendre et fin. Nodule possible GEO-062.
- **Fiches liées** [GEO-062 Nodule de silex à cortex](../../04-minerals-veins/GEO-062-cortex-bearing-flint-nodule/README.md)

## Diagnostic et échelle

Craie à particules carbonatées fines, souvent biogènes à une échelle invisible en jeu. Cassures tendres et surfaces poudreuses possibles, cassure et pore à qualifier sur témoin.

- **Échelle de production** Témoin 0,20 × 0,14 × 0,10 m, petits éclats friables 3–20 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher banc de craie et nodule en place dans GeoScenic. Photographier face fraîche et zone salie avec réglet et charte claire.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter des cassures mates irrégulières et micro-écailles à l’angle, avec effritement local. Épargner des pans plus continus entre ruptures.
- **PBR, UV et bake** Base claire conservant du modelé. Normal subtile, dissocier dépôt poudreux et salissure de pied. Ajuster l’exposition studio sur la matière.
- **Variantes** Face fraîche, surface pluvio-altérée et section à contact silex si demandé.

## Implantation, états et rendu Unity

- **Placement** Réserver au paysage crayeux. Utiliser GEO-062 seulement dans le niveau porteur associé à la source.
- **Représentation et collisions** Matériau + échantillon, proxy collision uni si bloc d’usage. Vérifier la lisibilité proche en mips sans amplifier le relief.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `preferred` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser la blancheur écrêtée et les blocs à grain granitique. Comparer la pâte crayeuse au cortex et au cœur du silex.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-024](PROMPT.md).
