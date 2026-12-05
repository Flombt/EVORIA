---
id: GEO-099
category: 07-gravel
priority: P1
---

# GEO-099 — Gravier mêlé au sable

**EN** Sand-matrix gravel (alias de production). **Type** granulat/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Tri granulométrique local, interstices.
- **Usage** Banc de rivière.
- **Parent, composants ou comparateurs** Matrice GEO-129/GEO-130 et fractions GEO-092–GEO-095.
- **Fiches liées** [GEO-092 Gravillon fin 4–8 mm](../../07-gravel/GEO-092-fine-gravel-4-8-mm/README.md) · [GEO-093 Gravillon moyen 8–16 mm](../../07-gravel/GEO-093-medium-gravel-8-16-mm/README.md) · [GEO-094 Gravier grossier 16–32 mm](../../07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md) · [GEO-095 Gravier très grossier 32–64 mm](../../07-gravel/GEO-095-very-coarse-gravel-32-64-mm/README.md) · [GEO-129 Sable grossier](../../10-sediments/GEO-129-coarse-sand/README.md) · [GEO-130 Sable fin](../../10-sediments/GEO-130-fine-sand/README.md)

## Diagnostic et échelle

Sable et gravier en mélange ou poches triées. La géométrie des interstices et petites bandes dépend du dépôt. Un banc fluvial sert d’analogue précis.

- **Échelle de production** Patch 1,1 × 0,80 m, sable 0,0625–<2 mm et b cible 5–35 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer photo USGS de banc sable-gravier, macro des interstices et plan des limites de zones avec réglet.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer matrice sableuse et petits chenaux d’inflexion, coloniser les interstices de clastes par plages plutôt qu’un bruit partout.
- **PBR, UV et bake** Appliquer surfaces multi-grains ancrées en mètres, filtre propre des normales et rugosité plus douce du sable humide selon preuve.
- **Variantes** Gravier dominant à fines protégées et lentilles sableuses avec rive irrégulière.

## Implantation, états et rendu Unity

- **Placement** Uniquement zones de dépôt appropriées, orientation de microformes selon site. Niveau d’eau et reflets fournis par fluides.
- **Représentation et collisions** Patch hybride à premier plan et Terre/Terrain Layer plus loin. Collider de surface, benchmark du mélange et de la couche humide.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vue du bord et au-dessus, vérifier tris locaux et pas de grain isolé au-dessus du sable.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Vue de banc sable-gravier, zone d’écoulement et dépôt. Droits fédéraux US usuels sous réserve du crédit local de la figure. [USGS Open-File Report 2018-1012 — Fig. 32](../../../sources.md#usgs-bars)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-099](PROMPT.md).
