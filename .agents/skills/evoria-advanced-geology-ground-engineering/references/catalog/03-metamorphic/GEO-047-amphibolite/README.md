---
id: GEO-047
category: 03-metamorphic
priority: P3
---

# GEO-047 — Amphibolite

**EN** Amphibolite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Assemblage sombre à amphiboles et plagioclases, texture variable.
- **Usage** Lentilles métamorphiques compatibles.
- **Parent, composants ou comparateurs** Assemblage amphiboles et plagioclases, GEO-055.
- **Fiches liées** [GEO-055 Plagioclase](../../04-minerals-veins/GEO-055-plagioclase/README.md)

## Diagnostic et échelle

Roche métamorphique dominée par amphibole et plagioclase dans l’usage retenu, massive ou foliée selon spécimen. Les grains prismatiques foncés ne se déduisent pas d’une teinte noire.

- **Échelle de production** Témoin 0,24 × 0,16 × 0,11 m, lattes cibles 2–8 mm si visibles. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher amphibolite déterminée, comparer lame et cassure à la macro au réglet, en lumière diffuse et rasante.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Concevoir les prismes foncés et grains clairs dans une trame commune, orientée uniquement si témoin folié. Arrêter leur relief sur joint.
- **PBR, UV et bake** Variation de rugosité par phase et micro-normal des grains. Aucune métallisation des amphiboles.
- **Variantes** Massive et variante orientée si témoins disponibles.

## Implantation, états et rendu Unity

- **Placement** Réserver à lentille ou massif mafique métamorphisé. Relier texture à son contact si celui-ci est visible.
- **Représentation et collisions** LOD garde dominante sombre texturée via mip et rupture majeure. Témoin sans collider de jeu.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Contraster avec gabbro et basalte. Refuser points blancs uniformes sans géométrie de fabrique.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Échantillon et lame, phases et texture grenue. Réemploi des médias à vérifier. [Open University — S339 17 Gabbro](../../../sources.md#ou-gabbro)

Pour engager cette production, utiliser le [prompt de GEO-047](PROMPT.md).
