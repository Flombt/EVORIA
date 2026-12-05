---
id: GEO-029
category: 02-sedimentary
priority: P3
---

# GEO-029 — Grès à stratification oblique

**EN** Cross-bedded sandstone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Lamines obliques continues et recoupements.
- **Usage** Paroi ou bloc montrant les lits.
- **Parent, composants ou comparateurs** Grès cimenté GEO-026 ou GEO-028, organisé en faisceaux de lamines.
- **Fiches liées** [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-028 Grès arkosique](../../02-sedimentary/GEO-028-arkosic-sandstone/README.md)

## Diagnostic et échelle

Litage oblique formé par migration de formes de lit. Les faisceaux et surfaces de troncature ont des relations géométriques. Le pendage apparent change avec l’angle de coupe.

- **Échelle de production** Module témoin 0,80 × 0,45 × 0,35 m, lamines visibles à l’échelle mm–cm selon témoin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Utiliser SW7 pour le grain. Choisir un affleurement à stratification oblique GeoScenic et relever les directions sur deux faces avec échelle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire surfaces de dépôt inclinées courbes, troncatures et reprise par un second faisceau dans un champ 3D. Fracturer ensuite et garder les bouts.
- **PBR, UV et bake** Projeter UV et masques dans l’espace stratigraphique. Garder certains ressauts différenciés, bake les lamines fines et fusion par continuité spatiale.
- **Variantes** Faisceau simple, troncature composée et angle de bloc montrant deux coupes différentes.

## Implantation, états et rendu Unity

- **Placement** Modules raccordés dans le même repère. Rotation interdite pour découpler les lits d’un même banc sauf reblocage structurel.
- **Représentation et collisions** Mesh roche et matière. LOD1 garde troncature principale, collider simplifié pour la paroi. Tester raccord entre deux pièces.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `preferred` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter rayures identiques sur chaque face. Valider angle apparent et continuité entre modules.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-33](../../../validation/scenarios.md#rg-33). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Échantillon de la collection Saltwells avec lame. Réemploi à vérifier. [Virtual Microscope — SW7 Bedded sandstone](../../../sources.md#ou-sandstone)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-029](PROMPT.md).
