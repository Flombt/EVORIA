---
id: GEO-021
category: 02-sedimentary
priority: P3
---

# GEO-021 — Calcaire coquillier

**EN** Shelly limestone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Fragments de coquilles et matrice, cassures distinctes.
- **Usage** Banc fossilifère documenté.
- **Parent, composants ou comparateurs** Calcaire bioclastique, matrice GEO-019 selon référence.
- **Fiches liées** [GEO-019 Calcaire compact](../../02-sedimentary/GEO-019-compact-limestone/README.md)

## Diagnostic et échelle

Fragments de coquille incluent arcs, bords cassés et coupes dans la matrice. L’orientation, le tri et les vides dépendent du banc, aucun taxon fossile déduit du motif seul.

- **Échelle de production** Témoin 0,24 × 0,17 × 0,10 m, fragments cibles 2–25 mm selon bioclastes choisis. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Alwalton Marble est un calcaire coquillier de référence. Isoler fragment, coupe et orientation dans banc avec échelle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Épaissir les morceaux de coquille, placer quelques coupes et disloquer les contours, sans étaler de coquilles entières dessus. Relier les fragments à un plan de dépôt si documenté.
- **PBR, UV et bake** Masques coquille/ciment/matrice. Normal des lamelles fines et occlusion des creux localisée. UV traversants aux ruptures et aucun reflet nacré systématique.
- **Variantes** Forte concentration de débris et niveau à fragments dispersés, avec même famille de coquilles attestées.

## Implantation, états et rendu Unity

- **Placement** Uniquement banc bioclastique sélectionné, pas d’incrustations sur chaque calcaire. Érosion peut dégager localement certaines coquilles.
- **Représentation et collisions** Conserver les déchaussements marquants au LOD. Collider continu au niveau du banc.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `preferred` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier que les sections de coquilles se lisent sur arête et que la roche reste consolidée au clay.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Calcaire coquillier de carrière. Le nom commercial et la famille pétrographique diffèrent ici. Réemploi à vérifier. [Virtual Microscope — Limestone, Alwalton Marble](../../../sources.md#ou-shell)

Pour engager cette production, utiliser le [prompt de GEO-021](PROMPT.md).
