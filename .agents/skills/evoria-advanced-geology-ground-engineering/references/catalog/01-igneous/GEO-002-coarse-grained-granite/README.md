---
id: GEO-002
category: 01-igneous
priority: P1
---

# GEO-002 — Granite à gros grains

**EN** Coarse-grained granite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Cristaux visibles à l'échelle centimétrique ; joints irréguliers.
- **Usage** Affleurements et blocs du même massif.
- **Parent, composants ou comparateurs** Même famille que GEO-001, feldspath GEO-054 et quartz GEO-051.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md) · [GEO-054 Feldspath potassique](../../04-minerals-veins/GEO-054-potassium-feldspar-k-feldspar/README.md)

## Diagnostic et échelle

Texture grenue à cristaux plus grands, avec joints recoupant une mosaïque minérale continue. Un phénocristal isolé ne suffit pas à qualifier toute la population de grossière.

- **Échelle de production** Témoin 0,30 × 0,23 × 0,17 m, sélection de grains de 8–20 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer S339 16 comme repère minéralogique et une macro d’un granite réellement grossier adjacente à une règle graduée.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Tracer les faces de clivage de quelques feldspaths et les bords irréguliers du quartz dans un volume commun. Sculptes d’arrachement à l’échelle de grains choisis sur la cassure.
- **PBR, UV et bake** Préparer un masque par phase avec aspérités de grain et plage de rugosité corrélée. Bake une macro où deux grains franchissent une arête sans se répéter.
- **Variantes** Domaine régulier, domaine à feldspaths saillants et cassure mixte exposée.

## Implantation, états et rendu Unity

- **Placement** Réserver un faciès cohérent du massif. Garder la même taille de grain sur le bloc et la dalle. Réserver la peau différentielle aux zones exposées.
- **Représentation et collisions** Conserver les gros reliefs de rupture au LOD1 et limiter l’alpha aux cas justifiés. Le témoin reste hors gameplay.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `alternate` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `alternate` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier lignes de jonction sur trois faces et image de GEO-001 à la même échelle sans agrandir toute la texture.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Échantillon et lame de la collection OU. Lire l’échelle de l’outil et le crédit de la fiche. Réemploi des médias à vérifier. [Open University — S339 16 Granite](../../../sources.md#ou-granite)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-002](PROMPT.md).
