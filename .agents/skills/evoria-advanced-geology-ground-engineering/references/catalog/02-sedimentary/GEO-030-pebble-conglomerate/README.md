---
id: GEO-030
category: 02-sedimentary
priority: P3
---

# GEO-030 — Conglomérat à galets

**EN** Pebble conglomerate (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Clastes arrondis enchâssés dans matrice consolidée.
- **Usage** Banc conglomératique, pas amas libre.
- **Parent, composants ou comparateurs** Clastes variés et ciment. Comparer GEO-031 et l’assemblage libre GEO-090.
- **Fiches liées** [GEO-031 Brèche sédimentaire](../../02-sedimentary/GEO-031-sedimentary-breccia/README.md) · [GEO-090 Lit de galets enchâssés](../../06-river-stones/GEO-090-embedded-pebble-bed/README.md)

## Diagnostic et échelle

Des clastes arrondis sont incorporés à une roche consolidée. La fraction, le mode de support et la distribution sont attestés par une coupe et non déduits d’un tapis fluvial.

- **Échelle de production** Témoin 0,40 × 0,27 × 0,24 m, clastes cibles 8–55 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Voir SW12 via la carte OU. Obtenir photo de clastes découpés et en relief, avec matrice et règle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire clastes arrondis non sphériques ancrés dans un volume de matrice. Fracturer ensemble et simuler le déchaussement sélectif des bords.
- **PBR, UV et bake** Masques de claste, ciment et pores, orientations et teintes cohérentes avec la provenance. Baker une tranche et une peau érodée.
- **Variantes** Forte proportion de clastes ou matrice plus lisible si les deux sont sourcées.

## Implantation, états et rendu Unity

- **Placement** Banc conglomératique validé. Employer ses clastes source comme palette des fragments libérés, indépendamment du lit mobile.
- **Représentation et collisions** Module ou témoin consolidé à collision continue. LOD garde grandes saillies, jamais collider par claste.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier absence de vides flottants au clay et distinguer clastes rondis d’une brèche. Contrôler la section sans faux halo.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-11](../../../validation/scenarios.md#rg-11), [RG-13](../../../validation/scenarios.md#rg-13). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Témoins localisés dont SW12 Basal polymict conglomerate, SW13 Layered microgabbro et un comparateur d’obsidienne. Consulter échelle et droits par objet. [Virtual Microscope, Open University — Carte des échantillons](../../../sources.md#ou-map)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)

Pour engager cette production, utiliser le [prompt de GEO-030](PROMPT.md).
