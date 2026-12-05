---
id: GEO-014
category: 01-igneous
priority: P3
---

# GEO-014 — Rhyolite

**EN** Rhyolite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Matrice claire ou rosée ; structures fluidales possibles.
- **Usage** Biome volcanique alternatif.
- **Parent, composants ou comparateurs** Volcanite felsique. Comparer GEO-013 et verre GEO-016.
- **Fiches liées** [GEO-013 Dacite](../../01-igneous/GEO-013-dacite/README.md) · [GEO-016 Obsidienne](../../01-igneous/GEO-016-obsidian/README.md)

## Diagnostic et échelle

Texture fine à vitreuse, avec phénocristaux éventuels de quartz ou feldspath. Dans un échantillon fluidal, les bandes enregistrent un flux de lave, avec courbures et fusions locales.

- **Échelle de production** Témoin 0,25 × 0,17 × 0,12 m, bandes submillimétriques à quelques mm pour la variante fluidale. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Rechercher face coupée, cassure et photo de rhyolite fluidale nommée. Comparer les limites des bandes au référentiel BGS, avec un réglet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Courber des surfaces de flux dans le volume. Tronquer par la fracture et laisser des bandes disparaître vers les domaines non rubanés.
- **PBR, UV et bake** Calculer couleur et micro-normal des bandes par même espace 3D. Patch de texture orienté selon le flux, étalement contrôlé en bout de pli.
- **Variantes** Rhyolite massive, fluidale localisée et éclat montrant la continuité du motif.

## Implantation, états et rendu Unity

- **Placement** Employer dans contexte volcanique felsique. Les orientations sont choisies par faciès s’il est en place, et libérées si claste isolé.
- **Représentation et collisions** Matériau orienté et témoin. LOD maintient les plis proches du contour, sans animer un matériau de roche solide.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `preferred` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser des lignes uniformes horizontales ou l’assimilation au rubanement du gneiss. Observer le nœud de flexion au profil.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-07](../../../validation/scenarios.md#rg-07). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-014](PROMPT.md).
