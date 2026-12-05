---
id: GEO-063
category: 05-forest-boulders
priority: P1
---

# GEO-063 — Bloc anguleux isolé

**EN** Isolated angular block (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Plans de rupture non symétriques, arêtes partiellement adoucies.
- **Usage** Sous-bois, pied de pente.
- **Parent, composants ou comparateurs** GEO-001, variante compatible GEO-037 ou GEO-026.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md)

## Diagnostic et échelle

Fragment de massif détaché suivant quelques plans dominants et ruptures secondaires. Coins frais et arêtes légèrement altérées coexistent. Grains hérités du parent.

- **Échelle de production** Bloc de départ 0,85 × 0,60 × 0,48 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Documenter face d’appui, profil et arête cassée d’un bloc dans GeoScenic, avec échelle du parent.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Combiner ébauche de volumes et trois familles ou sous-familles de coupes non coplanaires choisies selon le témoin. Retoucher plans et un éclat au sculpteur.
- **PBR, UV et bake** Bake cage sur les arêtes rapprochées pour garder continuité minérale. Dissocier patine des grands pans et impacts frais, même texels/m que la roche mère.
- **Variantes** Trois silhouettes distinctes à appui bas, basculé et couvert en partie.

## Implantation, états et rendu Unity

- **Placement** Deux à trois zones d’appui plausibles en pied de pente. Ancrage au terrain avec léger enfouissement de la base et lacunes préférentiellement invisibles.
- **Représentation et collisions** LOD garde angles francs et assise. Collider simple de masse, testé sur trajet. Comparer tri et coût d’un groupe.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser cube à chanfrein constant et base visible suspendue. Tester 10–30 cm et contre-plongée au sol.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-06](../../../validation/scenarios.md#rg-06), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-35](../../../validation/scenarios.md#rg-35), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)

Pour engager cette production, utiliser le [prompt de GEO-063](PROMPT.md).
