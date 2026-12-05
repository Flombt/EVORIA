---
id: GEO-073
category: 05-forest-boulders
priority: P1
---

# GEO-073 — Bloc semi-enterré

**EN** Partly buried block (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Collet irrégulier, faces visibles et volume d'enfouissement.
- **Usage** Sous-bois.
- **Parent, composants ou comparateurs** GEO-001 avec surface GEO-106/GEO-110 et forme GEO-063/GEO-066.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-063 Bloc anguleux isolé](../../05-forest-boulders/GEO-063-isolated-angular-block/README.md) · [GEO-066 Bloc arrondi d'altération](../../05-forest-boulders/GEO-066-spheroidally-weathered-corestone/README.md) · [GEO-106 Humus forestier sombre](../../08-forest-soils/GEO-106-dark-forest-humus-rich-surface/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md)

## Diagnostic et échelle

L’enterré peut être un résidu en place ou un bloc dans un dépôt. Le collet a des contacts variés, racines et litière éventuelles suivant le profil.

- **Échelle de production** Bloc complet 0,95 × 0,70 × 0,54 m, essais d’enfouissement 0,12–0,26 m. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher un bord enterré vu en rasant, puis un bloc analogue dégagé pour le volume sous le sol. Repérer profondeur et texture au pied.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire le corps entier et un pivot à plan de pose documenté. Préparer un masque de contact basé sur la hauteur réelle et interfaces irrégulières, garder une surface enterrable.
- **PBR, UV et bake** Baker patine de roche, garder séparés les masques de raccord de hauteur, de terre et d’ombre. Vérifier échelle UV du sol dans un patch adjacent.
- **Variantes** Témoin enterré bas, volume plus émergent en pente et bord à litière.

## Implantation, états et rendu Unity

- **Placement** Tester deux pentes et une coupe. Ajuster appuis, écart toléré et zone d’exclusion racines selon terrain. Aucune couronne de terre régulière.
- **Représentation et collisions** Proxy d’appui simplifié sans marcher sur un bord caché. Les bounds incluent le volume d’ancrage, LOD conserve contour au collet.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rechercher halo, lévitation et vraie intersection au rasant à 10–30 cm. Contrôle du contact avant/après LOD.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-09](../../../validation/scenarios.md#rg-09), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-21](../../../validation/scenarios.md#rg-21), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)

Pour engager cette production, utiliser le [prompt de GEO-073](PROMPT.md).
