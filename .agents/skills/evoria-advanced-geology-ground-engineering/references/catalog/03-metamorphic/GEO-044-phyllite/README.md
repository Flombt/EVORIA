---
id: GEO-044
category: 03-metamorphic
priority: P3
---

# GEO-044 — Phyllade

**EN** Phyllite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Foliation fine et léger lustre soyeux.
- **Usage** Massif métamorphique compatible.
- **Parent, composants ou comparateurs** Métamorphite fine foliée. Comparer GEO-043 et GEO-041.
- **Fiches liées** [GEO-041 Micaschiste](../../03-metamorphic/GEO-041-mica-schist/README.md) · [GEO-043 Schiste ardoisier](../../03-metamorphic/GEO-043-slate/README.md)

## Diagnostic et échelle

Foliation fine avec lustre soyeux et ondulation possibles par minéraux très fins. Les micas individuels restent bien moins lisibles que sur le micaschiste usuel du catalogue.

- **Échelle de production** Témoin 0,23 × 0,16 × 0,07 m, ondulations cibles mm–cm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher phyllite identifiée, comparer même plan au diffus et en lumière rasante et prendre le chant avec réglet.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter ondulations longues peu amples et plis mineurs attestés. Casser les bords en feuillets fins irréguliers, éviter la répétition de lamelles.
- **PBR, UV et bake** Reflet doux localisé suivant tangente et courbure. Mips éviter scintillement. Bake petits plis, préserver ceux qui modifient l’angle de lumière.
- **Variantes** Plan satiné, zone ondulée et tranche cassée mate avec même composition apparente.

## Implantation, états et rendu Unity

- **Placement** Profil métamorphique faible degré compatible. Relier l’orientation aux surfaces de la même paroi.
- **Représentation et collisions** LOD garde les vagues principales, collider enveloppant si proche d’un chemin. Vérification en rotation de caméra.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Opposer l’aspect soyeux à l’ardoise et la taille de grain au micaschiste. Refuser brillance métallique.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-33](../../../validation/scenarios.md#rg-33). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Lames dont Leeds 14 Slate, 15 Impure marble, 16 Oolitic limestone. Réemploi à vérifier. Les teintes en lumière polarisée renseignent l’identification plutôt que l’albédo. [University of Leeds et Open University — Leeds collection](../../../sources.md#ou-leeds)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-044](PROMPT.md).
