---
id: GEO-037
category: 03-metamorphic
priority: P3
---

# GEO-037 — Gneiss rubané

**EN** Banded gneiss (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Bandes claires et sombres continues ; foliation.
- **Usage** Socle métamorphique alternatif.
- **Parent, composants ou comparateurs** Socle gneissique, comparer GEO-038 et GEO-039.
- **Fiches liées** [GEO-038 Orthogneiss](../../03-metamorphic/GEO-038-orthogneiss/README.md) · [GEO-039 Gneiss œillé](../../03-metamorphic/GEO-039-augen-gneiss/README.md)

## Diagnostic et échelle

Rubanement compositionnel à domaines clairs souvent quartzofeldspathiques et domaines sombres selon l’assemblage. La foliation se poursuit au revers et peut être déformée.

- **Échelle de production** Témoin 0,28 × 0,20 × 0,14 m, bandes mm–cm selon témoin. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Choisir un bloc identifié en plan et en tranche avec échelle et pendage. Utiliser GeoScenic pour une paroi corrélable.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Plier des domaines 3D d’épaisseur et de continuité variables. Casser le volume après leur construction, ajouter joints obliques et quelques plans d’arrachement liés à la foliation.
- **PBR, UV et bake** Projections orientées selon le repère du massif. Petits micas masqués et filtrés et quartz-feldspath à variation de grain sans aplats.
- **Variantes** Bandes faiblement courbées et domaine à boudinage attesté sur référence.

## Implantation, états et rendu Unity

- **Placement** Réutiliser le repère structural de la paroi. Géométrie de blocs isolés et galets GEO-082 dérivée sans tourner les lits du massif.
- **Représentation et collisions** Matériau orienté et témoin, LOD préserve rubanement et grands décrochements. Proxy de massif sur module.
- **Profil de carte** valley-granitic = `alternate` · valley-gneissic = `preferred` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer granite et calcaire sous même lumière. Le test doit montrer la continuité d’au moins trois faces et du raccord choisi.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-04](../../../validation/scenarios.md#rg-04), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-037](PROMPT.md).
