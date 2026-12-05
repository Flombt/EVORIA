---
id: GEO-140
category: 11-outcrops
priority: P1
---

# GEO-140 — Dalle de roche mère

**EN** Exposed bedrock slab (alias de production). **Type** module terrain. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Surface continue suivant structure du socle.
- **Usage** Sentier et clairière rocheuse.
- **Parent, composants ou comparateurs** GEO-139 et parent GEO-001/GEO-037/GEO-026, dérivé GEO-122.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-122 Sentier à dalle affleurante](../../09-paths/GEO-122-trail-over-exposed-bedrock-slab/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md)

## Diagnostic et échelle

Portion continue de roche en place, surfaces liées à fabrique et joints du socle. Le dessus n’est pas régulier à l’échelle de toute la dalle.

- **Échelle de production** Dalle cible 2,6 × 1,9 × 0,38 m, épaisseur affleurante selon couverture. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher dalle, coupe du bord sol et trace de joints vue d’en haut. Noter pendage et portion à découvert.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire nappe épaisse et ondulations faibles, recouper par joints cohérents avec modules. Sculpter relief proche et raccord de côté sous sol.
- **PBR, UV et bake** PBR du parent structuré et masque de contact variant selon épaisseur du terrain. Ajuster UV sur les pans inclinés sans étirement du litage.
- **Variantes** Dalle incisée et variante à bord engazonné via partenaire flore.

## Implantation, états et rendu Unity

- **Placement** Sentier, clairière ou sommet avec sol mince. Protéger les poches et éviter un pavage de dalles indépendantes.
- **Représentation et collisions** Collider à surface réelle simplifié au passage, LOD masque seulement relief secondaire. Tester absence de marche involontaire au raccord.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier la continuité avec GEO-139 et le contrôleur. Refuser une boîte plate posée ou alignée avec tous les sols par normale.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-14](../../../validation/scenarios.md#rg-14), [RG-21](../../../validation/scenarios.md#rg-21), [RG-36](../../../validation/scenarios.md#rg-36). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)

Pour engager cette production, utiliser le [prompt de GEO-140](PROMPT.md).
