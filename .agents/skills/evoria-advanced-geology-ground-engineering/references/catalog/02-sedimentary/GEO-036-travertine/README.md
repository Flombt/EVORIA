---
id: GEO-036
category: 02-sedimentary
priority: P3
---

# GEO-036 — Travertin

**EN** Travertine (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Dépôts carbonatés laminés ou poreux selon contexte.
- **Usage** Résurgence carbonatée alternative, non synonyme universel du tuf.
- **Parent, composants ou comparateurs** Précipité carbonaté laminé ou poreux, comparer GEO-035.
- **Fiches liées** [GEO-035 Tuf calcaire](../../02-sedimentary/GEO-035-calcareous-tufa/README.md)

## Diagnostic et échelle

Le terme couvre des usages différents. Pour EVORIA, choisir un travertin de site avec lamines ou relief d’accrétion documentés et préciser la source d’eau et la lithification.

- **Échelle de production** Témoin 0,36 × 0,25 × 0,18 m, lamines et pores cibles de l’ordre mm–cm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** NPGallery Canary Spring comme exemple thermique, à compléter par coupe du site analogue choisi si la source est tempérée.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire couches d’accrétion qui épousent un relief et s’épaississent localement. Garder quelques cavités et terminaison interne dans un décrochement.
- **PBR, UV et bake** Aligner les UV au relief d’accrétion. Faire varier porosité et brillance par domaine, sans reflet d’eau peint. Masques secs/humides déclenchés par fournisseur.
- **Variantes** Coupe laminée compacte et variante à pores attestés en bord de dépôts.

## Implantation, états et rendu Unity

- **Placement** Profil de source carbonatée avec chimie appropriée. Les terrasses thermales restent propres à un site compatible.
- **Représentation et collisions** Module de substrat et matériau, LOD garde paliers, collider séparé du volume d’eau.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à GEO-035 dans le même studio. Écarter le modèle de terrasse si la résurgence sélectionnée n’en fournit aucune preuve.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-25](../../../validation/scenarios.md#rg-25), [RG-31](../../../validation/scenarios.md#rg-31). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Photo de précipité thermique en terrasses. Fiche NPGallery domaine public, conserver le crédit. Analogue de structure sur ce site uniquement. [NPS / Diane Renkin — Canary Spring, Mammoth Hot Springs](../../../sources.md#nps-travertine)
- Sources pétrifiantes observées, définitions de tuf et travertin et photos contextuelles. Droits des figures à vérifier. [NPWS — Irish Wildlife Manual 94, Petrifying Springs](../../../sources.md#npws-tufa)

Pour engager cette production, utiliser le [prompt de GEO-036](PROMPT.md).
