---
id: GEO-125
category: 09-paths
priority: P2
---

# GEO-125 — Sentier à empreintes anciennes

**EN** Trail with weathered footprints (alias de production). **Type** surface/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Microreliefs non répétitifs, sans mécanique de suivi.
- **Usage** Option si fréquentation plausible.
- **Parent, composants ou comparateurs** GEO-117 ou GEO-124 selon substrat et histoire du lieu.
- **Fiches liées** [GEO-117 Sentier de terre tassée](../../09-paths/GEO-117-compacted-earth-trail/README.md) · [GEO-124 Sentier boueux](../../09-paths/GEO-124-muddy-trail/README.md)

## Diagnostic et échelle

Des empreintes s’émoussent selon substrat, pluie, trafic et âge. La trace ancienne est un microrelief discret et dépend d’une fréquentation plausible du monde.

- **Échelle de production** Coupon 2 × 1,45 m, traces cibles 0,20–0,29 m si empreintes humaines retenues. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher traces érodées aux dimensions connues sur sol semblable. Documenter forme du bord, perte de relief et orientation du trajet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer empreintes partielles variées par déformation locale ou bake, enfoncement non répétitif. Casser la continuité d’empreintes sur sol plus dur.
- **PBR, UV et bake** Height et normal à amplitude faible mesurée, Base Color atténuée. Pas de brillance isolée en signature d’empreinte sauf humidité observée.
- **Variantes** Une paire de traces incomplètes et une lacune érodée, éclairage comparable.

## Implantation, états et rendu Unity

- **Placement** Option activée uniquement selon fréquentation décidée. Famille de pas distincts, espacement et effacement plausibles.
- **Représentation et collisions** Patch ou decal à coût mesuré, terrain collision identique. Aucun système dynamique de suivi demandé.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter tampon dupliqué, code de gameplay ou empreintes trop profondes. Tester disparition à distance logique.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-22](../../../validation/scenarios.md#rg-22), [RG-26](../../../validation/scenarios.md#rg-26), [RG-33](../../../validation/scenarios.md#rg-33), [RG-37](../../../validation/scenarios.md#rg-37). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Structure, stratification, caractéristiques rédox et textures. Lire la table propre à la convention. Droits des figures selon crédit. [USDA NRCS — Field Book for Describing and Sampling Soils 4.0](../../../sources.md#nrcs-soil)
- Descripteurs de texture, structure, délimitations, pierres, racines et drainage. Vérifier droits des figures. [FAO — Guidelines for Soil Description](../../../sources.md#fao-soils)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-125](PROMPT.md).
