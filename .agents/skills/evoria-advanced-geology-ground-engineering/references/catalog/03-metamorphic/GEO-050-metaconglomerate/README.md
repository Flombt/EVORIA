---
id: GEO-050
category: 03-metamorphic
priority: P3
---

# GEO-050 — Métaconglomérat

**EN** Metaconglomerate (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Clastes déformés et matrice recristallisée selon référence.
- **Usage** Banc métamorphique documenté.
- **Parent, composants ou comparateurs** Ancien conglomérat GEO-030 métamorphisé selon historique local.
- **Fiches liées** [GEO-030 Conglomérat à galets](../../02-sedimentary/GEO-030-pebble-conglomerate/README.md)

## Diagnostic et échelle

Des clastes peuvent être aplatis, étirés ou orientés avec la fabrique recristallisée. La nature du protolithe et l’intensité de déformation reposent sur le témoin.

- **Échelle de production** Témoin 0,38 × 0,25 × 0,18 m, clastes cibles 10–70 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prévoir deux plans de coupe et un avant/après de comparaison avec conglomérat non déformé. Inclure échelle intermédiaire des clastes.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Appliquer la même déformation aux clastes et à la matrice porteuse, varier l’intensité par domaines. Recouper en roche consolidée.
- **PBR, UV et bake** Masques de clastes déformés, rugosité de matrice recristallisée et détail orienté. Continuité échardes-clefs au bake.
- **Variantes** Deux coupes d’un bloc et un faciès moins déformé si source locale.

## Implantation, états et rendu Unity

- **Placement** Unité métamorphique comprenant le banc correspondant. Aligner fabrique des modules, laisser les blocs libres suivant appuis.
- **Représentation et collisions** Collider continu et LOD préserve les grandes inclusions. Vérifier qualité des coutures du matériau orienté.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser la compression uniforme d’une texture de galets. Comparer dimensions a,b,c aux deux coupes et à GEO-030.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-13](../../../validation/scenarios.md#rg-13). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-050](PROMPT.md).
