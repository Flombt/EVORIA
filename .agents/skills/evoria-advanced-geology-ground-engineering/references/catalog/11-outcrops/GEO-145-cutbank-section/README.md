---
id: GEO-145
category: 11-outcrops
priority: P1
---

# GEO-145 — Berge érodée en coupe

**EN** Cutbank section (alias de production). **Type** module terrain. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Horizons et racines, sous-cavage local plausible.
- **Usage** Rivière et bassin.
- **Parent, composants ou comparateurs** GEO-110 et B/C GEO-112–113 si présents, dépôts GEO-131, GEO-137 et racines du skill arbre.
- **Fiches liées** [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-112 Horizon B d'accumulation ou transformation](../../08-forest-soils/GEO-112-b-horizon-of-accumulation-or-alteration/README.md) · [GEO-113 Horizon C altéré](../../08-forest-soils/GEO-113-weathered-c-horizon/README.md) · [GEO-131 Limon alluvial](../../10-sediments/GEO-131-alluvial-silt-deposit/README.md) · [GEO-137 Dépôt de crue à débris](../../10-sediments/GEO-137-flood-debris-deposit/README.md)

## Diagnostic et échelle

Érosion de rive expose les matériaux. Les horizons peuvent manquer ou être tronqués. Dépôt stratifié et horizon pédologique ont des diagnostics différents. Sous-cavage possible.

- **Échelle de production** Module 3,0 × 1,5 × 1,0 m, profondeurs/horizons repris du pédon. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Utiliser photos USGS de berge érodée et coupe de vrai profil avec limites, organe racinaire et échelle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Dessiner couches à leur épaisseur relevée, sculpter ruptures et sous-cavage local, racines indépendantes par attaches sur vraie géométrie.
- **PBR, UV et bake** Masques d’horizons et grains à échelle correcte. Fusion de normales au terrain. Humidité de pied séparée des couleurs pédologiques.
- **Variantes** Coupe nette et berge plus effondrée, jonction latérale à pente progressive.

## Implantation, états et rendu Unity

- **Placement** Relier à la rive, altitudes d’eau et terrain aval. Ne pas étendre le modèle de coupe au sous-sol non visible.
- **Représentation et collisions** Module local en mesh, collider sur zones accessibles, pas de ‘toit’ collision qui bouche un passage, pas de collider par racine fine.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier épaisseurs, origine des unités et racines non traversantes. Tester niveau d’eau et vue de travers au rasant.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-16](../../../validation/scenarios.md#rg-16), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Horizons O, A, E, B, C et R, notation génétique. Source à citer, droits des illustrations à vérifier. [FAO — Soil horizon designations](../../../sources.md#fao-horizons)
- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Photos authentiques de banc, radier et berge érodée. Captures 178, 180 et 188 comme pistes. Vérifier légende, crédit et échelle de chaque fichier. [USGS Data Series 947 — Photos River Walk-Through](../../../sources.md#usgs-banks)
- Vue de rigoles et racines exposées, comparateur d’érosion. Vérifier le crédit des photos. [NPS — Whitebark Pine Conservation Program, 2022 report, Crater Lake](../../../sources.md#nps-roots)

Pour engager cette production, utiliser le [prompt de GEO-145](PROMPT.md).
