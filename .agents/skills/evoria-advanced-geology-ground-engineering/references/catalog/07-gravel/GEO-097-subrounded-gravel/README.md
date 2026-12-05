---
id: GEO-097
category: 07-gravel
priority: P2
---

# GEO-097 — Gravier subarrondi

**EN** Subrounded gravel (alias de production). **Type** granulat/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Formes irrégulières aux coins usés.
- **Usage** Chemin naturel et alluvions.
- **Parent, composants ou comparateurs** Parent clastique du bassin, GEO-092/GEO-093/GEO-094 selon taille.
- **Fiches liées** [GEO-092 Gravillon fin 4–8 mm](../../07-gravel/GEO-092-fine-gravel-4-8-mm/README.md) · [GEO-093 Gravillon moyen 8–16 mm](../../07-gravel/GEO-093-medium-gravel-8-16-mm/README.md) · [GEO-094 Gravier grossier 16–32 mm](../../07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md)

## Diagnostic et échelle

Clastes dont les coins sont émoussés et les pans encore perceptibles. L’axe b et la rondeur varient indépendamment du tri du patch.

- **Échelle de production** b cible 6–35 mm, échantillon 0,70 × 0,50 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Obtenir gros plan sec et humide d’un lot classé par rondeur à réglet, et photo de banc d’origine.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Mélanger formes à rayons variables avec rares pans conservés. Ne faire aucune déformation périodique universelle.
- **PBR, UV et bake** Micro-normal plus douce aux coins, variations de teinte par parent séparées. Contrôler reflet mouillé et transitions d’échelle.
- **Variantes** Variante riche en clastes trapus et variante à plusieurs rapports d’axes selon lot témoin.

## Implantation, états et rendu Unity

- **Placement** Former amas du banc et du chemin remanié avec fines en interstice, sans transformer tous les clastes en sphères.
- **Représentation et collisions** Bake la plus petite fraction, meshes groupés proche, collision de surface continue.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer avec GEO-096 à granulométrie égale, éviter aspect gravier manufacturé et scintillement aléatoire.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-12](../../../validation/scenarios.md#rg-12), [RG-24](../../../validation/scenarios.md#rg-24), [RG-37](../../../validation/scenarios.md#rg-37). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Coûts et LOD](../../../unity/performance.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Protocole des axes a, b et c et du lit alluvial, site des Boston Mountains. Aucune transposition chiffrée automatique au biome. [USGS SIR 2025-5083 — Streambed Particle Size](../../../sources.md#usgs-river-axes)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-097](PROMPT.md).
