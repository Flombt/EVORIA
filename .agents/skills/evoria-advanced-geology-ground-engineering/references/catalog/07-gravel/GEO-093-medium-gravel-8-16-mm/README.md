---
id: GEO-093
category: 07-gravel
priority: P1
---

# GEO-093 — Gravillon moyen 8–16 mm

**EN** Medium gravel 8–16 mm (alias de production). **Type** granulat/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Angles ou arrondi selon provenance.
- **Usage** Sentier et lisière.
- **Parent, composants ou comparateurs** GEO-096 ou GEO-097 pour origine/forme, matrice adaptée.
- **Fiches liées** [GEO-096 Gravier anguleux local](../../07-gravel/GEO-096-local-angular-gravel/README.md) · [GEO-097 Gravier subarrondi](../../07-gravel/GEO-097-subrounded-gravel/README.md)

## Diagnostic et échelle

L’angle ou le rond suit la provenance. Une cassure locale peut conserver des arêtes alors qu’un dépôt remanié les arrondit.

- **Échelle de production** b 8–<16 mm dans pebbles, patch 0,75 × 0,55 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer éclats et gravier de banc d’une même fraction à l’échelle. Relever rapport grain-matrice.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter deux distributions de formes sans interchanger les couches. Utiliser multi-échelle et variations d’enfouissement par cellule.
- **PBR, UV et bake** Coupler patine et arêtes au parent, bake contraste de grains sans remplir tous les espaces d’AO. Vérifier la normal à ras du sol.
- **Variantes** Faciès anguleux, subarrondi et patch de bord avec matrice graduelle.

## Implantation, états et rendu Unity

- **Placement** Mélanger sur indices de provenance et respecter lisière imbriquée. La classe est réservée à la densité prévue dans le profil.
- **Représentation et collisions** Quelques instances groupées à proximité, matériau au loin. Aucun collider par grain, mesurer effet de la transition sur pixels.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier stabilité des contours au passage LOD, axes b et différenciation des deux origines.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)

Pour engager cette production, utiliser le [prompt de GEO-093](PROMPT.md).
