---
id: GEO-126
category: 09-paths
priority: P1
---

# GEO-126 — Bord de sentier herbe-terre

**EN** Grass-to-earth trail edge (alias de production). **Type** surface/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Densité progressive de végétation et débris.
- **Usage** Toutes les transitions.
- **Parent, composants ou comparateurs** GEO-117/GEO-110 et patch d’herbes du skill flore.
- **Fiches liées** [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-117 Sentier de terre tassée](../../09-paths/GEO-117-compacted-earth-trail/README.md)

## Diagnostic et échelle

Laisser une succession de sol nu, débris et végétation discontinue avec taille et densité variant selon microhabitat. L’herbe est un organisme à géométrie ou système séparé.

- **Échelle de production** Bande irrégulière 2,6 × 0,9 m, zone de mélange cible 0,25–0,7 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher lisière de passage vue dessus/rasant et mesurer zone de mélange, ombre et sporadicité des touffes.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Tracer deux champs de transition avec lobes croisés, petites poches et touffes dérivées du masque sol avec exclusions locales.
- **PBR, UV et bake** Normal sol/herbe cohérente au passage de layer. Pas de ruban vert dans l’albédo. Texture organique et instances de flore séparées.
- **Variantes** Ouverture plus nette sous passage, bord diffus peu foulé et poche de terre nue dans l’herbe.

## Implantation, états et rendu Unity

- **Placement** Diminuer densité vers passage selon fréquentation et lumière. Garder cohérence entre semis flore et valeur du sol à même point.
- **Représentation et collisions** Terrain Layers et scatter végétation existant, profiler sur le Player les bords comme la bande. Terrain collision continu.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer centre et bord depuis la marche. Détecter lignes de peinture, clumps de grille et coutures de normales.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-39](../../../validation/scenarios.md#rg-39), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-126](PROMPT.md).
