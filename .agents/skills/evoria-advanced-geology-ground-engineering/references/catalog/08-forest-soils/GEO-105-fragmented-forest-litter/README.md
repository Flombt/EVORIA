---
id: GEO-105
category: 08-forest-soils
priority: P1
---

# GEO-105 — Litière fragmentée

**EN** Fragmented forest litter (alias de production). **Type** matériau/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Restes organiques partiellement décomposés.
- **Usage** Horizon organique de forêt.
- **Parent, composants ou comparateurs** Dérive GEO-103/GEO-104 vers fraction organique GEO-106.
- **Fiches liées** [GEO-103 Litière feuillue fraîche](../../08-forest-soils/GEO-103-fresh-broadleaf-litter/README.md) · [GEO-104 Litière d'aiguilles](../../08-forest-soils/GEO-104-conifer-needle-litter/README.md) · [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md)

## Diagnostic et échelle

Restes organiques reconnaissables en partie selon degré de décomposition et classification. Ne pas assimiler fines organiques à sable ou roche.

- **Échelle de production** Éprouvette 1 × 1 m, fragments cibles 2–35 mm selon sources d’organes. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher horizon OF de l’étude de site et macro des fragments feuilles/brindilles avec mesure de taille et humidité.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer miettes, nervures cassées et fragments fibreux selon témoin, conserver réseau de vides. Transition en coupe O supérieur vers partie plus fine.
- **PBR, UV et bake** Bake détail de fragments et matériau fin sans ombres peintes. Moduler détails selon degré de décomposition, état humide séparé.
- **Variantes** Poches dominées par feuille ou aiguille, débris d’écorce localisés si source GEO-150.

## Implantation, états et rendu Unity

- **Placement** Sous-bois avec apport réel des feuilles/aiguilles correspondantes. À la bordure, transition sinueuse et mélange avec terre.
- **Représentation et collisions** Patch proche avec quelques vrais fragments, texture lointaine et collider terrain. Vérifier tri et stabilité des fins détails.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser terre brune 'bruit' et feuille verte entière. Comparer quantités de tissus encore lisibles au témoin.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)
- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)

Pour engager cette production, utiliser le [prompt de GEO-105](PROMPT.md).
