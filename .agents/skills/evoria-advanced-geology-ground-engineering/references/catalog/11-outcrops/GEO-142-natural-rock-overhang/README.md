---
id: GEO-142
category: 11-outcrops
priority: P2
---

# GEO-142 — Corniche naturelle

**EN** Natural rock overhang (alias de production). **Type** module terrain. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Surplomb stable et raccord au massif.
- **Usage** Ravin, hors trajet si collision complexe.
- **Parent, composants ou comparateurs** Parent GEO-141, jointement GEO-139 et retrait du pied GEO-136.
- **Fiches liées** [GEO-136 Éboulis grossier](../../10-sediments/GEO-136-coarse-talus-scree/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [GEO-141 Paroi de ravin](../../11-outcrops/GEO-141-ravine-wall-kit/README.md)

## Diagnostic et échelle

Corniche avec pan supérieur et vraie sous-face, liée à un massif support. Surplomb et section de porte-à-faux cohérents avec la structure représentée.

- **Échelle de production** Module 2,1 × 1,4 × 1,3 m, portée cible réglable après blockout. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photo de profil, vue sous la corniche, mesures grossières de support et prolongement du joint dans la paroi.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Prolonger le volume dans l’hôte et creuser une sous-face non uniforme. Fabriquer terminaison à recouvrement caché et respecter l’axe des joints.
- **PBR, UV et bake** UV de sous-face propres et optique d’abri sans noir peint. Normal d’altération différente au surplomb. Chute d’eau et ruissellement externes.
- **Variantes** Large encoche et corniche plus courte à raccord propre au banc.

## Implantation, états et rendu Unity

- **Placement** Ravin dans secteur compatible, hors trajet si géométrie ou collision du porte-à-faux ne le permet pas. Exclusion de neige sous-face selon donnée.
- **Représentation et collisions** Mesh pour surplomb non représentable par hauteur unique. Proxy de collision qui conserve vide libre ou exclusion de la zone. Vues du dessous en LOD.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Inspection dessous, collisions et continuité d’ombre en déplacement. Refuser plan flottant et faux plafond de collider.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-15](../../../validation/scenarios.md#rg-15), [RG-28](../../../validation/scenarios.md#rg-28), [RG-29](../../../validation/scenarios.md#rg-29), [RG-33](../../../validation/scenarios.md#rg-33), [RG-36](../../../validation/scenarios.md#rg-36). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Observation de géométrie structurale et érosion fluviale dans le site étudié. Exemple de processus, à confronter à l’analogue de la vallée. [USGS — Relationship of joints and stream drainage](../../../sources.md#usgs-joint-drain)

Pour engager cette production, utiliser le [prompt de GEO-142](PROMPT.md).
