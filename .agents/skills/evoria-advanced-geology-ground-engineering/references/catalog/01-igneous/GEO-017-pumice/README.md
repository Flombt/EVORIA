---
id: GEO-017
category: 01-igneous
priority: P3
---

# GEO-017 — Pierre ponce

**EN** Pumice (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Porosité très élevée et parois fines, aspect léger.
- **Usage** Dépôts volcaniques compatibles.
- **Parent, composants ou comparateurs** Pyroclaste très vésiculaire. Comparer GEO-018.
- **Fiches liées** [GEO-018 Scorie volcanique](../../01-igneous/GEO-018-volcanic-scoria/README.md)

## Diagnostic et échelle

Texture vitreuse et poreuse d’un fragment de magma expansé. Parois parfois très minces, porosité connectée variable, cavités parfois étirées. La couleur et la flottabilité dépendent du spécimen et de son état.

- **Échelle de production** Témoin 0,17 × 0,13 × 0,09 m avec pores à plusieurs échelles à relever. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Rechercher macro de ponce et profil réel de parois dans la galerie USGS puis photo avec échelle. Contrôler orientation des tubes et fragments.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire une écume géométrique localement ouverte avec pores fusionnés et aspect fibreux seulement si attesté. Réparer les faces non voulues avant baking.
- **PBR, UV et bake** Conserver le contraste tonal en blanc studio. Masque normal poreux en profondeur faible, grandes ouvertures en vrai volume. Coloration sèche contrôlée en exposition neutre.
- **Variantes** Matrice clair crème et variant plus hétérogène avec vacuoles allongées.

## Implantation, états et rendu Unity

- **Placement** Dépôt pyroclastique ou collection dédiée. Toute flottaison éventuelle est une décision de gameplay et de physique sur données validées.
- **Représentation et collisions** LOD ferme la plus fine porosité intérieure, garde ouverture au contour. Collisions au niveau d’un support global si patch de clastes.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `preferred` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier en wireframe l’épaisseur des parois. Refuser l’éponge à trous réguliers et la réplique claire de GEO-018.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-09](../../../validation/scenarios.md#rg-09), [RG-10](../../../validation/scenarios.md#rg-10), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Banque d’observations géologiques. Chercher plan large, détail et spécimen identifié. Domaine public indiqué sauf mention contraire, confirmer le crédit du fichier. [USGS — Multimedia Gallery](../../../sources.md#usgs-gallery)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Ponce, scorie et vésicules, galerie légendée. Vérifier qui a produit chaque photo et son droit. [NPS — Pyroclasts and Pyroclastic Rocks](../../../sources.md#nps-pyroclasts)

Pour engager cette production, utiliser le [prompt de GEO-017](PROMPT.md).
