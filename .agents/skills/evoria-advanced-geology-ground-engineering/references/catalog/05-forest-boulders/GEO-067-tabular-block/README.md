---
id: GEO-067
category: 05-forest-boulders
priority: P2
---

# GEO-067 — Bloc tabulaire

**EN** Tabular block (alias de production). **Type** mesh. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Épaisseur faible par rapport à longueur, plans structuraux.
- **Usage** Bancs ou foliation compatibles.
- **Parent, composants ou comparateurs** Plan de lit GEO-029 ou clivage GEO-043, granite uniquement si joints tabulaires observés.
- **Fiches liées** [GEO-029 Grès à stratification oblique](../../02-sedimentary/GEO-029-cross-bedded-sandstone/README.md) · [GEO-043 Schiste ardoisier](../../03-metamorphic/GEO-043-slate/README.md)

## Diagnostic et échelle

Faible épaisseur par rapport aux deux axes du plan. Foliation ou lit se prolonge sur le chant, à distinguer du débit par joints.

- **Échelle de production** Bloc 0,96 × 0,62 × 0,18 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photographier profil mince, grandes faces et tranche à échelle. Relever plan de débit choisi sur le banc.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Modéliser une plaque décentrée et gauchie. Découper crans latéraux liés aux joints et petits décollements seulement aux marges fragiles.
- **PBR, UV et bake** Cartographier dans le plan structural, UV de chant à densité cohérente. Bake clivage ou sédimentation interne suivant le parent.
- **Variantes** Plat à bords cassés et dalle gauchie à deux appuis.

## Implantation, états et rendu Unity

- **Placement** Stabiliser par le dessous, comparer à dalle en place GEO-140. Respecter pendage pour un groupe issu d’un même banc.
- **Représentation et collisions** Collider de chemin à rampe simplifiée si accessible. LOD garde vrai chant et angles porteurs.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier sur profil que le chant n’est ni parfaitement rectangulaire ni fondu au sol. Contrôler marche si utilisé en passage.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-14](../../../validation/scenarios.md#rg-14), [RG-36](../../../validation/scenarios.md#rg-36). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)

Pour engager cette production, utiliser le [prompt de GEO-067](PROMPT.md).
