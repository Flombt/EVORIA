---
id: GEO-081
category: 06-river-stones
priority: P1
---

# GEO-081 — Galet à bande de quartz

**EN** Quartz-veined pebble (alias de production). **Type** mesh/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Veine continue à travers plusieurs faces.
- **Usage** Cours d'eau à bassin siliceux.
- **Parent, composants ou comparateurs** GEO-059 dans parent GEO-001 ou GEO-037, forme inspirée de GEO-079.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md) · [GEO-059 Veine de quartz](../../04-minerals-veins/GEO-059-quartz-vein/README.md) · [GEO-079 Galet ovoïde](../../06-river-stones/GEO-079-ovoid-pebble/README.md)

## Diagnostic et échelle

L’abrasion modifie l’affleurement du filon sans rompre sa continuité interne. Une légère différence de relief entre quartz et hôte n’est reproduite que si visible.

- **Échelle de production** a,b,c cibles 81 × 50 × 36 mm, filon cible 2–6 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer Carbis Bay sur texture de claste, obtenir un galet à quartz avéré, deux arêtes et une tranche non destructrice disponible.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Appliquer un filon courbe dans le volume avant le lissage par abrasion. Scinder une discrète lèvre s’il y a différentiel attesté.
- **PBR, UV et bake** Quartz et roche parent distincts. Échelle des phases inchangée autour du galet. Baker la continuité de la veine aux UV.
- **Variantes** Veine oblique traversante, bifurcation courte et largeur variable.

## Implantation, états et rendu Unity

- **Placement** Réserver au bassin à filons. Les zones les plus claires doivent apparaître sporadiquement aux côtés des galets simples.
- **Représentation et collisions** LOD garde corps du filon antialiasé, pas de collider individuel. Tester reflet humide sans surbrillance.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Tour complet et comparaison à GEO-059. Refuser trait net collé sur le dessus sans raccord.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-07](../../../validation/scenarios.md#rg-07), [RG-13](../../../validation/scenarios.md#rg-13), [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Granulométrie et axes](../../../geology/grain-size-and-shape.md) · [Galets et granulats](../../../modeling/gravel-and-river-stones.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Données de minéralogie et références expérimentales. © Mineral Data Publishing. Citer et paraphraser. [Handbook of Mineralogy — Quartz](../../../sources.md#min-quartz)
- Spécimen de plage pour la forme du claste et sa matière. Sélectionner des témoins fluviaux distincts pour le placement. Réemploi à vérifier. [Open University — Carbis Bay Pebble](../../../sources.md#ou-pebble)

Pour engager cette production, utiliser le [prompt de GEO-081](PROMPT.md).

## Livraison et contrôle

En revue visuelle au 1ᵉʳ décembre 2026. La référence réimportée mesure 81 × 50 × 36 mm. Les trois variantes reprennent la nappe GEO-059 dans un granite de type GEO-001. Le témoin fluvial local et l’apport du bassin restent à qualifier. [Rapport et preuves](../../../../../../../docs/art/geology/GEO-081/RAPPORT.md) · [Manifeste](../../../../../../../ArtSource/Geology/GEO-081/AssetManifest.json)
