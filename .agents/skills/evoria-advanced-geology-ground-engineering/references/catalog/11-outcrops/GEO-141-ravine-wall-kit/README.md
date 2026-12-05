---
id: GEO-141
category: 11-outcrops
priority: P1
---

# GEO-141 — Paroi de ravin

**EN** Ravine wall kit (alias de production). **Type** module terrain. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Modules raccordables, fractures et formes d'érosion.
- **Usage** Ravin, sans nouveau relief majeur.
- **Parent, composants ou comparateurs** GEO-139 avec joints parent GEO-001/GEO-037/GEO-026, matériaux de pied GEO-136.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-136 Éboulis grossier](../../10-sediments/GEO-136-coarse-talus-scree/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md)

## Diagnostic et échelle

Une paroi est découpée par structure, érosion et éventuels sous-cavages. Les décrochements, fractures et dépôts du pied ont une continuité spatiale.

- **Échelle de production** Jeu de pièces, section témoin 6 × 3 × 2 m comme répétition locale. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher ravin du parent choisi avec vue transversale, projection et macro de joint. Identifier les niveaux de sous-cavage réels.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Modéliser parois principale et tournante, pied et terminaison. Réutiliser le repère des plans et prévoir raccord à roche et terrain. Déformer compatiblement au montage.
- **PBR, UV et bake** Blending physiquement raccordé de normales et d’échelle. Bake cavités fines, servir vrai volume aux fractures vues de côté. Masques de ruissellement séparés.
- **Variantes** Paroi droite, angle rentrant, sortie et pièce terminale vers éboulis.

## Implantation, états et rendu Unity

- **Placement** Dans le ravin planifié, choix de linéaire et dénivelé du terrain. Tester eau et brume via systèmes propriétaires.
- **Représentation et collisions** Segmentation de culling par secteur, colliders accessibles uniquement. LOD conserve joints et contour, vérifier ombres dans profils.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Tester trois modules, continuité de la foliation ou des joints et raccord au pied. Mesurer silhouette du ravin au panorama.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-31](../../../validation/scenarios.md#rg-31), [RG-35](../../../validation/scenarios.md#rg-35), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Observation de géométrie structurale et érosion fluviale dans le site étudié. Exemple de processus, à confronter à l’analogue de la vallée. [USGS — Relationship of joints and stream drainage](../../../sources.md#usgs-joint-drain)

Pour engager cette production, utiliser le [prompt de GEO-141](PROMPT.md).
