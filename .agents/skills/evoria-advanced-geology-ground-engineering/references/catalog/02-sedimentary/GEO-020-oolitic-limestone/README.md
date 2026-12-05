---
id: GEO-020
category: 02-sedimentary
priority: P3
---

# GEO-020 — Calcaire oolithique

**EN** Oolitic limestone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Petits grains arrondis cimentés, motif à échelle correcte.
- **Usage** Affleurement sédimentaire documenté.
- **Parent, composants ou comparateurs** Calcaire à ooïdes et ciment, comparer GEO-019 et GEO-030.
- **Fiches liées** [GEO-019 Calcaire compact](../../02-sedimentary/GEO-019-compact-limestone/README.md) · [GEO-030 Conglomérat à galets](../../02-sedimentary/GEO-030-pebble-conglomerate/README.md)

## Diagnostic et échelle

Les ooïdes sont des grains à enveloppes concentriques autour d’un noyau. La roche peut montrer des ooïdes entiers ou coupés dans une matrice/ciment carbonaté.

- **Échelle de production** Témoin 0,16 × 0,12 × 0,08 m, ooïdes autour du mm sur témoin choisi. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Portland Stone Inmosthay, macro au réglet d’un grain coupé et vue altérée de la même provenance.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire un champ volumique de grains arrondis à tailles voisines, tranchés dans le même espace que le bloc. Réserver enveloppes aux coupes lisibles.
- **PBR, UV et bake** Bake micro-grains et contrastes entre coupe et grain arrondi. Garder la texture mate et les raccords d’arête au UV.
- **Variantes** Ciment très fermé et face partiellement déchaussée si le témoin l’atteste.

## Implantation, états et rendu Unity

- **Placement** Caler la patine sur affleurement oolithique documenté. Grains inclus, aucun scatter de billes libres.
- **Représentation et collisions** Matériau de roche et témoin. Mips contrôlés à distance pour éviter le moiré de points. Pas de collision par ooïde.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `preferred` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser les perles espacées et répétitives, les anneaux sur toutes les faces et le changement de diamètre entre vues.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-11](../../../validation/scenarios.md#rg-11). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Calcaire oolithique documenté, échantillon de formation précise. Réemploi à vérifier. [Virtual Microscope — Portland Stone, Inmosthay Quarry](../../../sources.md#ou-oolite)
- Lames dont Leeds 14 Slate, 15 Impure marble, 16 Oolitic limestone. Réemploi à vérifier. Les teintes en lumière polarisée renseignent l’identification plutôt que l’albédo. [University of Leeds et Open University — Leeds collection](../../../sources.md#ou-leeds)

Pour engager cette production, utiliser le [prompt de GEO-020](PROMPT.md).
