---
id: GEO-004
category: 01-igneous
priority: P3
---

# GEO-004 — Granodiorite

**EN** Granodiorite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Texture grenue claire à grise, plagioclases dominants sur feldspath alcalin.
- **Usage** Massif plutonique compatible.
- **Parent, composants ou comparateurs** Plutonique à quartz, plagioclase dominant parmi les feldspaths, GEO-055.
- **Fiches liées** [GEO-055 Plagioclase](../../04-minerals-veins/GEO-055-plagioclase/README.md)

## Diagnostic et échelle

La classification est modale dans les plutoniques normales. Représenter davantage de plagioclase que de feldspath alcalin avec quartz interstitiel et minéraux foncés selon le témoin.

- **Échelle de production** Témoin 0,22 × 0,15 × 0,10 m avec lecture millimétrique. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre S339 15 ou S339 19 pour comparer surface et lame à échelle connue. Chercher une face fraîche et une patine du même site.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Distribuer domaines clairs souvent subautomorphes et quartz à contours complexes. Faire une fracture traversante puis isoler en masque la surimpression d’altération.
- **PBR, UV et bake** Employer une rugosité distincte par phase. Garder les macles observées en lame comme preuve d’identification, avec stries en surface seulement si visibles en photo.
- **Variantes** Deux témoins à contraste variable de minéraux sombres d’après photos, à échelle constante.

## Implantation, états et rendu Unity

- **Placement** Massif granodioritique déclaré ou échantillon de comparaison. Identifier le corps géologique à la place d’une variation de couleur du granite.
- **Représentation et collisions** Même UV matérielle que les témoins plutoniques, pas de collider du matériau. Les LOD réduisent les échardes du témoin en gardant la cassure principale.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `alternate` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `alternate` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à granite et tonalite, et faire vérifier la dominance relative sur la source. Une photo seule ne donne pas les proportions modales.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Échantillon et lame de comparaison. S339 19 est indexée dans la collection OU. Réemploi des médias à vérifier. [Open University — S339 15 Granodiorite](../../../sources.md#ou-granodiorite)

Pour engager cette production, utiliser le [prompt de GEO-004](PROMPT.md).
