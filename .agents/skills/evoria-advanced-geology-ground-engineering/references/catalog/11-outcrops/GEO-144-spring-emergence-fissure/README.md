---
id: GEO-144
category: 11-outcrops
priority: P1
---

# GEO-144 — Fissure de résurgence

**EN** Spring emergence fissure (alias de production). **Type** module terrain. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Ouverture réelle et chenal vers l'aval.
- **Usage** Source sous le sommet.
- **Parent, composants ou comparateurs** Socle jointé GEO-139, matière GEO-001 proposée, GEO-035 seulement sous autre profil compatible.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-035 Tuf calcaire](../../02-sedimentary/GEO-035-calcareous-tufa/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md)

## Diagnostic et échelle

Une source peut émerger d’une fracture connectée à une circulation souterraine traduite visuellement par une ouverture et un chemin aval. Pas de preuve de carbonate implicite.

- **Échelle de production** Module 2,5 × 1,9 × 1,3 m, ouverture cible 8–28 cm à recaler avec le fournisseur d’eau. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Étudier classification des sources USGS, photographier ouverture, section et exutoire d’un analogue de socle et repérer le dénivelé.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire vraie fissure avec lèvres distinctes, sections plausibles, point d’émergence et chenal aval. Maintenir les retouches de repère d’eau indépendantes.
- **PBR, UV et bake** Rendu de pierre humide guidé par masque d’exposition et niveau réel. Sédiment ou masque de dépôt uniquement si la source compatible est documentée.
- **Variantes** Fente à sortie simple et en deux branches si cohérentes avec la fracture du site.

## Implantation, états et rendu Unity

- **Placement** Source sous le sommet, ouvrir sur thalweg aval sans second relief. Transmettre repère, coordonnées de source et altitude de la section aux fluides.
- **Représentation et collisions** Module roche et collider du solide. Le fournisseur eau pilote surface et débit. LOD garde ouverture utile en vue rapprochée.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier série d’altitudes et inspection de l’ouverture au ras, pas de sortie imprimée ou de dépôt systématique.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-32](../../../validation/scenarios.md#rg-32), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Résurgences et circulation. Repères hydrologiques, droits des images à vérifier individuellement. [USGS Water Science School — Springs and the Water Cycle](../../../sources.md#usgs-springs)
- Observation de géométrie structurale et érosion fluviale dans le site étudié. Exemple de processus, à confronter à l’analogue de la vallée. [USGS — Relationship of joints and stream drainage](../../../sources.md#usgs-joint-drain)

Pour engager cette production, utiliser le [prompt de GEO-144](PROMPT.md).
