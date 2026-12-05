---
id: GEO-135
category: 10-sediments
priority: P1
---

# GEO-135 — Dépôt colluvial

**EN** Colluvial deposit (alias de production). **Type** dépôt/patch. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Fragments et terre déplacés par gravité et ruissellement.
- **Usage** Pied de pente.
- **Parent, composants ou comparateurs** GEO-096/GEO-063, sol GEO-110 ou GEO-113 selon parent.
- **Fiches liées** [GEO-063 Bloc anguleux isolé](../../05-forest-boulders/GEO-063-isolated-angular-block/README.md) · [GEO-096 Gravier anguleux local](../../07-gravel/GEO-096-local-angular-gravel/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-113 Horizon C altéré](../../08-forest-soils/GEO-113-weathered-c-horizon/README.md)

## Diagnostic et échelle

Accumulation issue du versant par gravité et processus de pente. Matrice et tri varient, souvent hétérogènes. Lire la source amont et le passage au pied de la pente.

- **Échelle de production** Emprise cible 2,8 × 1,9 m, clastes b 0,02–0,30 m et matrice dépendant du versant. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Photo USGS de zone boisée, chercher vue amont/aval et coupe montrant fragments et matrice à l’échelle.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Former lobe dissymétrique ou remplissage de creux selon topographie. Intégrer clastes partiellement enfouis, tri non uniforme et apports de fines.
- **PBR, UV et bake** Matériau mixte issu du parent. Raccord de hauteur dans matrice et UV locales sur saillies. Éviter boue peinte sur tous les grains.
- **Variantes** Pied de pente à matrice dominante et lentille plus grossière sous rupture locale.

## Implantation, états et rendu Unity

- **Placement** Sous versant d’origine, épaisseur relative adaptée au creux et zones d’évitement du trajet. Garder logique de transfert.
- **Représentation et collisions** Terrain et patch à collision simplifiée, gros éléments séparés pour culling. Mesurer masques et variantes.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Comparer au banc fluvial et à l’éboulis ouvert. Vérifier raccord à la zone source et absence de tri arbitraire.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-20](../../../validation/scenarios.md#rg-20), [RG-21](../../../validation/scenarios.md#rg-21), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols et dépôts](../../../geology/soils-and-deposits.md) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Eau et états de surface](../../../environment/water-weather-and-erosion.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)
- Coupes et photos de pied de versant boisé, provenance et barres d’échelle par figure. Ne pas assimiler toute colluvion à un glissement. [USGS Bulletin 2059-B — Landslides in Colluvium](../../../sources.md#usgs-slope-photo)

Pour engager cette production, utiliser le [prompt de GEO-135](PROMPT.md).
