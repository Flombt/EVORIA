---
id: GEO-003
category: 01-igneous
priority: P3
---

# GEO-003 — Granite rose

**EN** Pink granite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Feldspaths rosés, grains clairs et sombres ; teinte non uniforme.
- **Usage** Variante lithologique si documentée.
- **Parent, composants ou comparateurs** Granite à feldspath potassique, GEO-054 et GEO-001.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-054 Feldspath potassique](../../04-minerals-veins/GEO-054-potassium-feldspar-k-feldspar/README.md)

## Diagnostic et échelle

Le rose est une caractéristique de certains feldspaths ou colorations et ne définit pas la classe granite. Quartz, plagioclase et minéraux sombres restent discernables.

- **Échelle de production** Témoin 0,22 × 0,16 × 0,11 m avec domaines 3–10 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher un granite rose documenté en main et sa cassure. Comparer à S339 16 pour reconnaître les phases indépendamment de la couleur.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Définir des feldspaths potassiques en domaines tabulaires imbriqués, quartz interstitiel et ponctuation de biotite. Ouvrir un angle de cassure d’apparence claire.
- **PBR, UV et bake** Isoler le rose dans les phases qui le portent. Échantillonner une zone fraîche à lumière neutre. Diminuer le contraste des roses dans la patine si la photo le montre.
- **Variantes** Domaine pâle à feldspaths espacés et domaine plus chaud à feldspaths groupés.

## Implantation, états et rendu Unity

- **Placement** Employer uniquement dans une unité/faciès cartographié ou un échantillon de collection. La teinte locale se décline par phase, jamais par teinture d’instance uniforme.
- **Représentation et collisions** Matériau partagé, repère RGB sous même exposition que GEO-001. Aucune collision dédiée au matériau.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `alternate` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `alternate` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser la dérive vers un grès rouge ou un rocher rose monochrome. Contrôler aussi les hautes lumières des grains clairs.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Échantillon et lame de la collection OU. Lire l’échelle de l’outil et le crédit de la fiche. Réemploi des médias à vérifier. [Open University — S339 16 Granite](../../../sources.md#ou-granite)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-003](PROMPT.md).
