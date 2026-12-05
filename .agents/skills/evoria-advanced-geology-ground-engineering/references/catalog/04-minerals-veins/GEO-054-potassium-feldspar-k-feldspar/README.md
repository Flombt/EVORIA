---
id: GEO-054
category: 04-minerals-veins
priority: P2
---

# GEO-054 — Feldspath potassique

**EN** Potassium feldspar / K-feldspar (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Cristaux clairs ou roses, plans de clivage.
- **Usage** Dans granite ou fragment local.
- **Parent, composants ou comparateurs** Alimente GEO-001 GEO-003 GEO-008 et certains GEO-039.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-003 Granite rose](../../01-igneous/GEO-003-pink-granite/README.md) · [GEO-008 Pegmatite granitique](../../01-igneous/GEO-008-granitic-pegmatite/README.md) · [GEO-039 Gneiss œillé](../../03-metamorphic/GEO-039-augen-gneiss/README.md)

## Diagnostic et échelle

Groupe de feldspaths potassiques dont l’orthose constitue un exemple. Clivages et teintes varient selon le spécimen. Orthose et microcline se distinguent au-delà de la couleur.

- **Échelle de production** Domaine cible 4–35 mm dans hôte, témoin isolé 0,08 m max. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Lire la fiche orthoclase et choisir un cliché identifié, face de clivage et face cassée sur même échelle.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Former prismes/plaquettes partiellement terminés, escaliers de clivage sur certains pans. Imbriquer la majorité dans l’hôte.
- **PBR, UV et bake** Couleur crème, rose ou autre suivant trace minérale source. PBR diélectrique, micro-arrachement le long du contour, projection partagée avec l’hôte.
- **Variantes** Feldspath pâle, variante rose et altérée uniquement sous témoin.

## Implantation, états et rendu Unity

- **Placement** Utiliser comme phase ou éclat local. Choisir altération pierreuse séparée de la boue et du dépôt.
- **Représentation et collisions** Slot ou masque dans rock parent. Normal fine au mip. Pas de GameObject par cristal.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à plagioclase et quartz. Ne jamais identifier un feldspath par le rose seul.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-01](../../../validation/scenarios.md#rg-01), [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Exemple de feldspath potassique, clivage et occurrence. © Mineral Data Publishing. [Handbook of Mineralogy — Orthoclase](../../../sources.md#min-orthoclase)
- Rechercher un spécimen déterminé par minéral, numéro et localité. Lire crédit, échelle et droits du média. CC0 uniquement si indiqué. [Smithsonian NMNH — Mineral Sciences Collections](../../../sources.md#smith-minerals)
- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)

Pour engager cette production, utiliser le [prompt de GEO-054](PROMPT.md).
