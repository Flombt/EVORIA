---
name: evoria-advanced-geology-ground-engineering
description: Concevoir, produire, auditer, placer ou optimiser les roches, minéraux, graviers, coupons de sol ou de sentier et affleurements naturels d’Evoria dans Blender et Unity HDRP. Utiliser pour un ID GEO, une lithologie, un raccord sol-roche ou un profil géologique de la vallée. Les demandes de géologie générale hors Evoria relèvent d’un autre contexte.
---

# Géologie et sols forestiers d’Evoria

1. Déterminer le produit demandé et l’échelle. Une roche parent fournit une matière, un volume ou un stratotype. Un bloc, un galet ou un patch consomme cette matière. Le profil de carte décide où le résultat peut apparaître.
2. Pour un ID ou un nom, ouvrir la fiche et le prompt correspondants. Suivre leurs liens vers les méthodes de la famille et le [standard de production](references/shared-standards.md). Une consultation ou une revue documentaire s’arrête aux preuves disponibles. Exécuter un prompt de production lorsque la demande l’autorise.
3. Vérifier la provenance et le statut des données. Consigner ce qui est observé, ce qui est à vérifier et ce qui relève de l’art. Une dimension d’asset en mètres peut être une cible ajustable. Un seuil de classification exige la convention et sa source.
4. Si un asset est demandé, bloquer silhouette, support, structure et axes en mètres avant le matériau. Appliquer le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). Livrer par défaut le `.blend` éditable, ses cartes intégrées, ses données physiques et ses repères de pose. Pour un export ou une intégration explicitement demandés, exécuter les contrôles de la phase correspondante. Appliquer l’[aperçu Blender commun](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) avec le profil roches ou macro, ou `PREVIEW_SOIL` pour un substrat naturel. Comparer les faces et le contact à l’échelle utile.
5. Pour une intégration, identifier le propriétaire de chaque champ dans les [contrats](references/environment/contracts.md). La géologie publie matière, formes, ancrages, masques et tags. Terrain, fluides, météo, organismes, rendu et audio fournissent ou consomment les données indiquées. Un état injecté au laboratoire reste identifié comme essai.
6. Clore sur les contrôles réellement réalisés, les résultats et les hypothèses encore ouvertes. Actualiser le catalogue existant si le statut a effectivement évolué. Réserver `Approved` à une admission Blender et Unity vérifiée. Le `.blend` peut être livré dès que la phase de modélisation est validée.

Pour la pose d’un support GEO dans un cours d’eau, utiliser les [interfaces de fond, de berge et de végétation WAT](../evoria-advanced-waterways-engineering/references/ecology/aquatic-interfaces.md).

Pour la production Blender, suivre la ligne **Géologie** du [coordinateur professionnel](../evoria-blender-professional-toolkit/SKILL.md#selon-le-sujet) pour les plans de fracture, la sculpture locale et les masques de matériau.

Utiliser [sol forestier et sentiers](../evoria-forest-ground-assembly/SKILL.md) pour composer les références GEO en couches et patchs. Utiliser [relief et drainage](../evoria-terrain-erosion/SKILL.md) pour les champs de pente, profils de terrain et ports qui les entourent.

Pour l’assemblage d’un parcours naturel, de ses bords et de ses ports, appliquer le [Skill Sentiers](../evoria-advanced-natural-trails-engineering/SKILL.md) qui consomme les coupons GEO avec leurs statuts et contraintes.

Pour un sol naturel visible livré dans Blender, appliquer [Soil Microstructure First V2](../evoria-advanced-soil-earth-engineering/SKILL.md) à la matrice, aux fractions et aux contacts de clastes. Conserver l’ID GEO, le parent et la convention de tailles du module source.

## Charger par tâche

| Besoin | Documents à ouvrir |
|---|---|
| ID GEO, alias FR/EN, échelle, usage, statut | [Index](references/catalog-index.md) ou recherche ci-dessous, puis une paire README et PROMPT |
| Pétrographie, fracture, usure et tri | [Lithologies](references/geology/lithologies.md), [granulométrie](references/geology/grain-size-and-shape.md), [fractures](references/modeling/fractures-and-weathering.md) selon la question |
| Sol, coupe de berge, sentier | [Sols et dépôts](references/geology/soils-and-deposits.md), [construction des surfaces](references/modeling/soil-and-path-tiles.md) et fiche |
| Placement, ancrage et cohérence de la Vallée de la Source | [Profils](references/geology/valley-profiles.md), [placement](references/ecology/placement.md), [contacts biologiques](references/ecology/biological-interfaces.md) si requis |
| Blender, photogrammétrie, PBR ou HDRP | [Chaîne Blender](references/modeling/blender-pipeline.md), [optique](references/materials/pbr-mineral-optics.md), [intégration Unity](references/unity/delivery.md) selon le livrable |
| Pluie, gel, immersion, dépôt et écoulement | [Contrats](references/environment/contracts.md) et [états](references/environment/water-weather-and-erosion.md) |
| Provenance ou références visuelles | [Sources](references/sources.md), [Reference Factory](references/reference-factory.md) si nécessaire |
| Studio, validation et coût | [Aperçu géologique](references/validation/white-stage.md), [laboratoire](references/validation/rock-laboratory.md), [audit](references/validation/visual-geological-audit.md), [mesures](references/unity/performance.md) |
| Ajout ou audit de références et métadonnées | [Contrat du catalogue](references/unity/catalog-contract.md), [annexe d’origine](references/source-catalog.md) uniquement pour comparaison |

Depuis la racine EVORIA, utiliser la recherche locale pour ouvrir la paire et les tests utiles.

```powershell
rtk proxy python .agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py find granite --profile valley-granitic
rtk proxy python .agents/skills/evoria-advanced-geology-ground-engineering/scripts/geo_catalog.py show GEO-073
```
