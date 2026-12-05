---
id: GEO-106
category: 08-forest-soils
priority: P1
---

# GEO-106 — Humus forestier sombre

**EN** Dark forest humus-rich surface (alias de production). **Type** matériau/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Matière organique fine mêlée au minéral selon profil.
- **Usage** Sous-bois, ne pas faire un noir uniforme.
- **Parent, composants ou comparateurs** Fraction organique fine et/ou horizon mêlé GEO-110 selon profil.
- **Fiches liées** [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md)

## Diagnostic et échelle

Humus sombre est une cible visuelle et ne nomme pas une forme d’humus formelle. Fraction fine, structure fragmentée, minérale mêlée et densité racinaire à vérifier.

- **Échelle de production** Éprouvette 1 × 1 m, couche visible cible 1–8 cm selon profil du témoin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photographier le plan et la coupe humide/sèche du profil, mesurer limite inférieure et présence de fragments ou racines.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire agrégats terreux irréguliers et quelques microfibres au-dessus d’un champ d’épaisseur. Conserver creux de tassement locaux.
- **PBR, UV et bake** Définir base sombre avec variations de valeur et roughness matrice/organique. Contraste minéral visible. Laisser les pores fins au bake.
- **Variantes** Sombre agrégé, humidité sous pied de rocher et litière fine réversible.

## Implantation, états et rendu Unity

- **Placement** Sous-bois sous couvert, transition litière et sol nu. Contrôler drainage, pas de noir ajouté par hypothèse de pH.
- **Représentation et collisions** Terrain Layer et patch de coupe si exposé. Collisions terrain, aliasing des alvéoles en marche.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à GEO-110 et GEO-138. Rejeter noir bouché, aplats sans agrégats et confusion tourbe.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-19](../../../validation/scenarios.md#rg-19), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-27](../../../validation/scenarios.md#rg-27). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Horizons O, A, E, B, C et R, notation génétique. Source à citer, droits des illustrations à vérifier. [FAO — Soil horizon designations](../../../sources.md#fao-horizons)
- Classification originale des formes d’humus et profils de référence. Article de 2018, droits de reproduction des figures à vérifier. [Zanella et al. — Humusica 1, article 3](../../../sources.md#humusica)

Pour former les mottes, les interstices et les appuis de l’humus physique, appliquer le [complément SOIL-002](../../../../../evoria-advanced-soil-earth-engineering/references/catalog/SOIL-002.md). Conserver GEO-106 comme référence de la source.

Pour engager cette production, utiliser le [prompt de GEO-106](PROMPT.md).
