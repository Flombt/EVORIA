---
id: GEO-107
category: 08-forest-soils
priority: P2
---

# GEO-107 — Sol à humus de type mull

**EN** Mull humus form (alias de production). **Type** matériau/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Mélange organo-minéral et litière relativement peu épaisse selon site.
- **Usage** Forêt compatible, profil vérifié.
- **Parent, composants ou comparateurs** Interface GEO-103 et GEO-110 sur substrat compatible.
- **Fiches liées** [GEO-103 Litière feuillue fraîche](../../08-forest-soils/GEO-103-fresh-broadleaf-litter/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md)

## Diagnostic et échelle

Système d’humus avec incorporation organo-minérale et agrégats biogènes dans A selon Humusica. Épaisseur de litière et sous-forme exigent observation.

- **Échelle de production** Coupe témoin 0,70 × 0,50 m, épaisseurs à recopier d’un pédon relevé. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Relever un profil identifié mull et une macro des agrégats A, avec profondeur et litière fraîche visible. Corréler à Humusica.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire un profil d’A agrégé avec litière éventuelle mince et transition adaptée au pédon. Sculpter des racines fines comme sous-pièces.
- **PBR, UV et bake** Se séparer de la couleur canonique. Masquer agrégats, fragments et racines, UV de section inchangées sous mouillage.
- **Variantes** Un profil de référence et variante avec plus de litière saisonnière du même site documentée.

## Implantation, états et rendu Unity

- **Placement** Conditionner à activité de mélange biologique, couvert et sol mesurés. Un socle calcaire peut être compatible, cas non imposé.
- **Représentation et collisions** Livrer éprouvette de coupe démontable et Terrain Layer de surface utile. Collider de coupe global uniquement si accessible.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `preferred` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à moder et mor en coupe sur même profondeur. Différencier A organo-minéral et couche OH.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)

Pour engager cette production, utiliser le [prompt de GEO-107](PROMPT.md).
