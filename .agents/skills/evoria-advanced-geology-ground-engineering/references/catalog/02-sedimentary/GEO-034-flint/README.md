---
id: GEO-034
category: 02-sedimentary
priority: P3
---

# GEO-034 — Silex

**EN** Flint (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Masse siliceuse fine, cassure conchoïdale et cortex possible.
- **Usage** Nodules ou fragments dans terrain compatible.
- **Parent, composants ou comparateurs** Silice microcristalline. Couplé à nodule GEO-062 et hôte GEO-024 si approprié.
- **Fiches liées** [GEO-024 Craie](../../02-sedimentary/GEO-024-chalk/README.md) · [GEO-062 Nodule de silex à cortex](../../04-minerals-veins/GEO-062-cortex-bearing-flint-nodule/README.md)

## Diagnostic et échelle

Un silex est une roche siliceuse à grain très fin, souvent nodulaire dans des carbonates. Cassure conchoïdale et cortex éventuel distinct. Le cœur peut rester translucide sur tranche mince selon spécimen.

- **Échelle de production** Témoin 0,15 × 0,10 × 0,07 m, cortex cible 1–8 mm si présent. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher silex déterminé en main avec cassure et surface du cortex, plus contexte crayeux pour la variante à nodule.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Tailler conques imbriquées à bords inégaux et garder un fragment dont la peau se poursuit au revers.
- **PBR, UV et bake** Séparer cire vitre du cœur et peau mate. Bake fines ondes de fracture, aucun metallic. L’optique fait l’objet d’un test de reflets non écrêtés.
- **Variantes** Éclat sombre à cortex résiduel, cœur gris et variantes de cassure après comparaison photo.

## Implantation, états et rendu Unity

- **Placement** Placer là où un niveau à silex ou un transport local est documenté. Nodule en place via GEO-062.
- **Représentation et collisions** Témoin de roche et matière, arête en mesh, LOD élimine seulement fines ondulations. Pas de collision dédiée aux éclats.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `conditional` · carbonate-karst = `preferred` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à l’obsidienne pour origine et réponse optique. Examiner le cortex en coupe et garder un éclairage doux.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Témoins localisés dont SW12 Basal polymict conglomerate, SW13 Layered microgabbro et un comparateur d’obsidienne. Consulter échelle et droits par objet. [Virtual Microscope, Open University — Carte des échantillons](../../../sources.md#ou-map)

Pour engager cette production, utiliser le [prompt de GEO-034](PROMPT.md).
