---
id: GEO-022
category: 02-sedimentary
priority: P3
---

# GEO-022 — Calcaire dolomitique

**EN** Dolomitic limestone (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Aspect carbonaté à texture variable, ne pas déduire composition de la couleur.
- **Usage** Massif carbonaté compatible.
- **Parent, composants ou comparateurs** Calcaire avec composante dolomitique, GEO-019/GEO-023 comme comparateurs.
- **Fiches liées** [GEO-019 Calcaire compact](../../02-sedimentary/GEO-019-compact-limestone/README.md) · [GEO-023 Dolomie](../../02-sedimentary/GEO-023-dolostone-dolomite-rock/README.md)

## Diagnostic et échelle

Le nom traduit une composition et peut couvrir des textures variables. Conserver les reliques du faciès sédimentaire retenu si elles existent. Couleur insuffisante pour estimer la dolomitisation.

- **Échelle de production** Témoin 0,22 × 0,16 × 0,11 m avec macro de la frontière, si présente. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher un spécimen déterminé par pétrographie et son affleurement. Référencer une coupe fraîche, une peau et le contact avec la dolomie.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Scinder un domaine carbonaté fin et un domaine recristallisé selon témoin. Donner des ruptures naturelles, sans bord de couleur en relief forcé.
- **PBR, UV et bake** Configurer matière continue et micro-texture différentielle zonée. Échantillonner une zone altérée séparément de la coupe.
- **Variantes** Frais homogène ou mosaïque de remplacement, variantes conditionnées au spécimen.

## Implantation, états et rendu Unity

- **Placement** Limiter à l’unité carbonatée choisie, possibilité de variation graduelle si documentée.
- **Représentation et collisions** Matériau et éprouvette de comparaison, UV calibrés en mètres. Collisions suivant l’asset consommateur.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer à GEO-023 et traiter la teneur minérale comme à vérifier si seul un visuel est disponible.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-07](../../../validation/scenarios.md#rg-07), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-022](PROMPT.md).
