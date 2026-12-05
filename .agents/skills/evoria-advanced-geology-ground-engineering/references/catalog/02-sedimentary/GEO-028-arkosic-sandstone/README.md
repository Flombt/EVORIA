---
id: GEO-028
category: 02-sedimentary
priority: P3
---

# GEO-028 — Grès arkosique

**EN** Arkosic sandstone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains de feldspath et quartz ; texture cimentée.
- **Usage** Bassin sédimentaire compatible.
- **Parent, composants ou comparateurs** Grès feldspathique, composants GEO-054 GEO-055, contraste GEO-102.
- **Fiches liées** [GEO-054 Feldspath potassique](../../04-minerals-veins/GEO-054-potassium-feldspar-k-feldspar/README.md) · [GEO-055 Plagioclase](../../04-minerals-veins/GEO-055-plagioclase/README.md) · [GEO-102 Arène granitique graveleuse](../../07-gravel/GEO-102-gravelly-granitic-grus/README.md)

## Diagnostic et échelle

Des grains détritiques de feldspath accompagnent le quartz dans une roche cimentée. Le qualificatif dépend de la proportion choisie dans le référentiel. La texture différencie le matériau d’un granite imbriqué.

- **Échelle de production** Témoin 0,22 × 0,16 × 0,10 m, grains cibles 0,3–1 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Retenir une lame nommée BGS et un échantillon de terrain au réglet. Isoler feldspath, quartz et ciment sur la même macro.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Générer des grains subanguleux discrets dans un ciment continu. Sculpter une cassure qui déchausse quelques grains sans rendre le bloc meuble.
- **PBR, UV et bake** Utiliser une teinte de feldspath contrastée seulement si attestée, macro-normal et mips calibrés pour les grains. Ne pas peindre des cristaux plutoniques.
- **Variantes** Variantes à matrice plus ou moins visible issues du même site sourcé.

## Implantation, états et rendu Unity

- **Placement** Profil gréseux avec niveau feldspathique, et apports issus de ce niveau seulement si cartographiés.
- **Représentation et collisions** Matériau partagé, relief micro au bake. Aucune collision par grain. Mesurer perte de lisibilité due à la compression.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `preferred` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser granite rose et arène meuble comme substituts. Identifier grains, matrice puis échelle au zoom.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-11](../../../validation/scenarios.md#rg-11). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Seuils de sédiments et tableau lié. Référencer pour les diamètres nominaux, distinguer la granulométrie des sols USDA/FAO. [USGS Open-File Report 2006-1046 — Nomenclature Wentworth](../../../sources.md#usgs-grain)

Pour engager cette production, utiliser le [prompt de GEO-028](PROMPT.md).
