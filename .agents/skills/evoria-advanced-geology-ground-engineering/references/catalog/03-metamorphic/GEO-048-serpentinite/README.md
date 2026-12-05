---
id: GEO-048
category: 03-metamorphic
priority: P3
---

# GEO-048 — Serpentinite

**EN** Serpentinite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Teintes vertes hétérogènes, veines, surfaces altérées.
- **Usage** Massif ultramafique transformé, spécifique.
- **Parent, composants ou comparateurs** Transformation de roche ultramafique en assemblage à serpentines.

## Diagnostic et échelle

Famille de textures massives ou déformées. Des veines et textures maillées peuvent être documentées. Composition, texture et état d’altération priment sur la couleur verte.

- **Échelle de production** Témoin 0,22 × 0,16 × 0,11 m, veines cibles 2–15 mm si présentes. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre une référence pétrographique et un échantillon illustré. Utiliser un témoin sain en archive avec macro de veine et contact extérieur.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire un volume irrégulier à domaines verts distribués suivant la fabrique observée. Faire traverser les veines dans les plans appropriés.
- **PBR, UV et bake** Éclat cireux local ou surface mate altérée, conserver taches fines au bake. Aucune identification de remplissage par teinte seule.
- **Variantes** Massive patinée, fissurée à remplissage identifié et coupe fraîche.

## Implantation, états et rendu Unity

- **Placement** Uniquement profil ultramafique transformé documenté. Exclure les lacs blancs et veines d’un granite générique de comparaison.
- **Représentation et collisions** Matériau parent et témoin, slots selon texture réelle. LOD préserve la cartographie de veines lisibles.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `alternate` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser le marbre vert poli générique. Comparer GEO-042 sur fabrique et source de minéraux.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-03](../../../validation/scenarios.md#rg-03), [RG-08](../../../validation/scenarios.md#rg-08). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-048](PROMPT.md).
