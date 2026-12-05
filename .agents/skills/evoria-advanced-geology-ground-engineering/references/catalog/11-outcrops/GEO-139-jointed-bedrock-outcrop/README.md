---
id: GEO-139
category: 11-outcrops
priority: P1
---

# GEO-139 — Affleurement rocheux fracturé

**EN** Jointed bedrock outcrop (alias de production). **Type** module terrain. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Réseau de joints cohérent à l'échelle du massif.
- **Usage** Sommet et pentes.
- **Parent, composants ou comparateurs** Socle GEO-001, GEO-037 ou GEO-026 selon profil. Débit GEO-063.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-063 Bloc anguleux isolé](../../05-forest-boulders/GEO-063-isolated-angular-block/README.md)

## Diagnostic et échelle

Un massif affleure suivant son champ de joints et de fabrique, en continuité avec le socle sous-jacent. Les discontinuités ont plusieurs traces, orientations et degrés d’ouverture.

- **Échelle de production** Module principal cible 4,0 × 2,7 × 1,4 m avec pièces de bord et d’angle. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher exposition avec carte des joints et coupe perpendiculaire. Mesurer continuité et hauteur, photographier une jonction entre blocs.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Définir repère structural partagé, construire pièces principales puis transitions. Soustraire des joints volumétriques à ouvertures variées et garder vraie profondeur au bord.
- **PBR, UV et bake** Uniformiser échelle minérale entre pièces. Bakes de joints directement dans la géométrie retenue, UV mondiales orientées et masques de couture discrets.
- **Variantes** Face ouverte, pièce d’angle, terminaison enterrée et liaison vers dalle.

## Implantation, états et rendu Unity

- **Placement** Sommet/pentes en continuité avec la roche mère. Éviter la rotation de motifs modulaires qui désaxe les joints. Planifier recouvrement contrôlé caché.
- **Représentation et collisions** Collider continu simplifié sur surfaces accessibles. LOD1 conserve directions majeures, bounds testés au culling depuis le chemin.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Assembler deux pièces plus un angle, contrôler continuité et absence de z-fighting/collider doublé. Auditer à 10–30 cm et au panorama.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-35](../../../validation/scenarios.md#rg-35), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)

Pour engager cette production, utiliser le [prompt de GEO-139](PROMPT.md).
