---
id: GEO-121
category: 09-paths
priority: P1
---

# GEO-121 — Sentier à racines apparentes

**EN** Trail with exposed roots (alias de production). **Type** surface/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Racines indépendantes, terre érodée entre elles.
- **Usage** Sous-bois, raccord Skill arbres.
- **Parent, composants ou comparateurs** Arbre source, GEO-110/GEO-117 et éventuel appui rocheux GEO-074.
- **Fiches liées** [GEO-074 Bloc sous racines](../../05-forest-boulders/GEO-074-root-contact-boulder/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-117 Sentier de terre tassée](../../09-paths/GEO-117-compacted-earth-trail/README.md)

## Diagnostic et échelle

Le départ et le trajet d’une racine émergente dépendent de l’arbre et d’une vraie variation de couverture du sol. Terre érodée entre fûts et racines exposées.

- **Échelle de production** Coupon 3,0 × 2,0 m, cotes des racines héritées de l’arbre et du contrôleur. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Documenter racines en contexte, plan vers le collet et profil tangent avec échelle du passage.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Former ravinement du sol autour de racines externes, communiquer courbes de surface et exclusions au skill arbres. Séparer chaque pièce livrable.
- **PBR, UV et bake** Terre érodée et litière en masques, écorce depuis parent arbre. Éviter double AO et normal de peau étirée au contact.
- **Variantes** Racine de travers et racine oblique contournée avec deux bords distincts.

## Implantation, états et rendu Unity

- **Placement** Sous-bois, aligner la racine sur son arbre et les appuis du chemin. Garder les marges de chemin praticables si le trajet l’exige.
- **Représentation et collisions** Collider de terrain et proxy des grosses racines si test contrôleur. Tag au contact effectif, pas de fusion rigide des racines et du sol.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Masquer l’arbre et vérifier volumes, intersections et continuité de la terre. Tester passage caméra et état de pluie.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-16](../../../validation/scenarios.md#rg-16), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-36](../../../validation/scenarios.md#rg-36), [RG-38](../../../validation/scenarios.md#rg-38). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)
- Vue de rigoles et racines exposées, comparateur d’érosion. Vérifier le crédit des photos. [NPS — Whitebark Pine Conservation Program, 2022 report, Crater Lake](../../../sources.md#nps-roots)

Pour engager cette production, utiliser le [prompt de GEO-121](PROMPT.md).
