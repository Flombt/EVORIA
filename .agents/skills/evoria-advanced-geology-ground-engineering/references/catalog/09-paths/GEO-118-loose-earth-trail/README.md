---
id: GEO-118
category: 09-paths
priority: P2
---

# GEO-118 — Sentier de terre meuble

**EN** Loose earth trail (alias de production). **Type** surface/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Agrégats et fines, relief peu marqué.
- **Usage** Chemin secondaire.
- **Parent, composants ou comparateurs** GEO-110, GEO-114 ou GEO-115 choisi, contraste GEO-117.
- **Fiches liées** [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-114 Sol sableux forestier](../../08-forest-soils/GEO-114-sandy-forest-soil/README.md) · [GEO-115 Sol limoneux forestier](../../08-forest-soils/GEO-115-silty-forest-soil/README.md) · [GEO-117 Sentier de terre tassée](../../09-paths/GEO-117-compacted-earth-trail/README.md)

## Diagnostic et échelle

Une terre peu tassée peut garder agrégats friables et fines exposés. Poussière, cohésion et drainage se déduisent de l’observation du sol et de l’état.

- **Échelle de production** Coupon 2,4 × 1,5 m, mottes cibles 5–30 mm d’après texture locale. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher coupe d’un chemin de faible usage et macro de la fraction fine avec mottes et repère.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer empilement de petites mottes et volume du sol de relief discret, avec zones d’appui pas toutes polies.
- **PBR, UV et bake** Bake hautes fréquences, moduler détails de bord des mottes sans retourner le relief en Normal. Humide devient localement plus cohésif selon matrice.
- **Variantes** Terre friable émiettée et variante localement raffermie au même profil.

## Implantation, états et rendu Unity

- **Placement** Chemin secondaire compatible, zones libres de litière irrégulières et raccord de végétation. Cibles de pente fournies par terrain.
- **Représentation et collisions** Terrain Layer + îlots de mottes en patch. Collider global. Vérifier bords du patch et profil de marche.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer GEO-117 à lumière égale. Rejeter effet sable dune et monticules de collision sous pas.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descripteurs de texture, structure, délimitations, pierres, racines et drainage. Vérifier droits des figures. [FAO — Guidelines for Soil Description](../../../sources.md#fao-soils)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-118](PROMPT.md).
