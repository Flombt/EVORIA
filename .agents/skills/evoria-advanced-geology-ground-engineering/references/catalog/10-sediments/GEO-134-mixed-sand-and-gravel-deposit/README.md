---
id: GEO-134
category: 10-sediments
priority: P1
---

# GEO-134 — Dépôt mixte sable-gravier

**EN** Mixed sand and gravel deposit (alias de production). **Type** dépôt/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains triés localement, proportions variables.
- **Usage** Banc alluvial.
- **Parent, composants ou comparateurs** GEO-099, GEO-129, GEO-130 et GEO-092–095, dépôt à l’échelle du banc.
- **Fiches liées** [GEO-092 Gravillon fin 4–8 mm](../../07-gravel/GEO-092-fine-gravel-4-8-mm/README.md) · [GEO-093 Gravillon moyen 8–16 mm](../../07-gravel/GEO-093-medium-gravel-8-16-mm/README.md) · [GEO-094 Gravier grossier 16–32 mm](../../07-gravel/GEO-094-coarse-gravel-16-32-mm/README.md) · [GEO-095 Gravier très grossier 32–64 mm](../../07-gravel/GEO-095-very-coarse-gravel-32-64-mm/README.md) · [GEO-099 Gravier mêlé au sable](../../07-gravel/GEO-099-sand-matrix-gravel/README.md) · [GEO-129 Sable grossier](../../10-sediments/GEO-129-coarse-sand/README.md) · [GEO-130 Sable fin](../../10-sediments/GEO-130-fine-sand/README.md)

## Diagnostic et échelle

Tri local et variations de proportions entre poches, bancs et creux suivant un événement et des zones de courant. Modéliser l’architecture du dépôt au-delà d’un mélange de couleur.

- **Échelle de production** Patch 1,8 × 1,2 m, sable 0,0625–<2 mm et gravier b cibles 4–45 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Utiliser fig. 32 USGS et un relevé de granulométrie par sous-zone, vues de bord et plan avec échelle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Tracer lobes du banc, alternance de matrice sableuse et taches de clastes, sections de bord raccordables. Conserver de vrais contacts.
- **PBR, UV et bake** Matières sable/gravier raccordées à la même densité. Bake matrice et ombres locales en AO matérielle seulement. UV suivent l’emprise du banc.
- **Variantes** Lobe sableux, tache grossière et transition modulaire en rive.

## Implantation, états et rendu Unity

- **Placement** Banc alluvial du même profil, position lié au champ de dépôt et non au bruit de la rivière entière. Variante exondée testée.
- **Représentation et collisions** Rendu hybride via layer, petites instances en cellules, collider de fond unifié. Benchmark du tri et densité centre/bord.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Valider carte tri en plan, continuité au lit et absence de motifs périodiques ou grains flottants.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-12](../../../validation/scenarios.md#rg-12), [RG-13](../../../validation/scenarios.md#rg-13), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Vue de banc sable-gravier, zone d’écoulement et dépôt. Droits fédéraux US usuels sous réserve du crédit local de la figure. [USGS Open-File Report 2018-1012 — Fig. 32](../../../sources.md#usgs-bars)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)

Pour engager cette production, utiliser le [prompt de GEO-134](PROMPT.md).
