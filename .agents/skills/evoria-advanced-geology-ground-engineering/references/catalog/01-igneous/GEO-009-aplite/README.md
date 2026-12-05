---
id: GEO-009
category: 01-igneous
priority: P1
---

# GEO-009 — Aplite

**EN** Aplite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains fins clairs, filons relativement homogènes.
- **Usage** Veinules et filons du massif granitique.
- **Parent, composants ou comparateurs** GEO-001 et GEO-002, matériau fin quartzo-feldspathique.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-002 Granite à gros grains](../../01-igneous/GEO-002-coarse-grained-granite/README.md)

## Diagnostic et échelle

Roche filonienne à texture finement grenue, souvent claire à quartz et feldspaths. Limite lisible avec le granite environnant même si les deux sont de composition voisine.

- **Échelle de production** Hôte 0,40 × 0,30 × 0,24 m, veinules cibles 1–8 cm et grain inférieur aux grains de l’hôte. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher un bord d’aplite en main et en affleurement à règle, juste à côté d’un grain plus grossier du même hôte.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Définir une lamelle à épaisseur graduellement variable et possible ramification. Couper la lamelle par le même plan de rupture que le bloc. Granulation fine solidaire de la lamelle.
- **PBR, UV et bake** Contraster échelle des grains et rugosité satinée ou mate selon le témoin. Garder le facetage quartz-feldspath discret et des UV continues sur le ruban.
- **Variantes** Veinule simple, branche ramifiée, rupture qui décale visuellement la continuité si justifiée.

## Implantation, états et rendu Unity

- **Placement** Employer filon local attesté dans le profil artistique. Affecter à un petit sous-ensemble des blocs avec orientation liée à la structure.
- **Représentation et collisions** Modifier le matériau parent par masque filonien en évitant les surfaces coplanaires. Le LOD simplifie la ramification tout en gardant son entrée et sortie.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `alternate` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier l’écart d’échelle avec GEO-008 et l’ancrage des deux bords dans la tranche. Refuser un trait blanc uniforme.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-009](PROMPT.md).
