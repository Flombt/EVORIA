---
id: GEO-001
category: 01-igneous
priority: P1
---

# GEO-001 — Granite à grain moyen

**EN** Medium-grained granite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Cristaux imbriqués quartz, feldspath et mica ; cassures grenues.
- **Usage** Socle siliceux, sommet, blocs forestiers.
- **Parent, composants ou comparateurs** Socle granitique, composants GEO-051 GEO-054 GEO-055 GEO-057.
- **Fiches liées** [GEO-051 Quartz laiteux](../../04-minerals-veins/GEO-051-milky-quartz/README.md) · [GEO-054 Feldspath potassique](../../04-minerals-veins/GEO-054-potassium-feldspar-k-feldspar/README.md) · [GEO-055 Plagioclase](../../04-minerals-veins/GEO-055-plagioclase/README.md) · [GEO-057 Biotite](../../04-minerals-veins/GEO-057-biotite/README.md)

## Diagnostic et échelle

Plutonique quartzofeldspathique. Les grains de quartz souvent sans contour cristallin complet occupent des interstices entre feldspaths. Le mica est lamellaire localement. Un joint peut recouper plusieurs grains.

- **Échelle de production** Témoin 0,24 × 0,16 × 0,12 m, grains dominants de 2–5 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer S339 16 et une face altérée cadrée au réglet, avec trois faces adjacentes dans le même éclairage.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire un volume minéral 3D à domaines imbriqués puis tailler un joint oblique qui traverse les domaines. Éroder sélectivement le bord des feldspaths en peau.
- **PBR, UV et bake** Lier couleur, relief et rugosité aux mêmes domaines. Quartz gris vitreux, feldspath plus diffus, reflets discrets des lames de mica. UV cacher la couture sur la face de pose.
- **Variantes** Cassure fraîche, peau mate altérée, bord de joint taché sans changement de grain.

## Implantation, états et rendu Unity

- **Placement** Appliquer GEO-063 ou GEO-073 selon les points d’appui. Joints et variantes humides en espace objet commun, arène GEO-102 au pied si observée.
- **Représentation et collisions** Matériau parent et un témoin inspectable. Bake les grains, conserve les éclats de contour. Chaque bloc consommateur décide de sa collision.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `alternate` · valley-sandstone = `alternate` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `alternate` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser les points noirs uniformes et les taches de quartz décollées en tranche. Comparer les tailles de grains à GEO-002 à dimensions égales.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-06](../../../validation/scenarios.md#rg-06), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Échantillon et lame de la collection OU. Lire l’échelle de l’outil et le crédit de la fiche. Réemploi des médias à vérifier. [Open University — S339 16 Granite](../../../sources.md#ou-granite)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-001](PROMPT.md).
