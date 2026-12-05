---
id: GEO-137
category: 10-sediments
priority: P2
---

# GEO-137 — Dépôt de crue à débris

**EN** Flood debris deposit (alias de production). **Type** dépôt/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Sédiment, fragments et laisse organique séparée.
- **Usage** Berge après crue.
- **Parent, composants ou comparateurs** Sédiment GEO-131, GEO-134 + débris organiques GEO-150.
- **Fiches liées** [GEO-131 Limon alluvial](../../10-sediments/GEO-131-alluvial-silt-deposit/README.md) · [GEO-134 Dépôt mixte sable-gravier](../../10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md) · [GEO-150 Sol mêlé de brindilles et fragments d'écorce](../../12-microhabitats/GEO-150-forest-floor-with-twigs-and-bark-fragments/README.md)

## Diagnostic et échelle

Une crue peut abandonner des fines, clastes et débris près d’une limite hydrologique. Une laisse est parfois alignée et discontinue. Elle se distingue du niveau humide instantané.

- **Échelle de production** Emprise cible 2,2 × 1,0 m, taille des débris selon espèces et événement source. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher documentation d’événement et images datées de berge, suivre échelle et hauteur au-dessus de l’eau actuelle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire base de sédiment variable et débris modulaires orientés par obstacles attestés. Placer fragments et bois dans couches séparées.
- **PBR, UV et bake** Masques de dépôt, patine des clastes et matériaux de débris distincts. Aucune ligne de crue permanente dans la Base Color.
- **Variantes** Laisse discontinue locale et petite accumulation derrière obstacle avec même événement.

## Implantation, états et rendu Unity

- **Placement** Berge après crue et retenues d’obstacles, selon histoire de zone fournie. Préserver la capacité de retirer la laisse sans modifier le sol.
- **Représentation et collisions** Patch sédiment et modules débris réutilisés, collider selon taille réelle de l’obstacle. Performance par cellule.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier cohérence historique et pas de bande hivernale uniforme. Exécuter test ligne d’eau distinct du dépôt.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Vue de banc sable-gravier, zone d’écoulement et dépôt. Droits fédéraux US usuels sous réserve du crédit local de la figure. [USGS Open-File Report 2018-1012 — Fig. 32](../../../sources.md#usgs-bars)

Pour engager cette production, utiliser le [prompt de GEO-137](PROMPT.md).
