---
id: GEO-038
category: 03-metamorphic
priority: P3
---

# GEO-038 — Orthogneiss

**EN** Orthogneiss (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Foliation issue d'un protolithe magmatique ; texture à vérifier.
- **Usage** Massif métamorphique compatible.
- **Parent, composants ou comparateurs** Protolithe magmatique attesté, éventuellement granitique GEO-001, comparer GEO-037.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md)

## Diagnostic et échelle

Orthogneiss indique l’origine magmatique du protolithe. Une fabrique orientée peut accompagner des reliques magmatiques recristallisées ou déformées. Le protolithe demande une étude distincte de l’apparence.

- **Échelle de production** Témoin 0,26 × 0,18 × 0,12 m, reliques minérales mm–cm si observées. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher un orthogneiss avec cartographie ou notice du protolithe et prendre coupes parallèle et perpendiculaire.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Anisotropiser de façon variable une fabrique quartzofeldspathique. Sculpter les ruptures favorisées par la fabrique sans créer un lit sédimentaire.
- **PBR, UV et bake** Faire varier la taille et la rugosité selon les domaines recristallisés décrits. Bake avec directions structurales stables entre faces.
- **Variantes** Fortement folié et moins déformé si deux témoins sont légendés.

## Implantation, états et rendu Unity

- **Placement** Réserver au massif déclaré. Utiliser la même rotation pour les modules joints, rotation libre seulement pour les clastes isolés.
- **Représentation et collisions** Témoin et parent orienté, LOD garde grandes lentilles. Collision réglée par module.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `preferred` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier justification du protolithe. Refuser un granite transformé par un seul étirement global.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Carte et notices pour un analogue de site français. Lire feuille, échelle et formation avant de rapprocher deux lithologies. Droits de chaque donnée et fond à vérifier. [BRGM — InfoTerre](../../../sources.md#brgm-geology)

Pour engager cette production, utiliser le [prompt de GEO-038](PROMPT.md).
