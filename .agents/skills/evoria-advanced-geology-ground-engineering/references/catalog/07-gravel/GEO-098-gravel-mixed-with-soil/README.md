---
id: GEO-098
category: 07-gravel
priority: P1
---

# GEO-098 — Gravier mélangé à terre

**EN** Gravel mixed with soil (alias de production). **Type** granulat/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains partiellement enfouis, matrice fine.
- **Usage** Sentier fréquenté.
- **Parent, composants ou comparateurs** GEO-092/GEO-094 et matrice GEO-110/GEO-117.
- **Fiches liées** [GEO-092 Gravillon fin 4–8 mm](../../07-gravel/GEO-092-fine-gravel-4-8-mm/README.md) · [GEO-094 Gravier grossier 16–32 mm](../../07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-117 Sentier de terre tassée](../../09-paths/GEO-117-compacted-earth-trail/README.md)

## Diagnostic et échelle

Clastes et fines constituent une surface mixte. Les fines maintiennent une partie des grains et leur tassement apparent dépend de l’usage observé.

- **Échelle de production** Patch 1,0 × 0,80 m, b cible 4–25 mm et fraction émergée variable. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre vue de travers d’un chemin naturel puis plan avec repère des pierres affleurantes et du sol nu.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Masquer la hauteur de la matrice et ensevelir des grains à profondeur variable, garder poche de pierre dégagée et transition litière.
- **PBR, UV et bake** Mélange de normal/height en espace commun, conserver fine matrice entre clastes. Tag gravier ou terre selon dominance du contact.
- **Variantes** Tassé à grains peu saillants, décompacté en bord et amincissement vers sol nu.

## Implantation, états et rendu Unity

- **Placement** Sentier fréquenté sur profil local, contraste du centre et des bords localisé. Réutiliser humidité et ombres du projet.
- **Représentation et collisions** Terrain Layer, patch proche en bord et test de pas. Aucun collider par claste, mesurer coutures et fréquence de détails.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Au ras, vérifier qu’aucun halo du gravier ne flotte au-dessus. Rejouer marche et humidité graduelle.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-37](../../../validation/scenarios.md#rg-37), [RG-38](../../../validation/scenarios.md#rg-38). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-098](PROMPT.md).
