---
id: GEO-049
category: 03-metamorphic
priority: P3
---

# GEO-049 — Cornéenne

**EN** Hornfels (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Roche compacte à grains fins, métamorphisme de contact.
- **Usage** Auréole de contact documentée.
- **Parent, composants ou comparateurs** Métamorphisme de contact, protolithe documenté éventuellement GEO-033.
- **Fiches liées** [GEO-033 Argilite](../../02-sedimentary/GEO-033-argillite/README.md)

## Diagnostic et échelle

La cornéenne est une roche métamorphique de contact généralement compacte et à grain fin. Des taches ou reliques du protolithe peuvent apparaître si l’auréole le montre.

- **Échelle de production** Témoin 0,21 × 0,15 × 0,10 m avec transition de grain selon auréole. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher échantillon hornfels et coupe de l’auréole avec encaissant. Cadrer cassure fraîche et éventuelles taches au réglet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Bloquer une masse résistante peu fissile dans le témoin choisi, quelques cassures vives et un gradient textural seulement pour contact attesté.
- **PBR, UV et bake** Normal fine et masque tache local si présent. Conserver réponse distincte de l’encaissant et vérifier le bake du gradient à plusieurs échelles.
- **Variantes** Massive fine, variante tachetée et test d’encaissant si documenté.

## Implantation, états et rendu Unity

- **Placement** Réserver à l’auréole cartographiée, à l’échantillon laboratoire ou fragment local lié. Pas de volume autour d’un granite choisi sans preuve.
- **Représentation et collisions** Matériau témoin et éventuellement coupe de contact. LOD simplifie microtexture, collider du module global.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `conditional` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer argilite et cornéenne sans inventer des minéraux. L’origine de contact doit figurer dans le profil.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-03](../../../validation/scenarios.md#rg-03), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Carte et notices pour un analogue de site français. Lire feuille, échelle et formation avant de rapprocher deux lithologies. Droits de chaque donnée et fond à vérifier. [BRGM — InfoTerre](../../../sources.md#brgm-geology)

Pour engager cette production, utiliser le [prompt de GEO-049](PROMPT.md).
