---
id: GEO-130
category: 10-sediments
priority: P2
---

# GEO-130 — Sable fin

**EN** Fine sand (alias de production). **Type** dépôt/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Surface fine et relief de rides si pertinent.
- **Usage** Bassin calme et petites plages.
- **Parent, composants ou comparateurs** Fraction détritique du bassin, GEO-129/GEO-131 aux limites.
- **Fiches liées** [GEO-129 Sable grossier](../../10-sediments/GEO-129-coarse-sand/README.md) · [GEO-131 Limon alluvial](../../10-sediments/GEO-131-alluvial-silt-deposit/README.md)

## Diagnostic et échelle

Grain fin et relief de rides si transport et conditions de surface le justifient. Les rides peuvent être asymétriques ou plus symétriques selon le processus.

- **Échelle de production** Wentworth 0,125–<0,25 mm, coupon 0,90 × 0,70 m, rides cible 2–12 cm si témoin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher rides avec orientation de courant documentée, photo rasante au réglet et macro du lit fin, même plan au sec.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter rides interrompues localisées avec bifurcations rares et crêtes arrondies. Garder plages lisses entre elles. Baker grains fins.
- **PBR, UV et bake** Mips doux, height des rides séparée du micrograin. Moduler film humide au creux selon fournisseur, orientation UV cohérente avec rides.
- **Variantes** Surface calme lisse et variante avec rides observées au site choisi.

## Implantation, états et rendu Unity

- **Placement** Bassins peu profonds ou plages compatibles. Ne pas imposer rides dans toute zone calme ni déduire le courant d’une texture générée.
- **Représentation et collisions** Étendue Terrain Layer et patch de rides inspectables, collider de sol, benchmark LOD à ras.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer échelle et relief à GEO-129 et regarder sans eau puis immergé. Rejeter vagues répétées de même amplitude.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-11](../../../validation/scenarios.md#rg-11), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Vue de banc sable-gravier, zone d’écoulement et dépôt. Droits fédéraux US usuels sous réserve du crédit local de la figure. [USGS Open-File Report 2018-1012 — Fig. 32](../../../sources.md#usgs-bars)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-130](PROMPT.md).
