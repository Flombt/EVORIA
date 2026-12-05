---
id: GEO-090
category: 06-river-stones
priority: P1
---

# GEO-090 — Lit de galets enchâssés

**EN** Embedded pebble bed (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Clastes partiellement enfouis dans matrice.
- **Usage** Fond peu profond, patch modulaire.
- **Parent, composants ou comparateurs** GEO-077 et GEO-085, matrice GEO-099 ou GEO-134 suivant granulométrie.
- **Fiches liées** [GEO-077 Petit galet siliceux](../../06-river-stones/GEO-077-small-siliceous-pebble/README.md) · [GEO-085 Gros caillou de torrent](../../06-river-stones/GEO-085-coarse-torrent-cobble/README.md) · [GEO-099 Gravier mêlé au sable](../../07-gravel/GEO-099-sand-matrix-gravel/README.md) · [GEO-134 Dépôt mixte sable-gravier](../../10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md)

## Diagnostic et échelle

Clastes enchâssés dans un dépôt meuble, de moins en moins visibles en zones fines. La matrice soutient les contacts. À distinguer d’un conglomérat cimenté.

- **Échelle de production** Patch 1,2 × 1,0 m, clastes b 30–130 mm, émergence cible 20–60 % du petit axe. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher fond peu profond et bord exondé à réglet. Photo de coupe ou galet extrait pour comprendre niveau de support.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Établir couche de matrice continue, insérer et occlure les clastes par support. Étudier bords de tuiles en traversant deux patches.
- **PBR, UV et bake** Matières de gravier et fines sur base commune. Blending de normales avec masques de hauteur. Optique de l’eau externe.
- **Variantes** Cœur grossier et bord à fines, lit partiellement exondé avec même géométrie.

## Implantation, états et rendu Unity

- **Placement** Positionner en fond visible, donner repère source, profondeur et sélection de tailles selon zones fournies.
- **Représentation et collisions** Terrain Layer à distance, patch hybride au premier plan. Collider unifié de fond, aucun par claste.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Test à ras de l’eau et à l’air sec. Contrôler coutures, immersion et absence d’effets de ciment ou de pavage.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-13](../../../validation/scenarios.md#rg-13), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)

Pour engager cette production, utiliser le [prompt de GEO-090](PROMPT.md).
