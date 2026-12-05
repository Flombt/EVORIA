---
id: GEO-076
category: 05-forest-boulders
priority: P1
---

# GEO-076 — Rocher repère monumental

**EN** Monumental landmark rock (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Masse asymétrique à fractures multi-échelles.
- **Usage** Point d'intérêt, sans nouveau sommet.
- **Parent, composants ou comparateurs** GEO-001 ou GEO-037/GEO-026 et raccord GEO-146.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-146 Talus rocheux de transition](../../11-outcrops/GEO-146-rock-slope-transition-kit/README.md)

## Diagnostic et échelle

Un bloc repère conserve plusieurs échelles de rupture et d’altération. Appuis principaux, joints longs et décrochements lient son volume au socle et à la pente.

- **Échelle de production** Rocher 4,6 × 3,2 × 2,7 m comme cible de blockout. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Sélectionner un analogue à échelle humaine, vue périphérique et macro d’une face à hauteur d’œil. Fixer repère humain séparé.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire l’enveloppe dissymétrique, les ruptures qui structurent la masse, puis concavités et petites familles de fractures. Planifier bloc hero et raccord enterré.
- **PBR, UV et bake** Combiner domaine minéral tileable en mètres et masques uniques méso. Bake/UV locaux pour les détails proches, comparer texels/m sous angle ras.
- **Variantes** Trois options de composition d’enveloppe, développer la retenue avec cassure à hauteur de caméra.

## Implantation, états et rendu Unity

- **Placement** Choisir pose comme point d’intérêt sans ajouter un sommet. Tester vues loin et à pied, préserver les lignes de parcours du terrain.
- **Représentation et collisions** LOD1 garde profil et joints d’ombre, collider simplifié à couches pour détour et seuil selon contrôleur. Mesurer ombres du hero.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Clay/wireframe et marche rapprochée pour exclure caillou agrandi, motifs répétés et raccord flottant.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-076](PROMPT.md).
