---
id: GEO-069
category: 05-forest-boulders
priority: P1
---

# GEO-069 — Bloc fendu en deux

**EN** Split boulder (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Deux volumes aux faces de rupture correspondantes.
- **Usage** Pied de versant.
- **Parent, composants ou comparateurs** GEO-001 recommandé, GEO-037 ou GEO-026 selon structure.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md)

## Diagnostic et échelle

Une rupture peut séparer des masses dont plans et aspérités se correspondent avant déplacement. Ouverture guidée par joint et appuis, matière continue dans l’état réassemblé.

- **Échelle de production** Paire issue de 1,05 × 0,73 × 0,62 m, ouverture cible 3–12 cm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher rupture documentée avec image de chaque face interne, mesure d’ouverture et repère du pied en plan.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire un volume puis le diviser par un même champ de coupe. Conserver transformée d’origine, dériver deux lèvres homologues et petits éclats.
- **PBR, UV et bake** Bake par demi-bloc en appariant le matériau parent et en donnant aux faces internes la rugosité fraîche appropriée. Éviter une AO noire constante quand le jour passe.
- **Variantes** Fente entrouverte, deux fragments écartés avec même signature de surfaces.

## Implantation, états et rendu Unity

- **Placement** Décaler selon gravité et support. Garder axes du parent et fente vers un coin stable, eau conditionnelle si rétention réelle.
- **Représentation et collisions** Deux proxies simplifiés ou un proxy composite testé selon accessibilité. Préserver ouverture visible au LOD jusqu’à perte réelle en pixels.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Réassembler virtuellement pour vérifier faces homologues. Refuser deux cailloux indépendants rapprochés et la fente collidante si la capsule la traverse.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-05](../../../validation/scenarios.md#rg-05), [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-069](PROMPT.md).
