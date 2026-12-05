---
id: GEO-056
category: 04-minerals-veins
priority: P2
---

# GEO-056 — Muscovite

**EN** Muscovite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Feuillets clairs, reflets anisotropes localisés.
- **Usage** Éclats intégrés à granite ou schiste.
- **Parent, composants ou comparateurs** Mica dans GEO-008 et GEO-041 selon assemblage.
- **Fiches liées** [GEO-008 Pegmatite granitique](../../01-igneous/GEO-008-granitic-pegmatite/README.md) · [GEO-041 Micaschiste](../../03-metamorphic/GEO-041-mica-schist/README.md)

## Diagnostic et échelle

Clivage basal parfait en feuillets. Lustre clair variable selon angle et face. Feuillet fin et amas de plans ne sont pas un cristal métallique.

- **Échelle de production** Paillettes cibles 1–8 mm en roche, carnet 0,05 m pour macro. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer lames claires et bord feuilleté à la notice et à une photo de livre/lamelles en situation avec repère.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Former lamelles irrégulières alignées par fabrique de l’hôte, quelques sorties visibles à l’arête avec pas variable.
- **PBR, UV et bake** Rugosité directionnelle contrôlée seulement sur masque de mica, filtrer les paillettes au mip. Bake les minuscules plans de rupture.
- **Variantes** Feuillets affleurants, livre plus épais documenté dans pegmatite et micas fins de schiste.

## Implantation, états et rendu Unity

- **Placement** Phase discrète ou plaquette dans hôte compatible. Humidité externe sans changer la couleur de la phase de façon globale.
- **Représentation et collisions** Fondu en normal/roughness au loin. Suivre triangles et aliasing des lamelles proches, pas de collider individuel.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `conditional` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser glitter omniprésent. Vérifier que l’éclat se déplace avec la lumière et s’éteint hors angle.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-08](../../../validation/scenarios.md#rg-08), [RG-33](../../../validation/scenarios.md#rg-33), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Clivage et texture lamellaire. © Mineral Data Publishing. [Handbook of Mineralogy — Muscovite](../../../sources.md#min-muscovite)
- Rechercher un spécimen déterminé par minéral, numéro et localité. Lire crédit, échelle et droits du média. CC0 uniquement si indiqué. [Smithsonian NMNH — Mineral Sciences Collections](../../../sources.md#smith-minerals)

Pour engager cette production, utiliser le [prompt de GEO-056](PROMPT.md).
