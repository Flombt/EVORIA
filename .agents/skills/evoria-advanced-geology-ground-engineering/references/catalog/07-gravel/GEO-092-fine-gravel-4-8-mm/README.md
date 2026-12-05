---
id: GEO-092
category: 07-gravel
priority: P1
---

# GEO-092 — Gravillon fin 4–8 mm

**EN** Fine gravel 4–8 mm (alias de production). **Type** granulat/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Mélange de grains et vides, proportions réalistes.
- **Usage** Sentier naturel.
- **Parent, composants ou comparateurs** GEO-001/GEO-051 ou parent de sentier, matrice GEO-117.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md) · [GEO-117 Sentier de terre tassée](../../09-paths/GEO-117-compacted-earth-trail/README.md)

## Diagnostic et échelle

Petits clastes individuels et vides peu profonds, appuis avec proportion de fines variable. L’axe b détermine la classe de travail.

- **Échelle de production** Subdivision catalogue dans pebbles Wentworth, b 4–<8 mm. Patch 0,60 × 0,60 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Macro d’une poignée, zénith à réglet puis vue du sol entre grains, humide séparément.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Générer trois familles de clastes asymétriques, distribuer avec espace minimum variable. Baker la hauteur des groupes et garder quelques grains d’arête au premier plan.
- **PBR, UV et bake** Sommet, flanc et interstices donnent des normales stables. Garder la taille du motif quand le matériau passe en tiling.
- **Variantes** Dense peu enterré, bord clairsemé et taches appuyées dans fines.

## Implantation, états et rendu Unity

- **Placement** Taches d’accumulation et bord d’éclaircie du chemin, variation de densité couplée à la terre.
- **Représentation et collisions** Terrain Layer ou patch léger, collision du terrain. Vérifier mémoire et mips face aux meshes de groupe.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Compter classes au réglet et regarder le bord. Écarter espacement de grille et normal dominante après transition.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-12](../../../validation/scenarios.md#rg-12), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)

Pour engager cette production, utiliser le [prompt de GEO-092](PROMPT.md).
