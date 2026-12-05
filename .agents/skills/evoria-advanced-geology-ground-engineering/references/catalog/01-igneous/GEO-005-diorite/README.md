---
id: GEO-005
category: 01-igneous
priority: P3
---

# GEO-005 — Diorite

**EN** Diorite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Aspect grenue poivre et sel, contraste des minéraux.
- **Usage** Intrusion distincte, pas mélange arbitraire.
- **Parent, composants ou comparateurs** Assemblage de plagioclase et minéraux mafiques selon le témoin, GEO-055.
- **Fiches liées** [GEO-055 Plagioclase](../../04-minerals-veins/GEO-055-plagioclase/README.md)

## Diagnostic et échelle

Roche intrusive grenue. La teinte poivre et sel vient d’une mosaïque de feldspaths et de silicates sombres, avec la composition à qualifier par le témoin.

- **Échelle de production** Témoin 0,20 × 0,14 × 0,11 m, domaines 2–7 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer S339 20 à S339 17. Prendre un éclat frais et un détail de grains foncés imbriqués avec repère.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer des grains clairs à faces partiellement droites et cristaux sombres irréguliers imbriqués. Garder des amas irréguliers et des joints indépendants.
- **PBR, UV et bake** Contraste de phase en Base Color, normal de relief limitée. Éviter les gradients aléatoires de metallic sur les minéraux foncés.
- **Variantes** Face fraîche contrastée et bord ancien plus diffus avec les mêmes volumes minéraux.

## Implantation, états et rendu Unity

- **Placement** Fournir au profil une intrusion distincte. Prévoir une poussière fine et pâle si attestée, avec masque de contact séparé.
- **Représentation et collisions** Échantillon et matériau dans HDRP/Lit. Filtrer la ponctuation au mip pour garder la valeur moyenne sans scintillement.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `alternate` · metamorphic-complex = `alternate` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser le bruit poivre et sel à amplitude unique. Comparer au gabbro et observer la coupe de profil.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Échantillon et lame de comparaison intrusive. Réemploi des médias à vérifier. [Open University — S339 20 Diorite](../../../sources.md#ou-diorite)
- Échantillon et lame, phases et texture grenue. Réemploi des médias à vérifier. [Open University — S339 17 Gabbro](../../../sources.md#ou-gabbro)

Pour engager cette production, utiliser le [prompt de GEO-005](PROMPT.md).
