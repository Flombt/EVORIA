---
id: GEO-103
category: 08-forest-soils
priority: P1
---

# GEO-103 — Litière feuillue fraîche

**EN** Fresh broadleaf litter (alias de production). **Type** matériau/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Feuilles entières, brindilles et interstices.
- **Usage** Sous-bois feuillu.
- **Parent, composants ou comparateurs** Appuis GEO-106/GEO-110 et feuilles du skill flore/arbres.
- **Fiches liées** [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md)

## Diagnostic et échelle

Litière de feuilles encore reconnaissables, plis, interstices et débris petits de couverture. Horizon organique de surface selon nomenclature retenue.

- **Échelle de production** Éprouvette 1 × 1 m, dimensions des feuilles héritées des taxons documentés. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre litière d’une station feuillue avec taxons documentés, règle et détail du revers, humide séparément.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Réutiliser feuilles source et placer poses, courbures et contacts dans plusieurs niveaux. Créer couche basse matérielle continue et quelques feuilles géométriques près.
- **PBR, UV et bake** Feuille morte et matrice ont roughness distinctes. Masques par profondeur et état. Contrôler coût de découpe et bake multivue.
- **Variantes** Litière claire éparse et épaisse en poches, selon spécimen et saison.

## Implantation, états et rendu Unity

- **Placement** Peuplement feuillu, accumulations au pied de la pente et des racines. Déterminer saison et stade des feuilles par le système partenaire.
- **Représentation et collisions** Patch léger et Terrain Layer de fond. Pas de colliders pour feuilles. Éviter doubles surfaces alpha au bord.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à GEO-105 et vérifier tailles, points d’appui et transition avec sol nu sans bord de dalle.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)
- Illustrations et profils pour comparer couleur, texture et épaisseur. Vérifier la licence de l’image choisie et sa provenance. [USDA NRCS — A Soil Profile](../../../sources.md#nrcs-horizon-photo)

Pour engager cette production, utiliser le [prompt de GEO-103](PROMPT.md).
