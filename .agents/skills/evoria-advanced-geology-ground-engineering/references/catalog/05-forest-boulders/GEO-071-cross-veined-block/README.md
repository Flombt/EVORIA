---
id: GEO-071
category: 05-forest-boulders
priority: P2
---

# GEO-071 — Bloc à veine traversante

**EN** Cross-veined block (alias de production). **Type** mesh. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Continuité du filon sur plusieurs faces.
- **Usage** Socle à filons.
- **Parent, composants ou comparateurs** Hôte GEO-001, GEO-037 et veine GEO-059. GEO-060 seulement avec preuve.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-059 Veine de quartz](../../04-minerals-veins/GEO-059-quartz-vein/README.md) · [GEO-060 Veine de calcite](../../04-minerals-veins/GEO-060-calcite-vein/README.md)

## Diagnostic et échelle

L’ouverture minérale traverse le bloc depuis un massif veiné. L’apparence du ruban dépend de l’angle, du relief et de l’altération de l’hôte.

- **Échelle de production** Bloc 0,92 × 0,68 × 0,55 m, ruban 0,01–0,05 m cible. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer 3 faces d’un bloc, dont une face érodée et une tranche qui coupe la veine transversalement.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Appliquer GEO-059 à la forme avant sculpture des cassures et de la pose. Faire se rétrécir le ruban à son bord et conserver la profondeur du segment visible.
- **PBR, UV et bake** Rugosité distincte de l’hôte et du filon. Ajouter un ressaut différentiel seulement si le témoin le montre et maintenir UV/masque continu.
- **Variantes** Ruban diagonal pincé, branche partielle et portion relue sur une cassure fraîche.

## Implantation, états et rendu Unity

- **Placement** Placer au voisinage d’une unité à filons. Pour un bloc isolé transporté, déterminer orientation par appui et chaîne de provenance.
- **Représentation et collisions** Collider de bloc seulement. LOD fige la position de la veine et contrôle fin de son masque à distance.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier la traversée de deux arêtes et la relation volume–masque après baking. Refuser trait décoratif et halo.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Vues créditées de variétés et granite à quartz. Seuls les médias explicitement CC0 bénéficient de cette dédicace. Vérifier la notice individuelle. [Smithsonian NMNH — All Sorts of Quartz](../../../sources.md#smith-quartz)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-071](PROMPT.md).
