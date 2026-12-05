---
id: GEO-060
category: 04-minerals-veins
priority: P2
---

# GEO-060 — Veine de calcite

**EN** Calcite vein (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Remplissage clair de fissure ; ne pas confondre avec quartz.
- **Usage** Socle compatible.
- **Parent, composants ou comparateurs** GEO-058, hôte carbonaté GEO-019 ou autre hôte documenté.
- **Fiches liées** [GEO-019 Calcaire compact](../../02-sedimentary/GEO-019-compact-limestone/README.md) · [GEO-058 Calcite](../../04-minerals-veins/GEO-058-calcite/README.md)

## Diagnostic et échelle

Calcite secondaire dans fissure avec remplissage ou vides résiduels selon le spécimen. La morphologie du filon et le clivage de phase aident la comparaison au quartz.

- **Échelle de production** Hôte 0,42 × 0,30 × 0,22 m, veine cible 4–25 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Choisir photographie de contact hôte/filon attesté avec macro où quelques plans de calcite se distinguent à l’échelle.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer un ruban à bords irréguliers et, si documenté, de petits ponts dans fissure partiellement remplie. Casser la forme hôte et filon ensemble.
- **PBR, UV et bake** Contraste de rugosité minéral/matrice, clivage au bake, hauteur uniquement si altération différentielle visible. Pas de trait purement peint.
- **Variantes** Filon fermé frais et variante à bord altéré ou fente résiduelle justifiée.

## Implantation, états et rendu Unity

- **Placement** Conditionner au site et à la minéralogie constatée. Ne pas déduire une veine de calcite d’une trace blanche ou d’eau.
- **Représentation et collisions** Matériau parent et masque de veine, collider du module hôte. LOD protège intersections majeures.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `preferred` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier continuité et nature du matériau par la preuve. Comparer le quartz sans copier sa conque.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Habitus et clivage. © Mineral Data Publishing. [Handbook of Mineralogy — Calcite](../../../sources.md#min-calcite)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-060](PROMPT.md).
