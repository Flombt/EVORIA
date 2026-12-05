---
id: GEO-045
category: 03-metamorphic
priority: P3
---

# GEO-045 — Quartzite

**EN** Quartzite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains recristallisés, cassure compacte, joints.
- **Usage** Crête ou galets issus du massif.
- **Parent, composants ou comparateurs** Grès quartzique protolithe plausible GEO-026, tri distinct des galets GEO-077.
- **Fiches liées** [GEO-026 Grès quartzique](../../02-sedimentary/GEO-026-quartz-sandstone/README.md) · [GEO-077 Petit galet siliceux](../../06-river-stones/GEO-077-small-siliceous-pebble/README.md)

## Diagnostic et échelle

Quartzite métamorphique à grains quartz recristallisés et imbriqués. Une cassure traversant les grains est un indice à comparer au grès, dont la cassure dépend du ciment.

- **Échelle de production** Témoin 0,24 × 0,17 × 0,12 m, grain recristallisé à mesurer. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre quartzite identifié et grès source de comparaison, macros à même échelle avec surfaces cassées et altérées.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer une masse soudée aux ruptures compactes et intersections minérales diffuses. Ajouter joints orientés comme le relief source.
- **PBR, UV et bake** Garder l’éclat vitreux granulaire local et des patines plus mates. Continuité 3D du motif, normal assez fine pour conserver la nature compacte.
- **Variantes** Massif frais et peau pâle ou rouillée uniquement si le spécimen le montre.

## Implantation, états et rendu Unity

- **Placement** Employer sur crête ou dans lit recevant un apport documenté du massif. Préciser le profil et l’origine des clastes.
- **Représentation et collisions** Témoin parent et matériau, silhouette de joint conservée au LOD. Collision décidée par le bloc dérivé.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer grains soudés à GEO-026 et quartz massif à GEO-051. Refuser la poudre sableuse uniforme.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Échantillon de la collection Saltwells avec lame. Réemploi à vérifier. [Virtual Microscope — SW7 Bedded sandstone](../../../sources.md#ou-sandstone)

Pour engager cette production, utiliser le [prompt de GEO-045](PROMPT.md).
