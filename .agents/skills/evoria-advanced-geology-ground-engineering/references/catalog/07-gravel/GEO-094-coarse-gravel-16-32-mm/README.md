---
id: GEO-094
category: 07-gravel
priority: P1
---

# GEO-094 — Gravier grossier 16–32 mm

**EN** Coarse gravel 16–32 mm (alias de production). **Type** granulat/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Clastes distincts, contacts et ombres locales.
- **Usage** Berge et chemin érodé.
- **Parent, composants ou comparateurs** GEO-001, GEO-037 ou autre roche du bassin, liens GEO-089 GEO-134.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-089 Groupe de galets imbriqués](../../06-river-stones/GEO-089-imbricated-pebble-group/README.md) · [GEO-134 Dépôt mixte sable-gravier](../../10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md)

## Diagnostic et échelle

Les clastes grossiers ont des contacts visibles à faible angle, zones d’appui et ombres d’interstice. La taille observée se mesure sur b.

- **Échelle de production** b 16–<32 mm dans pebbles, patch 0,90 × 0,65 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Macro en travers d’un gravier grossier avec règle. Relever topographie de quelques contacts et dessous partiellement enfoncé.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Former une population irrégulière qui conserve masques d’enterrés. Travailler avec substrat sous-jacent dans le fichier, n’exporter que le patch utile.
- **PBR, UV et bake** Relief vrai pour les plus saillants, atlas de normal des éclats et matrice distincte. Pour un essai Unity demandé, observer la lumière de contact.
- **Variantes** Amas grossier ouvert et bord de gravier tassé à demi enfoui.

## Implantation, états et rendu Unity

- **Placement** Berges et creux érodés du chemin, répartition en amas discontinus et bords moins denses.
- **Représentation et collisions** Instances ou mesh groupé près, matériau plus loin, collider du sol. Mesurer ombres du lot et biais de transition.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Regarder contacts, taille, apparition des mips et absence de marche d’un patch.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-14](../../../validation/scenarios.md#rg-14), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-094](PROMPT.md).
