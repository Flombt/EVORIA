---
id: GEO-068
category: 05-forest-boulders
priority: P2
---

# GEO-068 — Bloc allongé

**EN** Elongated block (alias de production). **Type** mesh. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Axe majeur marqué, asymétrie.
- **Usage** Éboulis, forêt.
- **Parent, composants ou comparateurs** Parent local GEO-001, GEO-037 ou GEO-026 suivant profil.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md)

## Diagnostic et échelle

Allongement dicté par intersection de discontinuités ou orientation selon le témoin. Ruptures d’extrémités irrégulières et flancs aux sections changeantes.

- **Échelle de production** Bloc 1,20 × 0,49 × 0,38 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher fragment de talus dans l’axe et de travers, avec inclinaison et dimensions des appuis.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Tracer axe directeur légèrement infléchi et sections polygonales différentes. Rompre une extrémité plus aiguë et décentrer la masse à l’autre bout.
- **PBR, UV et bake** Texture en mètres et grain constant d’un bout à l’autre. UV contrôler étirement le long de l’axe, microrelief hérité.
- **Variantes** Cale, lame épaisse allongée et forme longue à extrémité en biseau.

## Implantation, états et rendu Unity

- **Placement** Distribuer en pied de rupture en orientant suivant pente et appui, pas tous vers l’aval si observation manque.
- **Représentation et collisions** Proxy allongé à une enveloppe ou deux volumes simples, LOD préserve les deux extrémités et la face basse.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser extrusion répétée ou bloc juste mis à l’échelle. Vérifier proportions et assise aux deux bouts.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-068](PROMPT.md).
