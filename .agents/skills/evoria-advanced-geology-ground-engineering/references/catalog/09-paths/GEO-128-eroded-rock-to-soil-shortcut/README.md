---
id: GEO-128
category: 09-paths
priority: P2
---

# GEO-128 — Raccourci roche-terre érodé

**EN** Eroded rock-to-soil shortcut (alias de production). **Type** surface/patch. **Priorité** P2. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Surface nue, fragments détachés et sol aminci.
- **Usage** Pente locale, pas réseau de sentiers artificiel.
- **Parent, composants ou comparateurs** GEO-140, GEO-139, fragments GEO-096 et matrice GEO-110, GEO-113.
- **Fiches liées** [GEO-096 Gravier anguleux local](../../07-gravel/GEO-096-local-angular-gravel/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-113 Horizon C altéré](../../08-forest-soils/GEO-113-weathered-c-horizon/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [GEO-140 Dalle de roche mère](../../11-outcrops/GEO-140-exposed-bedrock-slab/README.md)

## Diagnostic et échelle

L’érosion d’une fine couverture peut exposer roche mère et fragments jointés sur un trajet de pente. L’épaisseur survit dans les creux et zones protégées.

- **Échelle de production** Coupon 3,4 × 1,6 m, sol aminci localement à 1–8 cm comme cible. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher une pente locale avec roche et sol mince sur même parent, section perpendiculaire au passage et repère d’échelle.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire affleurement structurel, plaques de terre en contours d’évidement et fragments aux pieds. Garder opposition amont/aval dans la forme.
- **PBR, UV et bake** Surface de roche de GEO-140, terre variée en hauteur et terreau fin. Masques jouables sur plateaux et couches proches, tester normales.
- **Variantes** Segment aminci et transition vers chemin normal, plus roc dénudé si mesure le met en évidence.

## Implantation, états et rendu Unity

- **Placement** Usage ponctuel documenté dans la topographie de jeu. Limiter la diffusion des raccourcis et vérifier le raccord sur les autres zones.
- **Représentation et collisions** Proxy de pente et mesh de raccord où relief réel, rapporter passage contrôleur. Bake petits fragments et LOD du socle.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Valider profil de pente, contact que le joueur peut marcher, et absence de réseau rectiligne ou de couches flottantes.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-21](../../../validation/scenarios.md#rg-21), [RG-22](../../../validation/scenarios.md#rg-22), [RG-23](../../../validation/scenarios.md#rg-23), [RG-36](../../../validation/scenarios.md#rg-36). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Sols, coupes et sentiers](../../../modeling/soil-and-path-tiles.md) · [Raccords de terrain](../../../materials/terrain-blends.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Exemple de granite altéré le long des joints et de blocs arrondis. Contexte désertique, analogie de processus seulement pour la forêt. Vérifier crédit des figures. [USGS — Spheroidal Weathering and Cathedral Rocks](../../../sources.md#usgs-weather)
- Photos et sections de traces, surfaces, drainage et entretien. Utiliser comme comparateur de mécanisme. Les aménagements bâtis relèvent d’un choix de carte. Vérifier le crédit exact. [USDA Forest Service — Trail Maintenance and Construction Notebook](../../../sources.md#usda-trails)

Pour engager cette production, utiliser le [prompt de GEO-128](PROMPT.md).
