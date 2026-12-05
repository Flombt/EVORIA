---
id: GEO-051
category: 04-minerals-veins
priority: P1
---

# GEO-051 — Quartz laiteux

**EN** Milky quartz (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Masse blanchâtre, cassures vitreuses, opacité variable.
- **Usage** Fragments de filons et galets siliceux.
- **Parent, composants ou comparateurs** Quartz massif, composant GEO-059 et certains GEO-077.
- **Fiches liées** [GEO-059 Veine de quartz](../../04-minerals-veins/GEO-059-quartz-vein/README.md) · [GEO-077 Petit galet siliceux](../../06-river-stones/GEO-077-small-siliceous-pebble/README.md)

## Diagnostic et échelle

Quartz à aspect laiteux lié à la diffusion interne par inclusions et/ou microstructures du spécimen. Sans clivage net, cassures conchoïdales à irrégulières.

- **Échelle de production** Fragment 0,09 × 0,06 × 0,04 m, éclats cibles 2–15 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer galerie Smithsonian quartz et notice du quartz. Prendre macro de fracture et bord mince sur repère gradué.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire fragment massif à conques et éclats irréguliers. Réserver forme prismatique développée à un autre témoin sourcé.
- **PBR, UV et bake** Masques de zones troubles, bords satinés vitreux, valeur claire mesurée en neutre. Relief fin au bake, transmission limitée si observée.
- **Variantes** Opaque nuageux et localement plus translucide selon épaisseur.

## Implantation, états et rendu Unity

- **Placement** Associer au filon ou au fragment d’origine déclaré. L’angle de pose suit la forme et l’appui, pas l’orientation d’un cristal imaginé.
- **Représentation et collisions** Matériau parent et fragments proches. Pas de collision individuelle pour petits éclats. LOD conserve contours à conques.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser blanc écrêté et émissif. Comparer à GEO-052 à épaisseur et exposition égales.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-11](../../../validation/scenarios.md#rg-11). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Vues créditées de variétés et granite à quartz. Seuls les médias explicitement CC0 bénéficient de cette dédicace. Vérifier la notice individuelle. [Smithsonian NMNH — All Sorts of Quartz](../../../sources.md#smith-quartz)
- Données de minéralogie et références expérimentales. © Mineral Data Publishing. Citer et paraphraser. [Handbook of Mineralogy — Quartz](../../../sources.md#min-quartz)

Pour engager cette production, utiliser le [prompt de GEO-051](PROMPT.md).
