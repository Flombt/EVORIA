---
id: GEO-117
category: 09-paths
priority: P1
---

# GEO-117 — Sentier de terre tassée

**EN** Compacted earth trail (alias de production). **Type** surface/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Surface irrégulière compacte, bords fondus dans litière.
- **Usage** Entrée et chemins.
- **Parent, composants ou comparateurs** GEO-110 et GEO-106, bord GEO-126.
- **Fiches liées** [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-126 Bord de sentier herbe-terre](../../09-paths/GEO-126-grass-to-earth-trail-edge/README.md)

## Diagnostic et échelle

Tassement visible par agrégats écrasés et relief bas dans les zones traversées. Couverture et contacts varient latéralement avec le passage et l’eau.

- **Échelle de production** Coupon de 2,8 × 1,6 m, surface de passage cible 0,7–1,1 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photo de chemin peu fréquenté à lumière rase et plan côte à côte centre/bord, avec largeur mesurée.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Façonner couloir irrégulier épousant le relief, mettre des ondulations courtes et bords découpés. Faire la transition des agrégats au champ de densité flore.
- **PBR, UV et bake** Surface de terre lissée où tassement observé. Mélanger normales de sol et litière avec masque de hauteur en mètres.
- **Variantes** Centre tassé, bords moins fréquentés et raccord vers GEO-118.

## Implantation, états et rendu Unity

- **Placement** Entrée et accès, garder profil de largeur et changements de pente stables, déployer végétation décroissante vers centre.
- **Représentation et collisions** Terrain Layer et patch hybride si détail visible, collision du terrain. Relever tag terre sèche/humide.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier bord à 10–30 cm et parcours à hauteur d’œil. Écarter bande rectiligne contrastée et force d’ombrage à la couture.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-38](../../../validation/scenarios.md#rg-38). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-117](PROMPT.md).
