---
id: GEO-039
category: 03-metamorphic
priority: P3
---

# GEO-039 — Gneiss œillé

**EN** Augen gneiss (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Porphyroclastes en yeux entourés de foliation.
- **Usage** Affleurement gneissique documenté.
- **Parent, composants ou comparateurs** Gneiss à porphyroclastes, souvent feldspath GEO-054, relié à GEO-037.
- **Fiches liées** [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-054 Feldspath potassique](../../04-minerals-veins/GEO-054-potassium-feldspar-k-feldspar/README.md)

## Diagnostic et échelle

Les porphyroclastes restent en lentilles autour desquelles la foliation se dévie. La forme en œil dépend du plan de coupe et l’asymétrie n’est reprise que si observée.

- **Échelle de production** Témoin 0,28 × 0,20 × 0,13 m, yeux cibles 1–4 cm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher photo au réglet d’un œil avec queues et surfaces parallèles/perpendiculaires. Déterminer le minéral par référence, indépendamment de la couleur.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Déformer le champ de foliation autour de lentilles ellipsoïdales et créer leurs queues si attestées. Couper ensuite les volumes sur plusieurs faces.
- **PBR, UV et bake** Masque feldspath dans le volume, contraste grain-matrice et éclats mesurés. Densifier UV au voisinage des lentilles exposées.
- **Variantes** Coupe longitudinale à yeux ouverts, coupe transverse plus compacte et patine partielle.

## Implantation, états et rendu Unity

- **Placement** Employer dans unité gneissique portant ce faciès. Garder orientation cohérente au raccord et distinguer un galet abrasé.
- **Représentation et collisions** LOD garde taille et position des grands yeux et simplifie leurs queues de grain. Collider global du volume hôte.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser les yeux décoratifs dessinés sur une seule face. Comparer les coupes d’un même bloc.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-039](PROMPT.md).
