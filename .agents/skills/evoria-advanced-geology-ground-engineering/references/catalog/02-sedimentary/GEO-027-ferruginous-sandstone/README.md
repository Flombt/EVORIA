---
id: GEO-027
category: 02-sedimentary
priority: P3
---

# GEO-027 — Grès ferrugineux

**EN** Ferruginous sandstone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Ciment ou patine riche en oxydes, teintes ocre irrégulières.
- **Usage** Banc gréseux documenté.
- **Parent, composants ou comparateurs** Grès de la famille GEO-026, pigment ou ciment ferrugineux documenté.
- **Fiches liées** [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md)

## Diagnostic et échelle

Des composés de fer peuvent colorer ciment et/ou peau d’oxydation. Les zonations de grès varient sans identifier à elles seules la composition. Les grains gardent une texture clastique.

- **Échelle de production** Témoin 0,22 × 0,15 × 0,10 m, grain cible 0,2–0,8 mm selon témoin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** SW11 et SW5 sont comparateurs d’oxydation et de cimentation. Chercher une traverse réellement ferrugineuse fraîche/altérée.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer un volume de grains cimentés. Distribuer bandes de ciment ocre ou front d’altération depuis une fissure seulement selon la coupe.
- **PBR, UV et bake** Séparer grain clair et masque ferro-local. Metallic reste diélectrique pour oxydes non métalliques choisis, normal suit la porosité du ciment.
- **Variantes** Peau colorée avec cœur plus clair, et ciment ocre en profondeur si l’observation autorise les deux.

## Implantation, états et rendu Unity

- **Placement** Banc documenté, ne pas peindre un chenal ocre automatique. Les taches de ruissellement sont un autre état GEO-151.
- **Représentation et collisions** LOD via grain au bake, slot unique si masques suffisants. Contrôler dérive orange en plein jour et ombre.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer matériau sec et mouillé à la même exposition et distinguer GEO-061, nodule, du ciment en volume.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10), [RG-26](../../../validation/scenarios.md#rg-26). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Cas d’oxydation de grès sur affleurement. Réemploi à vérifier. [Virtual Microscope — SW11 Fine sandstone](../../../sources.md#ou-fine)
- Grès à ciment décrit, cavités et fragments, collection Saltwells. Réemploi à vérifier. [Virtual Microscope — SW5 Deltaic sandstone](../../../sources.md#ou-delta)

Pour engager cette production, utiliser le [prompt de GEO-027](PROMPT.md).
