---
id: GEO-058
category: 04-minerals-veins
priority: P2
---

# GEO-058 — Calcite

**EN** Calcite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** minéral/structure. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Cristaux ou veines, clivage rhomboédrique si visible.
- **Usage** Fissures carbonatées documentées.
- **Parent, composants ou comparateurs** Carbonate de GEO-019/GEO-046 ou remplissage GEO-060.
- **Fiches liées** [GEO-019 Calcaire compact](../../02-sedimentary/GEO-019-compact-limestone/README.md) · [GEO-046 Marbre](../../03-metamorphic/GEO-046-marble/README.md) · [GEO-060 Veine de calcite](../../04-minerals-veins/GEO-060-calcite-vein/README.md)

## Diagnostic et échelle

Calcite avec clivage rhomboédrique observable sur certains fragments et différentes formes de croissance. L’habitus, la transparence et les macles dépendent du témoin.

- **Échelle de production** Fragment 0,075 × 0,05 × 0,045 m, plans centimétriques cibles. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher calcite de clivage identifiée dans collection Smithsonian et comparer la coupe au quartz au réglet.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Créer plans rhomboédriques irrégulièrement emboîtés, coupe fraîche et zone terreuse de dépôt séparée. Réserver cavité cristallisée au témoin qui l’atteste.
- **PBR, UV et bake** Couleur claire, réflexion et transmission selon épaisseur. Normal de plans plutôt que de conques, aucun IOR deviné.
- **Variantes** Bloc clivé et petit agrégat cristallin de même source, l’un exigeant un milieu de croissance.

## Implantation, états et rendu Unity

- **Placement** Dans unité carbonatée ou veine documentée même si hôte différent. Exiger source locale avant de placer comme dépôt d’eau.
- **Représentation et collisions** Partage matériau avec GEO-060. Pas collider de phase. Repli opaque si transmission gratuite impossible à justifier par mesure.
- **Profil de carte** valley-granitic = `conditional` · valley-gneissic = `conditional` · valley-sandstone = `conditional` · carbonate-karst = `preferred` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer une coupe à GEO-051. Refuser cubique régulier ou veinule supposée équivalente à quartz.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-33](../../../validation/scenarios.md#rg-33). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Habitus et clivage. © Mineral Data Publishing. [Handbook of Mineralogy — Calcite](../../../sources.md#min-calcite)
- Rechercher un spécimen déterminé par minéral, numéro et localité. Lire crédit, échelle et droits du média. CC0 uniquement si indiqué. [Smithsonian NMNH — Mineral Sciences Collections](../../../sources.md#smith-minerals)
- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)

Pour engager cette production, utiliser le [prompt de GEO-058](PROMPT.md).
