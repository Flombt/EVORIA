---
id: GEO-046
category: 03-metamorphic
priority: P3
---

# GEO-046 — Marbre

**EN** Marble (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Cristaux carbonatés imbriqués, veinage si présent.
- **Usage** Banc métamorphique carbonaté alternatif.
- **Parent, composants ou comparateurs** Carbonate métamorphisé, comparer GEO-019 et GEO-058.
- **Fiches liées** [GEO-019 Calcaire compact](../../02-sedimentary/GEO-019-compact-limestone/README.md) · [GEO-058 Calcite](../../04-minerals-veins/GEO-058-calcite/README.md)

## Diagnostic et échelle

Mosaïque recristallisée de calcite ou dolomite selon témoin. Des veines ou impuretés existent dans certaines variétés. Un calcaire commercial nommé marble peut rester sédimentaire.

- **Échelle de production** Témoin 0,25 × 0,18 × 0,12 m, grains cibles mm dans une variante saccharoïde. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Leeds 15 comme exemple impur. Comparer fraîche et altérée non polies à échelle égale, plus référence calcaire.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire mosaïque cristalline et éventuelle veine traversante structurale. Sculpter quelques grains détachés et des plans compacts.
- **PBR, UV et bake** Diélectrique, éclairage blanc contrôlé. Tester translucence superficielle si justifiée par épaisseur, garder une version opaque de référence.
- **Variantes** Frais saccharoïde, altéré mat, avec veine seulement si référence.

## Implantation, états et rendu Unity

- **Placement** Réserver au banc métamorphique carbonaté justifié, sans distribuer du marbre en éclats décoratifs dans tous les sols.
- **Représentation et collisions** Témoin et matériau. Bake la mosaïque, conserver fracture dominante et arêtes. Collision du bloc d’usage.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer quartzite et calcaire à neutralité de lumière et confirmer l’identité de la roche en plus du nom commercial.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Lames dont Leeds 14 Slate, 15 Impure marble, 16 Oolitic limestone. Réemploi à vérifier. Les teintes en lumière polarisée renseignent l’identification plutôt que l’albédo. [University of Leeds et Open University — Leeds collection](../../../sources.md#ou-leeds)
- Calcaire coquillier de carrière. Le nom commercial et la famille pétrographique diffèrent ici. Réemploi à vérifier. [Virtual Microscope — Limestone, Alwalton Marble](../../../sources.md#ou-shell)

Pour engager cette production, utiliser le [prompt de GEO-046](PROMPT.md).
