---
id: GEO-123
category: 09-paths
priority: P1
---

# GEO-123 — Sentier à ornière de ruissellement

**EN** Runoff-rilled trail (alias de production). **Type** surface/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Petites rigoles orientées selon pente.
- **Usage** Chemin humide.
- **Parent, composants ou comparateurs** GEO-117/GEO-118 et dépôts GEO-131/GEO-135 selon profil.
- **Fiches liées** [GEO-117 Sentier de terre tassée](../../09-paths/GEO-117-compacted-earth-trail/README.md) · [GEO-118 Sentier de terre meuble](../../09-paths/GEO-118-loose-earth-trail/README.md) · [GEO-131 Limon alluvial](../../10-sediments/GEO-131-alluvial-silt-deposit/README.md) · [GEO-135 Dépôt colluvial](../../10-sediments/GEO-135-colluvial-deposit/README.md)

## Diagnostic et échelle

Petites rigoles produites par concentration de ruissellement suivant pente et microrelief. Leur réseau peut se joindre ou se disperser autour d’un obstacle.

- **Échelle de production** Coupon 3,8 × 1,8 m, rigoles cibles 2–8 cm largeur et 1–3 cm profondeur. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre l’amont, l’aval et un profil transverse au réglet. Identifier début, dispersion et point de déversement.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Tracer le chemin de descente sur la surface, creuser des profils asymétriques et ajouter éventails fins aux sorties si plausibles.
- **PBR, UV et bake** Masque de sédiments et d’humidité lié aux creux, normal de faible profondeur avec positions de vrai relief pour grandes rigoles.
- **Variantes** Rigole unique et deux branches avec petits seuils documentés.

## Implantation, états et rendu Unity

- **Placement** Incorporer à topographie locale et au profil hydro. Vérifier qu’aucune portion affichée comme écoulement ne remonte le relief global.
- **Représentation et collisions** Terrain/patch en mesh lorsque la rigole exige relief, collision plane localement adaptée à la marche. Aucune spline eau jouée depuis la fiche.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Sonder altitude du thalweg et prendre vue au ras de la pente. Refuser incision de largeur et de profondeur constantes.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-22](../../../validation/scenarios.md#rg-22), [RG-23](../../../validation/scenarios.md#rg-23), [RG-26](../../../validation/scenarios.md#rg-26), [RG-36](../../../validation/scenarios.md#rg-36). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Vue de banc sable-gravier, zone d’écoulement et dépôt. Droits fédéraux US usuels sous réserve du crédit local de la figure. [USGS Open-File Report 2018-1012 — Fig. 32](../../../sources.md#usgs-bars)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)
- Vue de rigoles et racines exposées, comparateur d’érosion. Vérifier le crédit des photos. [NPS — Whitebark Pine Conservation Program, 2022 report, Crater Lake](../../../sources.md#nps-roots)

Pour engager cette production, utiliser le [prompt de GEO-123](PROMPT.md).
