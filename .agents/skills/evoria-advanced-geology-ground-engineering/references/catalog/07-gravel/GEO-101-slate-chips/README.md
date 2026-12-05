---
id: GEO-101
category: 07-gravel
priority: P3
---

# GEO-101 — Éclats de schiste

**EN** Slate chips (alias de production). **Type** granulat/patch. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Fragments en plaquettes, orientation variable.
- **Usage** Talus schisteux alternatif.
- **Parent, composants ou comparateurs** GEO-043, possible GEO-041 si intitulé source dérivé documenté.
- **Fiches liées** [GEO-041 Micaschiste](../../03-metamorphic/GEO-041-mica-schist/README.md) · [GEO-043 Schiste ardoisier](../../03-metamorphic/GEO-043-slate/README.md)

## Diagnostic et échelle

Éclats en plaques aux tranches fines. Orientation des faces due au clivage et forme de patch liée au débit du talus.

- **Échelle de production** Éclats a 12–65 mm, b 7–32 mm, c 2–8 mm cibles. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre éclats de slate séparés avec épaisseur mesurée et talus en photo. Voir Leeds 14 pour la notion de clivage.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer un jeu de plaquettes cassées à bords irréguliers. Répartir familles de grandes faces parallèles seulement localement et garder des recouvrements plausibles.
- **PBR, UV et bake** UV de chant en mètres, réflectance orientée du matériau parent. Bake les plus petites délaminations.
- **Variantes** Amas orienté en bas de talus et bord diffus à axe diversement posé.

## Implantation, états et rendu Unity

- **Placement** Talus ardoisier ou apport local justifié. Assurer cohérence avec pendage voisin et appui de gravité.
- **Représentation et collisions** Mesh groupé et relief au loin, collider général. LOD1 protège chant rare et densité discrète.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `conditional` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter écailles rondes, pile de tuiles et aplatissement identique de chaque grain. Contrôler marche et ombres.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-12](../../../validation/scenarios.md#rg-12), [RG-35](../../../validation/scenarios.md#rg-35), [RG-37](../../../validation/scenarios.md#rg-37). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Lames dont Leeds 14 Slate, 15 Impure marble, 16 Oolitic limestone. Réemploi à vérifier. Les teintes en lumière polarisée renseignent l’identification plutôt que l’albédo. [University of Leeds et Open University — Leeds collection](../../../sources.md#ou-leeds)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)

Pour engager cette production, utiliser le [prompt de GEO-101](PROMPT.md).
