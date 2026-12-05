---
id: GEO-151
category: 12-microhabitats
priority: P2
---

# GEO-151 — Roche à dépôts minéraux de ruissellement

**EN** Rock with mineral runoff deposits (alias de production). **Type** assemblage. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Traces suivant le flux, composition à vérifier.
- **Usage** Source ou paroi compatible.
- **Parent, composants ou comparateurs** GEO-070/GEO-141 avec chimie du dépôt vérifiée, GEO-035, GEO-036 seulement si attestés.
- **Fiches liées** [GEO-035 Tuf calcaire](../../02-sedimentary/GEO-035-calcareous-tufa/README.md) · [GEO-036 Travertin](../../02-sedimentary/GEO-036-travertine/README.md) · [GEO-070 Bloc à fissures profondes](../../05-forest-boulders/GEO-070-deeply-fissured-boulder/README.md) · [GEO-141 Paroi de ravin](../../11-outcrops/GEO-141-ravine-wall-kit/README.md)

## Diagnostic et échelle

Précipité ou coloration de ruissellement suit chemins d’eau et conditions géochimiques. Une trace blanche, ocre ou sombre ne suffit pas à identifier le minéral. Distinguer tache et relief d’une croûte.

- **Échelle de production** Face 0,90 × 0,62 m, traces cibles de 2–12 cm de largeur selon observation. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher photo de dépôt identifié ou de traces non déterminées légendées, avec macro de la frontière, sens et échelle. Documenter eau et roche.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Tracer réseau de lignes suivant géométrie et pente, l’interrompre aux surfaces qui divergent. Modéliser relief uniquement pour croûte visible.
- **PBR, UV et bake** Overlay découplé avec masque de relief, porosité et teinte. Ne pas coder ligne d’immersion dans l’albédo. Reflet de l’eau externe.
- **Variantes** Trace effilée en surface et petit dépôt en relief si preuve source distincte.

## Implantation, états et rendu Unity

- **Placement** Source ou paroi si écoulement et dépôt attestés. Maintenir masque éditable et jumeau sans dépôt. L’état humide ne fixe pas une composition de précipité.
- **Représentation et collisions** Matériau optionnel ou decal mesh adapté, comparer pass et culling. Collider de roche. LOD conserve une croûte saillante si significative.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Lire la continuité de chemin et le statut chimique. Vérifier absence de trace remontante et dépôt arbitraire sur granite.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-25](../../../validation/scenarios.md#rg-25), [RG-27](../../../validation/scenarios.md#rg-27), [RG-31](../../../validation/scenarios.md#rg-31), [RG-32](../../../validation/scenarios.md#rg-32). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Résurgences et circulation. Repères hydrologiques, droits des images à vérifier individuellement. [USGS Water Science School — Springs and the Water Cycle](../../../sources.md#usgs-springs)
- Sources pétrifiantes observées, définitions de tuf et travertin et photos contextuelles. Droits des figures à vérifier. [NPWS — Irish Wildlife Manual 94, Petrifying Springs](../../../sources.md#npws-tufa)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)

Pour engager cette production, utiliser le [prompt de GEO-151](PROMPT.md).
