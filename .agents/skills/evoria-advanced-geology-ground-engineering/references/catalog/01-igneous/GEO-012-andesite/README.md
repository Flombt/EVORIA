---
id: GEO-012
category: 01-igneous
priority: P3
---

# GEO-012 — Andésite

**EN** Andesite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Matrice grisâtre et éventuels phénocristaux.
- **Usage** Biome volcanique alternatif.
- **Parent, composants ou comparateurs** Volcanite intermédiaire. Comparer GEO-010 et GEO-013.
- **Fiches liées** [GEO-010 Basalte compact](../../01-igneous/GEO-010-compact-basalt/README.md) · [GEO-013 Dacite](../../01-igneous/GEO-013-dacite/README.md)

## Diagnostic et échelle

La matrice fine peut accueillir des plagioclases ou des phases mafiques selon l’échantillon. Certaines andésites sont porphyriques. La position dans la série volcanique exige des données pétrographiques ou chimiques.

- **Échelle de production** Témoin 0,20 × 0,15 × 0,10 m, phénocristaux cibles 1–4 mm si présents. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Observer P1 Andesite, compléter avec une cassure en main et une patine gris brun légendées.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire une matrice serrée puis incruster peu de cristaux primaires avec contours partiels. Réserver les lamines ou vacuoles aux échantillons qui en portent.
- **PBR, UV et bake** Masquer phénocristaux discrets dans l’espace objet, normal fine, patine de bord plus mate. Bake sur une cible qui conserve un éclat tranchant près de l’œil.
- **Variantes** Variante porphyrique à phénocristaux visibles et surface plus uniformément fine d’un second témoin.

## Implantation, états et rendu Unity

- **Placement** Couverture volcanique choisie ou clastes dérivés de celle-ci. Éviter de substituer la teinte grise à l’origine du bloc.
- **Représentation et collisions** Matériau parent opaque, peu de slots, planches comparées avec l’échantillon de dacite.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `preferred` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser de reconnaître andésite à la teinte seule. Examiner espacement, taille et morphologie des phénocristaux.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Lame documentée pour la fabrique. Compléter la couleur naturelle avec une photo calibrée. Réemploi à vérifier. [Plymouth University et Open University — P1 Andesite](../../../sources.md#ou-andesite)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-012](PROMPT.md).
