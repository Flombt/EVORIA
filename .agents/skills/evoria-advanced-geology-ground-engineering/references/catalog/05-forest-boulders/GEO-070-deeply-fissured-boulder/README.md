---
id: GEO-070
category: 05-forest-boulders
priority: P1
---

# GEO-070 — Bloc à fissures profondes

**EN** Deeply fissured boulder (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Réseau de joints volumétriques, fonds sombres naturels.
- **Usage** Grand rocher inspectable.
- **Parent, composants ou comparateurs** GEO-001 ou autre parent jointé, GEO-139 en place.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md)

## Diagnostic et échelle

Plusieurs familles de joints peuvent se croiser, s’arrêter ou passer derrière la face. Profondeur et ouverture fonction de la structure. Pas de motif en étoile automatique.

- **Échelle de production** Bloc 1,65 × 1,12 × 0,84 m, fissures cibles 1–9 cm de bouche. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre une vue frontale, une rasante et une vue de fond de fissure avec mesure de bouche et trace sur deux faces.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Soustraire nappes fléchies aux sections variables, avec terminaison réelle ou continuation vérifiée. Nettoyer fonds, nœuds et arêtes non manifold destinées à être fermées.
- **PBR, UV et bake** Bake rayures et micro-pits, conserver ouverture volumique et parois vraiment éclairées. UV des parois contrôlées sans noir peint.
- **Variantes** Joint dominant avec branche basse et variante à bouche élargie par altération.

## Implantation, états et rendu Unity

- **Placement** Orienter structure dans groupe de même socle. Sédiment ou mousse peut occuper seulement une poche stable et accessible.
- **Représentation et collisions** LOD protège les deux fissures de silhouette principales. Collider garde obstacles franchissables, simplifie creux fins.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Regarder par l’ouverture en mouvement. Refuser fissures noires plates et fond inaccessible invisible à tort.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-09](../../../validation/scenarios.md#rg-09), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-070](PROMPT.md).
