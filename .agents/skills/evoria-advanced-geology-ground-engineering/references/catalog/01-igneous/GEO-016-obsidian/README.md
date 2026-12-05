---
id: GEO-016
category: 01-igneous
priority: P3
---

# GEO-016 — Obsidienne

**EN** Obsidian (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Verre volcanique, fracture conchoïdale, arêtes et reflets localisés.
- **Usage** Collection volcanique uniquement.
- **Parent, composants ou comparateurs** Verre volcanique, contexte volcanique felsique selon spécimen.

## Diagnostic et échelle

Verre à cassure conchoïdale. Une face fraîche peut montrer des ondes et lancettes, tandis que les bords fins peuvent transmettre. L’altération casse l’uniformité du brillant.

- **Échelle de production** Témoin 0,16 × 0,10 × 0,06 m, éclats cibles 5–30 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Utiliser un spécimen obsidienne de la carte OU comme point de départ. Chercher une fracture fraîche et une micro de lèvre à l’échelle sous fond neutre.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter arques de rupture et contre-courbes avec nappes concaves. Donner de la vraie épaisseur aux éclats, bords fins dont l’usure demeure visible.
- **PBR, UV et bake** Rester diélectrique. Évaluer réflexion et transmission limitée seulement si la scène le révèle et tester une approximation opaque au loin. Bake les ondes fines par cage serrée.
- **Variantes** Éclat frais à bord fin et masse plus opaque patinée de la même provenance.

## Implantation, états et rendu Unity

- **Placement** Collection volcanique et clastes d’un gisement déclaré. Garder sédiment et humidité séparés sur les faces.
- **Représentation et collisions** Mesurer aliasing des bords au LOD. Collider enveloppe le volume, aucun collider par lamelle. Comparer coût atypique du matériau avec le repli opaque.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `preferred` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter un miroir uniforme, de l’émission et l’aspect plastique. Vérifier le profil des cassures en clay.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-09](../../../validation/scenarios.md#rg-09), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Témoins localisés dont SW12 Basal polymict conglomerate, SW13 Layered microgabbro et un comparateur d’obsidienne. Consulter échelle et droits par objet. [Virtual Microscope, Open University — Carte des échantillons](../../../sources.md#ou-map)
- Banque d’observations géologiques. Chercher plan large, détail et spécimen identifié. Domaine public indiqué sauf mention contraire, confirmer le crédit du fichier. [USGS — Multimedia Gallery](../../../sources.md#usgs-gallery)
- Exemple visuel Big Obsidian Flow et organisation des familles volcaniques. Vérifier chaque crédit. [NPS — Igneous Rocks](../../../sources.md#nps-igneous)

Pour engager cette production, utiliser le [prompt de GEO-016](PROMPT.md).
