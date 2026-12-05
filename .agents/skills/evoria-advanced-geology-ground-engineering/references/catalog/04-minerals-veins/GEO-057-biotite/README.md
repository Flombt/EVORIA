---
id: GEO-057
category: 04-minerals-veins
priority: P2
---

# GEO-057 — Biotite

**EN** Biotite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Paillettes sombres et feuilletées.
- **Usage** Granite, gneiss ou micaschiste compatible.
- **Parent, composants ou comparateurs** Mica sombre de GEO-001 GEO-037 GEO-041 selon spécimen.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-041 Micaschiste](../../03-metamorphic/GEO-041-mica-schist/README.md)

## Diagnostic et échelle

Micas sombres à clivage basal net. Des contours pseudohexagonaux peuvent se voir sur certains cristaux, sans devenir systématiques. Les reflets restent dépendants de l’angle.

- **Échelle de production** Paillettes cibles 0,7–6 mm dans hôte, 0,05 m en macro. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Vérifier fiche biotite et phase sombre de S339 16 ou quartz Smithsonian. Photographier tranche feuilletée et face en lumière rasante.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Former plaquettes sombres sectionnées obliquement, certaines s’écaillent au bord. Distribuer en groupes cohérents avec l’hôte.
- **PBR, UV et bake** Reflets brefs et mats contrôlés à échelle réelle. Pas de metallic ni de noir bouché. Bake nervures au lieu de coques superposées.
- **Variantes** Paillettes compactes, petite zone liée à la foliation et cassure à faces mates.

## Implantation, états et rendu Unity

- **Placement** Insérer comme composant, orienter avec la foliation si hôte gneissique. Choisir variante altérée selon témoin.
- **Représentation et collisions** Matériau hôte à masque et approximation stable au mip. Aucun composant runtime autonome.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer muscovite et biotite au même angle. Refuser la répétition de ronds noirs sur tous les grains.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Morphologie et clivage. © Mineral Data Publishing. [Handbook of Mineralogy — Biotite](../../../sources.md#min-biotite)
- Échantillon et lame de la collection OU. Lire l’échelle de l’outil et le crédit de la fiche. Réemploi des médias à vérifier. [Open University — S339 16 Granite](../../../sources.md#ou-granite)
- Vues créditées de variétés et granite à quartz. Seuls les médias explicitement CC0 bénéficient de cette dédicace. Vérifier la notice individuelle. [Smithsonian NMNH — All Sorts of Quartz](../../../sources.md#smith-quartz)

Pour engager cette production, utiliser le [prompt de GEO-057](PROMPT.md).
