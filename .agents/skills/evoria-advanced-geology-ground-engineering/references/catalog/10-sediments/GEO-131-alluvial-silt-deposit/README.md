---
id: GEO-131
category: 10-sediments
priority: P2
---

# GEO-131 — Limon alluvial

**EN** Alluvial silt deposit (alias de production). **Type** dépôt/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Dépôt fin, couches minces et texture humide possible.
- **Usage** Berge de crue.
- **Parent, composants ou comparateurs** Dépôt fin, GEO-115 si pédogenèse ultérieure, association GEO-137.
- **Fiches liées** [GEO-115 Sol limoneux forestier](../../08-forest-soils/GEO-115-silty-forest-soil/README.md) · [GEO-137 Dépôt de crue à débris](../../10-sediments/GEO-137-flood-debris-deposit/README.md)

## Diagnostic et échelle

Fines déposées localement après écoulement ou décrue, parfois en petites couches. Depuis l’image seule, la distinction limon/argile exige une mesure ou un dépôt identifié.

- **Échelle de production** Wentworth ~0,004–<0,0625 mm nominal, patch 1 × 1 m et couches cibles mm–cm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher fiche de dépôt de crue et coupe de fines. Prendre macro de couche à échelle mm et vue d’endroit calme.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer drapé fin sur relief et petites laminations de coupe, avec cassures et creux très discrets. Garder matrice continue.
- **PBR, UV et bake** Normal basse amplitude, moduler luisance par état et pas de grain grossier. Bakes calibrés sous comparateur de sable fin.
- **Variantes** Drapé humide récent et couche sèche fragile avec même échelle.

## Implantation, états et rendu Unity

- **Placement** Berge calme et décrue. Laisser écoulement et dépôt transporté au fournisseur. état déposé statique.
- **Représentation et collisions** Terrain Layer avec patch laminaire de coupe. Collider de la berge global. Tag terre/boue selon état réellement branché.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Écarter vase noire, sable grossier et couche horizontale uniforme tout le long de la berge.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-26](../../../validation/scenarios.md#rg-26). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)

Pour engager cette production, utiliser le [prompt de GEO-131](PROMPT.md).
