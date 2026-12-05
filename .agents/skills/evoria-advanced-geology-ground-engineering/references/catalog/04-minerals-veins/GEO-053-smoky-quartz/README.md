---
id: GEO-053
category: 04-minerals-veins
priority: P2
---

# GEO-053 — Quartz fumé

**EN** Smoky quartz (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Teinte brune à grise, transparence variable.
- **Usage** Filon compatible, rare.
- **Parent, composants ou comparateurs** Quartz GEO-052, filon ou cavité granitique GEO-059.
- **Fiches liées** [GEO-052 Quartz translucide](../../04-minerals-veins/GEO-052-translucent-quartz/README.md) · [GEO-059 Veine de quartz](../../04-minerals-veins/GEO-059-quartz-vein/README.md)

## Diagnostic et échelle

La variété est teintée du gris au brun sur les témoins. Terminaisons cristallines parfois visibles si espace de croissance. Fracture du fragment distincte d’une face de croissance.

- **Échelle de production** Fragment 0,08 × 0,055 × 0,045 m, limites de couleur à relever sur témoin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Choisir quartz fumé légendé parmi les quartz Smithsonian et relever densité et zones de coloration à épaisseurs comparées.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire un fragment cassé avec bord mince, bases incomplètes et une face prismatique seulement si le témoin la justifie.
- **PBR, UV et bake** Assombrissement dépendant de l’épaisseur et petites zones internes. Gérer la roughness par type de surface. Aucun effet métallique.
- **Variantes** Brun léger et gris plus dense à partir de spécimens distincts.

## Implantation, états et rendu Unity

- **Placement** Occurence rare, scénario de filon compatible validé par le profil de site. Garder état sec de référence.
- **Représentation et collisions** Mesh témoin avec repli opaque si transmission coûteuse. Collision d’un éventuel hôte uniquement.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser noir opaque uniforme ou saturation ambre vive. Comparer épaisseurs et texture à GEO-052.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-08](../../../validation/scenarios.md#rg-08), [RG-33](../../../validation/scenarios.md#rg-33). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Vues créditées de variétés et granite à quartz. Seuls les médias explicitement CC0 bénéficient de cette dédicace. Vérifier la notice individuelle. [Smithsonian NMNH — All Sorts of Quartz](../../../sources.md#smith-quartz)
- Données de minéralogie et références expérimentales. © Mineral Data Publishing. Citer et paraphraser. [Handbook of Mineralogy — Quartz](../../../sources.md#min-quartz)

Pour engager cette production, utiliser le [prompt de GEO-053](PROMPT.md).
