---
id: GEO-119
category: 09-paths
priority: P1
---

# GEO-119 — Sentier caillouteux naturel

**EN** Natural stony trail (alias de production). **Type** surface/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Pierres saillantes et petits fragments dans terre.
- **Usage** Montée au sommet.
- **Parent, composants ou comparateurs** GEO-094/GEO-096/GEO-085 selon provenance, matrice GEO-117.
- **Fiches liées** [GEO-085 Gros caillou de torrent](../../06-river-stones/GEO-085-coarse-torrent-cobble/README.md) · [GEO-094 Gravier grossier 16–32 mm](../../07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md) · [GEO-096 Gravier anguleux local](../../07-gravel/GEO-096-local-angular-gravel/README.md) · [GEO-117 Sentier de terre tassée](../../09-paths/GEO-117-compacted-earth-trail/README.md)

## Diagnostic et échelle

Un sentier érodé peut exposer des pierres déjà présentes dans le sol et des fragments libérés, aux ancrages variés. Le motif suit le relief.

- **Échelle de production** Coupon 3,0 × 1,7 m, pierres b cibles 20–140 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher une montée naturelle, côte et plan du trajet, position de 3 clastes saillants et appuis avec réglet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter le relief de matrice d’abord, enfoncer des pierres irrégulières et réserver quelques saillies portantes. Produire un bord plus couvert.
- **PBR, UV et bake** Continuité de grain avec site. Masque terre–pierre par hauteur réelle et UV non étirées des fragments. Garder matériau audio de contact.
- **Variantes** Suite mixte avec cailloux sectionnés et un passage sur sol plus meuble.

## Implantation, états et rendu Unity

- **Placement** Chemin de pente, cailloux concentrés aux affleurements et zones d’érosion. Appliquer exclusions des pieds et racines à la densité.
- **Représentation et collisions** Colliders des seules grosses saillies gênant la capsule ou proxy stable du sol, LOD des amas intégré. Mesurer marche.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser pavage régulier et chocs de caméra aux seuls grains. Tester passage latéral et sens montée/descente.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-22](../../../validation/scenarios.md#rg-22), [RG-36](../../../validation/scenarios.md#rg-36), [RG-37](../../../validation/scenarios.md#rg-37), [RG-38](../../../validation/scenarios.md#rg-38). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-119](PROMPT.md).
