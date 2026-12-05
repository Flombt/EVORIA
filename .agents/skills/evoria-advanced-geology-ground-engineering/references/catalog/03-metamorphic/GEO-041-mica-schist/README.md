---
id: GEO-041
category: 03-metamorphic
priority: P3
---

# GEO-041 — Micaschiste

**EN** Mica schist (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Feuillets riches en micas, reflets directionnels discrets.
- **Usage** Affleurement schisteux.
- **Parent, composants ou comparateurs** Schistosité riche en micas GEO-056 ou GEO-057 selon témoin.
- **Fiches liées** [GEO-056 Muscovite](../../04-minerals-veins/GEO-056-muscovite/README.md) · [GEO-057 Biotite](../../04-minerals-veins/GEO-057-biotite/README.md)

## Diagnostic et échelle

Schistosité portée par les minéraux lamellaires orientés. Certains niveaux conservent quartz et autres phases, et le débit suit souvent des plans dominants irréguliers.

- **Échelle de production** Témoin 0,24 × 0,16 × 0,08 m, feuillets mm et marches cm ciblées. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre un plan et une tranche de micaschiste avec éclairage diffus/rasant et réglet. Utiliser le référentiel BGS pour le terme.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Mettre en place empilement de plans faiblement déformés et déchirures étagées visibles en bord. Sculpter le relief secondaire en suivant la schistosité.
- **PBR, UV et bake** Reflets des micas localisés et filtrés au mip. Orienter leur rugosité le long des lames, conserver variation à lumière mobile.
- **Variantes** Domaine riche en mica et plage à quartz, face fraîche et altérée.

## Implantation, états et rendu Unity

- **Placement** Utiliser talus schisteux ou roche mère correspondante. Rotations limitées en place, fragments libres selon appui et gravité.
- **Représentation et collisions** LOD maintient le nombre de grosses marches visibles au profil. Collider simplifié en une surface accessible si nécessaire.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser paillettes uniformes et lissage de toutes les arêtes. Comparer le débit à GEO-043 et GEO-044.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-04](../../../validation/scenarios.md#rg-04), [RG-08](../../../validation/scenarios.md#rg-08), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Clivage et texture lamellaire. © Mineral Data Publishing. [Handbook of Mineralogy — Muscovite](../../../sources.md#min-muscovite)
- Morphologie et clivage. © Mineral Data Publishing. [Handbook of Mineralogy — Biotite](../../../sources.md#min-biotite)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-041](PROMPT.md).
