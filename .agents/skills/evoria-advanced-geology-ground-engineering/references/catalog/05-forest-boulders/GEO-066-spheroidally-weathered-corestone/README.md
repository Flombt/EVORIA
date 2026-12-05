---
id: GEO-066
category: 05-forest-boulders
priority: P1
---

# GEO-066 — Bloc arrondi d'altération

**EN** Spheroidally weathered corestone (alias de production). **Type** mesh. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Forme issue d'altération compatible, pas sphère parfaite.
- **Usage** Massif granitique altéré.
- **Parent, composants ou comparateurs** Socle jointé GEO-001, résidu d’altération et arène GEO-102.
- **Fiches liées** [GEO-001 Granite à grain moyen](../../01-igneous/GEO-001-medium-grained-granite/README.md) · [GEO-102 Arène granitique graveleuse](../../07-gravel/GEO-102-gravelly-granitic-grus/README.md)

## Diagnostic et échelle

L’altération sphéroïdale peut progresser davantage aux angles et le long de joints. Le cœur arrondi reste dans une matrice altérée, avec enveloppes discontinues selon témoin.

- **Échelle de production** Bloc 1,15 × 0,88 × 0,68 m, écorce cible localisée 2–7 cm selon analogue. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre l’exemple USGS de Granite Mountains, relever forme du cœur et couche altérée, puis un analogue tempéré à échelle.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Éroder d’abord les coins d’un bloc jointé. Ajouter quelques feuillets partiellement connectés à la peau, pas de coquilles régulières imbriquées.
- **PBR, UV et bake** Peau rugueuse et mate contrastant avec le cœur frais lorsqu’il affleure. Bake fines fentes et garder une écaille qui découpe la silhouette.
- **Variantes** Cœur à écaille résiduelle et version exposée après départ de l’arène.

## Implantation, états et rendu Unity

- **Placement** Mettre en relation avec l’arène et le socle altéré local. Poser partiellement ancré, laisser l’altérite couvrir les zones exposées plausibles.
- **Représentation et collisions** Collision continue de cœur, écailles décoratives. LOD préserve contour résultant des joints d’origine.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `conditional` · valley-sandstone = `preferred` · carbonate-karst = `conditional` · volcanic-suite = `conditional` · mafic-intrusion = `conditional` · metamorphic-complex = `conditional` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Opposer au galet fluvial et rendre coupe patine/cœur. Refuser pelures concentriques parfaites.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-10](../../../validation/scenarios.md#rg-10), [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Construction des blocs](../../../modeling/rock-shapes.md) · [Distribution et ancrage](../../../ecology/placement.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Carte et notices pour un analogue de site français. Lire feuille, échelle et formation avant de rapprocher deux lithologies. Droits de chaque donnée et fond à vérifier. [BRGM — InfoTerre](../../../sources.md#brgm-geology)

Pour engager cette production, utiliser le [prompt de GEO-066](PROMPT.md).
