---
id: GEO-074
category: 05-forest-boulders
priority: P1
---

# GEO-074 — Bloc sous racines

**EN** Root-contact boulder (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Forme compatible avec racines contournantes, attaches séparées.
- **Usage** Grand chêne et pentes.
- **Parent, composants ou comparateurs** GEO-063 ou GEO-073 avec racines du système arbres.
- **Fiches liées** [GEO-063 Bloc anguleux isolé](../../05-forest-boulders/GEO-063-isolated-angular-block/README.md) · [GEO-073 Bloc semi-enterré](../../05-forest-boulders/GEO-073-partly-buried-block/README.md)

## Diagnostic et échelle

Les racines contournent le volume ou entrent dans des fissures réellement ouvertes. Les points de contact varient selon le système racinaire et le substrat.

- **Échelle de production** Bloc 0,82 × 0,60 × 0,47 m, attaches relevées en mètres. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Trouver vue dessus et latérale d’un contact racine/roche avec échelle de grosse racine et petite poche de sol.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter un appui contournable et une petite fente facultative. Publier surface, volumes d’exclusion et ancrages distincts de l’asset racinaire.
- **PBR, UV et bake** Roche parent et masque de contact réversible. Litière fine sous racine dans son propre patch. Aucun AO sombre fixe autour de la racine déplacée.
- **Variantes** Appui de côté, arête contournée et variante à fissure de taille adaptée.

## Implantation, états et rendu Unity

- **Placement** Grand chêne ou autre arbre de station validée. Essayer racine latérale, portée au-dessus et poche en creux, sans traversée de volume plein.
- **Représentation et collisions** Prefabs séparés. Collider de racine uniquement si le contrôleur l’exige, collider de bloc simplifié. LOD synchrone sur contact visible.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Tester retrait de la racine, puis croisement du trajet avec contact. Refuser croisement arbitraire et sol figé au rocher.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-16](../../../validation/scenarios.md#rg-16), [RG-19](../../../validation/scenarios.md#rg-19), [RG-36](../../../validation/scenarios.md#rg-36). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Vue de rigoles et racines exposées, comparateur d’érosion. Vérifier le crédit des photos. [NPS — Whitebark Pine Conservation Program, 2022 report, Crater Lake](../../../sources.md#nps-roots)

Pour engager cette production, utiliser le [prompt de GEO-074](PROMPT.md).
