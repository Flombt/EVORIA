---
id: GEO-013
category: 01-igneous
priority: P3
---

# GEO-013 — Dacite

**EN** Dacite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Texture volcanique fine à phénocristaux selon référence.
- **Usage** Biome volcanique alternatif.
- **Parent, composants ou comparateurs** Volcanite intermédiaire à felsique. Comparer GEO-012 et GEO-014.
- **Fiches liées** [GEO-012 Andésite](../../01-igneous/GEO-012-andesite/README.md) · [GEO-014 Rhyolite](../../01-igneous/GEO-014-rhyolite/README.md)

## Diagnostic et échelle

Matrice fine où plagioclase et quartz peuvent être visibles dans un faciès porphyrique documenté. La teneur en silice et la texture dépendent du faciès. Une fracture ne suit pas une grille de cristaux.

- **Échelle de production** Témoin 0,21 × 0,15 × 0,10 m, phénocristaux cibles 1–5 mm sur témoin porphyrique. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher inventaire BGS de dacite avec lame et hand sample, macro d’un phénocristal émoussé et patine extérieure.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer matrice continue et phénocristaux partiellement résorbés si observés. Découper accroc et fissure traversant sans aligner les cristaux par défaut.
- **PBR, UV et bake** Différencier feldspath et quartz sur une base fine. Isoler la bande altérée sans éclaircir toute la matrice. UV et bakes vérifier un grain coupé sur deux pans.
- **Variantes** Frais porphyrique, variant plus compact et plage patinée à la périphérie.

## Implantation, états et rendu Unity

- **Placement** Profil volcanique avec unité dacitisée identifiée et associations limitées au site choisi.
- **Représentation et collisions** Limiter le relief micronique au matériau. Maintenir le contraste de grandes phases au mip selon la photo quantitative.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `preferred` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser le granite miniature uniforme ou la classification fondée sur le rose. Vérifier même lumière que l’andésite.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-013](PROMPT.md).
