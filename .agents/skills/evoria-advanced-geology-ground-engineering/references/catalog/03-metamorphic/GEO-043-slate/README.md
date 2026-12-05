---
id: GEO-043
category: 03-metamorphic
priority: P3
---

# GEO-043 — Schiste ardoisier

**EN** Slate (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Clivage en plaques fines, surface mate.
- **Usage** Talus et éclats si socle adapté.
- **Parent, composants ou comparateurs** Roche fine métamorphique à clivage ardoisier, matière GEO-101.
- **Fiches liées** [GEO-101 Éclats de schiste](../../07-gravel/GEO-101-slate-chips/README.md)

## Diagnostic et échelle

Un clivage pénétratif peut recouper le litage originel et favoriser des plaques fines. Le plan de clivage ne demande ni stratification visible ni déchirures aléatoires.

- **Échelle de production** Témoin 0,25 × 0,17 × 0,04 m, plaques et éclats de différents rapports d’axes. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer Leeds 14 et un lot de plaques fraîches/altérées au réglet. Repérer le lit éventuel sans le confondre avec clivage.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer plaques issues de plans voisins, casser irrégulièrement leur pourtour et marquer quelques délaminations courtes. Ajouter la variation de tranche en géométrie.
- **PBR, UV et bake** Matière fine mate claire ou sombre selon témoin. Normal directionnelle discrète. Rotations UV liées au clivage, contrôle du contraste humide.
- **Variantes** Plaque nette, plaque avec bord effrité et pile basse dissymétrique.

## Implantation, états et rendu Unity

- **Placement** En place, garder le champ de clivage. En talus, conserver familles d’orientation et épaisseurs sans empiler comme une pile de tuiles.
- **Représentation et collisions** LOD garde le chant mince et les décollements majeurs. Collider simplifié pour dalle praticable, aucun par éclat.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `preferred` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Inspecter chant et clivage oblique si litage présent. Refuser un galet aplati arrondi à la place du débit.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Lames dont Leeds 14 Slate, 15 Impure marble, 16 Oolitic limestone. Réemploi à vérifier. Les teintes en lumière polarisée renseignent l’identification plutôt que l’albédo. [University of Leeds et Open University — Leeds collection](../../../sources.md#ou-leeds)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-043](PROMPT.md).
