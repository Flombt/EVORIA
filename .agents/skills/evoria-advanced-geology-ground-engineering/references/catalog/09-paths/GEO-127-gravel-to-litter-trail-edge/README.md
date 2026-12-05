---
id: GEO-127
category: 09-paths
priority: P1
---

# GEO-127 — Bord de sentier gravier-litière

**EN** Gravel-to-litter trail edge (alias de production). **Type** surface/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains et feuilles mêlés, limite irrégulière.
- **Usage** Sous-bois.
- **Parent, composants ou comparateurs** GEO-092–GEO-094, GEO-103/GEO-105 et GEO-120.
- **Fiches liées** [GEO-092 Gravillon fin 4–8 mm](../../07-gravel/GEO-092-fine-gravel-4-8-mm/README.md) · [GEO-093 Gravillon moyen 8–16 mm](../../07-gravel/GEO-093-medium-gravel-8-16-mm/README.md) · [GEO-094 Gravier grossier 16–32 mm](../../07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md) · [GEO-103 Litière feuillue fraîche](../../08-forest-soils/GEO-103-fresh-broadleaf-litter/README.md) · [GEO-105 Litière fragmentée](../../08-forest-soils/GEO-105-fragmented-forest-litter/README.md) · [GEO-120 Sentier de gravier diffus](../../09-paths/GEO-120-diffuse-gravel-trail/README.md)

## Diagnostic et échelle

Deux couvertures se chevauchent sur la matrice. Feuilles partiellement enfouies, grains visibles entre nervures, limites largement déterminées par usage et microrelief.

- **Échelle de production** Bande 2,4 × 1,0 m, gravier b 4–20 mm et feuilles à échelle des taxons. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photo d’une bordure forestière granulats/litière au réglet. Relever ordre réel des deux couvertures et patchs de matrice nue.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer mélange de hauteurs, enfoncer certaines feuilles et conserver des feuilles entières en bordure puis débris autour des grains.
- **PBR, UV et bake** Blender bake relief en plusieurs strates. Contrôler atlas par type, éviter la même normal de sol sous chaque feuille.
- **Variantes** Bord sous pluie récente, litière sèche et poche de cailloux débordante, selon sources.

## Implantation, états et rendu Unity

- **Placement** Lisière forestière, orientation de débris selon pente, couverts et vent si pertinent. Garder les amas ponctuels.
- **Représentation et collisions** Mesh groupe en premier plan, layer de fond. Pas de collision de chaque grain ni feuille. Mesurer alpha des bords et seuil LOD.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Chercher halos et invisibles couches planes sous interstices. Tester transition de tag au pas et bords irréguliers.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-38](../../../validation/scenarios.md#rg-38). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-127](PROMPT.md).
