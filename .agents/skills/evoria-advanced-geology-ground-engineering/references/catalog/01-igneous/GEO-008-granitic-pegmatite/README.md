---
id: GEO-008
category: 01-igneous
priority: P1
---

# GEO-008 — Pegmatite granitique

**EN** Granitic pegmatite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Très gros cristaux imbriqués ; veine à bord identifiable.
- **Usage** Filon local dans un hôte compatible.
- **Parent, composants ou comparateurs** Hôte GEO-001 ou GEO-002, quartz GEO-051 et feldspath GEO-054.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-002 Granite à gros grains](../../01-igneous/GEO-002-coarse-grained-granite/README.md) · [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md) · [GEO-054 Feldspath potassique](../../04-minerals-veins/GEO-054-potassium-feldspar-k-feldspar/README.md)

## Diagnostic et échelle

Texture extrêmement grossière d’un matériau filonien ou intrusif. Quartz et feldspaths peuvent s’emboîter, micas en livres suivant spécimen. Le contour du filon recoupe le grain de l’hôte.

- **Échelle de production** Hôte 0,55 × 0,38 × 0,28 m, filon cible 5–16 cm, cristaux choisis centimétriques. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher coupe hôte-filons et macro des contacts avec échelle. Contrôler les cristaux en lame ou en vue cassée du même témoin BGS.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Modéliser un corps tabulaire irrégulier qui traverse l’hôte via partition volumique. Distribuer cristaux emboîtés dans le corps, avec alignement local seulement s’il est attesté.
- **PBR, UV et bake** Deux matériaux parents à échelles indépendantes. Bake le contact et veiller aux tangentes des zones d’intersection. Escaliers de clivage à garder s’ils cassent le contour.
- **Variantes** Contact franc, filon pincé, éclat traversant montrant hôte et quartz interstitiel.

## Implantation, états et rendu Unity

- **Placement** Ancrer dans le socle, puis décliner un bloc détaché cohérent avec le même filon et autoriser la roche encaissante requise.
- **Représentation et collisions** Module lié à l’hôte ou matériau avec masque structurel. LOD garde limite du filon. Collision continue sur le bloc hôte.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `alternate` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejeter les cristaux transparents collés sur une seule tranche. Vérifier la jonction par une coupe et un tour du témoin.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-43](../../../validation/scenarios.md#rg-43). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Photo d’un exemple de quartz continu dans des discontinuités côté rocher. Lire légende et crédits, utiliser comme référence de géométrie. [USGS Bulletin 1027-C — Figure 32](../../../sources.md#usgs-vein)

Pour engager cette production, utiliser le [prompt de GEO-008](PROMPT.md).
