---
id: GEO-018
category: 01-igneous
priority: P3
---

# GEO-018 — Scorie volcanique

**EN** Volcanic scoria (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Vacuoles irrégulières dans matrice sombre ou rougeâtre.
- **Usage** Dépôt volcanique, pas graviers génériques.
- **Parent, composants ou comparateurs** Fragment pyroclastique vacuolaire. Comparer GEO-017 et GEO-011.
- **Fiches liées** [GEO-011 Basalte vacuolaire](../../01-igneous/GEO-011-vesicular-basalt/README.md) · [GEO-017 Pierre ponce](../../01-igneous/GEO-017-pumice/README.md)

## Diagnostic et échelle

Scorie vacuolaire à parois généralement plus épaisses que la ponce de comparaison. Grains anguleux et oxydation rouge possibles. Bien différencier le claste de la coulée de basalte en place.

- **Échelle de production** Témoin 0,20 × 0,14 × 0,10 m, poches cibles 3–25 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Sélectionner une scorie sombre et une scorie oxydée nommées dans USGS, avec bord du même témoin et échelle.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer un claste cassé à arêtes inégales puis joindre des cavités asymétriques qui se recoupent. Garder du réseau porteur entre vides.
- **PBR, UV et bake** Matrice sombre ou teinte oxydée hétérogène suivant référence. Bake l’intérieur peu profond, garder ouvertures en volume. Limiter les scintillements dans les pores.
- **Variantes** Claste dense à cavités groupées, claste plus ouvert, état oxydé si le témoin le permet.

## Implantation, états et rendu Unity

- **Placement** Placer seulement dans une retombée ou dépôt volcanique autorisé. L’état humide remodèle le contraste sans produire un revêtement brillant général.
- **Représentation et collisions** Proxy de groupe si patch grossier, petite instance si lisible à l’écran. Transition LOD testée en lumière rasante.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `preferred` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser de remplir un sentier granitique avec cette scorie. Comparer épaisseur des parois et contours à GEO-017.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10), [RG-35](../../../validation/scenarios.md#rg-35), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Banque d’observations géologiques. Chercher plan large, détail et spécimen identifié. Domaine public indiqué sauf mention contraire, confirmer le crédit du fichier. [USGS — Multimedia Gallery](../../../sources.md#usgs-gallery)
- Ponce, scorie et vésicules, galerie légendée. Vérifier qui a produit chaque photo et son droit. [NPS — Pyroclasts and Pyroclastic Rocks](../../../sources.md#nps-pyroclasts)

Pour engager cette production, utiliser le [prompt de GEO-018](PROMPT.md).
