---
id: GEO-010
category: 01-igneous
priority: P3
---

# GEO-010 — Basalte compact

**EN** Compact basalt (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Masse sombre à grains peu visibles ; fractures et patine.
- **Usage** Terrain volcanique alternatif.
- **Parent, composants ou comparateurs** Volcanite mafique, compagnon GEO-011 et contraste GEO-015.
- **Fiches liées** [GEO-011 Basalte vacuolaire](../../01-igneous/GEO-011-vesicular-basalt/README.md) · [GEO-015 Dolérite](../../01-igneous/GEO-015-dolerite-diabase/README.md)

## Diagnostic et échelle

Lave basaltique à matrice fine, localement quelques microcristaux ou phénocristaux attestés. Un échantillon compact comporte peu de cavités visibles. Joints de refroidissement variables suivant l’affleurement.

- **Échelle de production** Témoin 0,22 × 0,16 × 0,12 m, relief grain natif fin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Sélectionner un basalte compact de la collection OU. Prendre trois faces et contrôler la texture mate de la patine avec lumière oblique.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Partir d’une masse avec rupture irrégulière mate et quelques éclats. Modéliser des joints seulement si visibles sur l’échantillon, avec terminaisons plausibles.
- **PBR, UV et bake** Normal fine et faible contraste d’albédo. Attacher petites zones de patine oxydée aux faces exposées et conserver le noir détaillé en diffuse.
- **Variantes** Face fraîche, surface patinée et arête cassée au contact des deux.

## Implantation, états et rendu Unity

- **Placement** Coulée ou fragments provenant d’un faciès compact identifié. En zone de rivière volcanique, GEO-084 conserve la texture sous abrasion.
- **Représentation et collisions** LOD1 garde la forme des joints principaux. Matériau diélectrique opaque et proxy de collision lié au bloc d’usage.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `preferred` · mafic-intrusion = `alternate` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter grains grossiers de gabbro, trou répétitif et colonne hexagonale universelle. Comparer GEO-011 sous lumière rasante.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10), [RG-33](../../../validation/scenarios.md#rg-33). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Collection de témoins basaltiques, dont S339 01. Lire la notice de l’échantillon choisi avant de transférer texture ou minéraux. Réemploi des médias à vérifier. [Open University — S339 01 Basalt et collection OU](../../../sources.md#ou-basalt)

Pour engager cette production, utiliser le [prompt de GEO-010](PROMPT.md).
