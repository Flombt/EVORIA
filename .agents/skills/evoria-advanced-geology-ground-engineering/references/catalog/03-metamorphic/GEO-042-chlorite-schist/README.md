---
id: GEO-042
category: 03-metamorphic
priority: P3
---

# GEO-042 — Schiste chloriteux

**EN** Chlorite schist (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Foliation et nuances verdâtres liées à minéraux.
- **Usage** Massif compatible.
- **Parent, composants ou comparateurs** Schiste/roche foliée à chlorite confirmée, comparer GEO-041 et GEO-048.
- **Fiches liées** [GEO-041 Micaschiste](../../03-metamorphic/GEO-041-mica-schist/README.md) · [GEO-048 Serpentinite](../../03-metamorphic/GEO-048-serpentinite/README.md)

## Diagnostic et échelle

La chlorite peut contribuer à la couleur verte et à la foliation. D’autres minéraux coexistent, et une teinte verte ne suffit pas à identifier la chlorite.

- **Échelle de production** Témoin 0,22 × 0,15 × 0,09 m avec feuillets fins à relever. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher lame et échantillon de chlorite-schiste identifié. Isoler cassure, pan folié et teinte fraîche à lumière neutre.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Sculpter feuillets peu ondulés et petites interruptions. Ajouter des domaines verdâtres liés à la fabrique, clairs/sombres selon témoin.
- **PBR, UV et bake** Masque minéral non uniforme avec éclat satiné local. Épargner azur vif et veines blanches ajoutées arbitrairement.
- **Variantes** Amenée verte localisée et aspect sombre feuilleté selon deux morceaux légendés.

## Implantation, états et rendu Unity

- **Placement** Réserver à unité métamorphique vérifiée. Positionner les éclats de même fabrique dans sa zone de transport.
- **Représentation et collisions** Bake feuilletage fin, LOD conserve cisaillements de contour, collision de bloc hôte.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à la serpentinite, vérifier la foliation réelle en tranche et l’identification du minéral source.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-042](PROMPT.md).
