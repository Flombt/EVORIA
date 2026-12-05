---
id: GEO-059
category: 04-minerals-veins
priority: P1
---

# GEO-059 — Veine de quartz

**EN** Quartz vein (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Ruban minéral continu traversant hôte et cassures.
- **Usage** Blocs du socle siliceux.
- **Parent, composants ou comparateurs** Remplissage quartz GEO-051 dans GEO-001 GEO-002 ou GEO-037.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-002 Granite à gros grains](../../01-igneous/GEO-002-coarse-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md)

## Diagnostic et échelle

Remplissage minéral de discontinuité attestée. Épaisseur peut changer, arrêt ou branchement dépend de la géométrie. Un décalage n’est admis que s’il correspond à une rupture ou coupe claire.

- **Échelle de production** Hôte 0,50 × 0,36 × 0,29 m, épaisseur de corps 1–6 cm cible. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre une veine photographiée sur deux faces et tranche, en lien avec orientation du joint et échelle. Comparer quartz Smithsonian comme matière.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Partitionner par une courbe ou nappe de coupe volumique. Fracturer l’ensemble avec le même outil. Capturer masque d’hôte, largeur et extrémités.
- **PBR, UV et bake** Deux phases contrastées, bake de peau altérée et de l’interface en continuité. Normales cohérentes entre bords, aucun double maillage coplanaire.
- **Variantes** Pincement, branchement et veine recoupée avec décalage géométriquement cohérent.

## Implantation, états et rendu Unity

- **Placement** Maintenir raccord sur blocs d’un même faciès. Réutiliser dans GEO-071 et GEO-081 avec abrasion distincte.
- **Représentation et collisions** LOD conserve trace de bord et matériau jusque dans les mips. Collider unique de la forme hôte.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Tourner le bloc et faire une coupe. Écarter le ruban qui s’arrête sur la tranche voisine sans cause.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Données de minéralogie et références expérimentales. © Mineral Data Publishing. Citer et paraphraser. [Handbook of Mineralogy — Quartz](../../../sources.md#min-quartz)
- Vues créditées de variétés et granite à quartz. Seuls les médias explicitement CC0 bénéficient de cette dédicace. Vérifier la notice individuelle. [Smithsonian NMNH — All Sorts of Quartz](../../../sources.md#smith-quartz)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Photo d’un exemple de quartz continu dans des discontinuités côté rocher. Lire légende et crédits, utiliser comme référence de géométrie. [USGS Bulletin 1027-C — Figure 32](../../../sources.md#usgs-vein)

Pour engager cette production, utiliser le [prompt de GEO-059](PROMPT.md).
