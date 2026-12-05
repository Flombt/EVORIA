---
id: GEO-015
category: 01-igneous
priority: P3
---

# GEO-015 — Dolérite

**EN** Dolerite / diabase (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grain intermédiaire, assemblage sombre ; joints.
- **Usage** Filon ou intrusion compatible.
- **Parent, composants ou comparateurs** Intrusion mafique subvolcanique, comparaisons GEO-006 GEO-010.
- **Fiches liées** [GEO-006 Gabbro](../../01-igneous/GEO-006-gabbro/README.md) · [GEO-010 Basalte compact](../../01-igneous/GEO-010-compact-basalt/README.md)

## Diagnostic et échelle

Granularité intermédiaire dans la suite mafique. Le microgabbro de référence peut montrer lattes de plagioclase avec pyroxène interstitiel ou englobant selon la texture observée.

- **Échelle de production** Témoin 0,23 × 0,16 × 0,12 m, lecture de lattes millimétriques sous macro. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer SW13 layered microgabbro (carte OU) et un faciès non lité. Rechercher la variation de taille près d’un bord de dyke attesté.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Orienter un réseau de lattes dans la matrice sans transformer chaque cristal en aiguille flottante. Prévoir une transition de grain au bord du dyke si la photo le justifie.
- **PBR, UV et bake** Contraster polissage de quelques faces et peau d’oxydation. Bake fins reliefs de lattes, garder les cassures anguleuses en silhouette.
- **Variantes** Intérieur à texture intermédiaire, bord refroidi fin si sourcé, éclat ancien.

## Implantation, états et rendu Unity

- **Placement** Fournir origine intrusive distincte et limiter colonnes ou joints aux motifs attestés sur le site.
- **Représentation et collisions** Livrer témoin et matériau. Un module de dyke utilise un masque et un collider continu de l’hôte.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer l’échelle de la trame à GEO-006/010. Le ruban d’un spécimen lité n’est pas obligatoire.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-03](../../../validation/scenarios.md#rg-03), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Témoins localisés dont SW12 Basal polymict conglomerate, SW13 Layered microgabbro et un comparateur d’obsidienne. Consulter échelle et droits par objet. [Virtual Microscope, Open University — Carte des échantillons](../../../sources.md#ou-map)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)

Pour engager cette production, utiliser le [prompt de GEO-015](PROMPT.md).
