---
id: GEO-150
category: 12-microhabitats
priority: P1
---

# GEO-150 — Sol mêlé de brindilles et fragments d'écorce

**EN** Forest floor with twigs and bark fragments (alias de production). **Type** assemblage. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Débris modulaires et matrice de litière.
- **Usage** Sous-bois, Skill arbres.
- **Parent, composants ou comparateurs** Matrice GEO-105/GEO-106 et matériaux de bois/écorce des arbres.
- **Fiches liées** [GEO-105 Litière fragmentée](../../08-forest-soils/GEO-105-fragmented-forest-litter/README.md) · [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md)

## Diagnostic et échelle

Débris ligneux fragmentés au contact de litière. Écorce, surfaces fraîches et surfaces décomposées varient avec essence et stade. Disponibilité liée à couvert et microhabitat.

- **Échelle de production** Patch 1,2 × 1 m, débris cibles 2–18 cm selon essence et observation. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher photo de litière à débris avec essence documentée, macro et règle. Comparer brindilles en bout et lambeaux d’écorce.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Composer modules de fragments avec tranches plausibles et petites courbures. Instancier de manière stable et enterrer partiellement au contact.
- **PBR, UV et bake** Réutiliser matériaux bois/écorce suivant lot, masque de dégradation et normal d’extrémité. Garder ombres réelles des plus gros fragments.
- **Variantes** Mélange de brindilles et poches d’écorce dominantes, version lisière à débris espacés.

## Implantation, états et rendu Unity

- **Placement** Sous-bois et pied d’arbres, accumulations dans creux et abri. Traitement flore des feuilles et colonisations éventuelles.
- **Représentation et collisions** Atlas/instancing par lot. Collider terrain sauf obstacle ligneux de taille effectivement nécessaire, mesurer bakes et alpha éventuel.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à GEO-105, vérifier contacts, échelle botanique et retirabilité des morceaux indépendants.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-16](../../../validation/scenarios.md#rg-16), [RG-19](../../../validation/scenarios.md#rg-19), [RG-21](../../../validation/scenarios.md#rg-21), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)

Pour engager cette production, utiliser le [prompt de GEO-150](PROMPT.md).
