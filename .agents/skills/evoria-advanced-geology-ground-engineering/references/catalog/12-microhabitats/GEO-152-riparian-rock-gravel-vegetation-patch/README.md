---
id: GEO-152
category: 12-microhabitats
priority: P1
---

# GEO-152 — Patch de rive roche-gravier-végétation

**EN** Riparian rock-gravel-vegetation patch (alias de production). **Type** assemblage. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Transition graduelle et substrat stable.
- **Usage** Rivière, sans eau ni plantes figées dans le mesh.
- **Parent, composants ou comparateurs** GEO-086, GEO-090, GEO-094, GEO-134, terre GEO-110 et végétation de berge existante.
- **Fiches liées** [GEO-086 Bloc de rivière émoussé](../../06-river-stones/GEO-086-rounded-river-boulder/README.md) · [GEO-090 Lit de galets enchâssés](../../06-river-stones/GEO-090-embedded-pebble-bed/README.md) · [GEO-094 Gravier grossier 16–32 mm](../../07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-134 Dépôt mixte sable-gravier](../../10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md)

## Diagnostic et échelle

Transition latérale selon topographie, stabilité de substrat, niveau d’eau et affinités des espèces. Galets, matrice et plantes gardent un contact réel, avec bandes de densité irrégulières.

- **Échelle de production** Emprise cible 2,5 × 1,8 m, fraction b 4–45 mm et hauteur de rive à mesurer. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer berge USGS et analogue tempéré avec niveaux, section au réglet des clastes et identification de la flore partenaire.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Ébaucher trois zones raccordées, abri en pied de blocs, support de galets et poches de substrat. Publier masques de plantation séparés et échelle des fractions.
- **PBR, UV et bake** Partager matière minérale et sol, mélanger reliefs et états sur un datum commun. Réutiliser plantes et leurs matériaux, eau en scène à part.
- **Variantes** Bord en pente douce et variante à interruption par bloc, test avec eau et végétation désactivées indépendamment.

## Implantation, états et rendu Unity

- **Placement** Aligner niveau, courant, source de claste et choix d’espèces. Conserver une zone de variation de rive, état bas et haut testés.
- **Représentation et collisions** Patch hybride, cellules culling, terrain collision et proxy de gros blocs. Benchmark mixte avec tous fournisseurs disponibles ou fixtures déclarées.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Contrôler stabilité des raccords et de l’écologie quand niveau change, rejeter eau ou plantes figées dans le mesh et densité uniforme.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-17](../../../validation/scenarios.md#rg-17), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-39](../../../validation/scenarios.md#rg-39), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)

Pour engager cette production, utiliser le [prompt de GEO-152](PROMPT.md).
