---
id: GEO-006
category: 01-igneous
priority: P3
---

# GEO-006 — Gabbro

**EN** Gabbro (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Grains grossiers sombres, éclats frais distincts de la patine.
- **Usage** Socle mafique alternatif.
- **Parent, composants ou comparateurs** Intrusion mafique, plagioclase et pyroxène selon témoin GEO-055.
- **Fiches liées** [GEO-055 Plagioclase](../../04-minerals-veins/GEO-055-plagioclase/README.md)

## Diagnostic et échelle

Pour le témoin gabbroïque, la texture grenue rend distincts plagioclase et pyroxènes. La patine peut masquer le contraste du cœur. L’olivine demande une source appropriée.

- **Échelle de production** Témoin 0,23 × 0,17 × 0,13 m, grains 2–9 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** S339 17 pour taille et rapport clair-sombre, GeoScenic pour une coupe réellement altérée. Inclure un réglet sur la fraîche.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Imbriquer domaines de plagioclase irrégulièrement orientés et pyroxène sombre. Garder une tranche partiellement recoupée par la fracture du bloc.
- **PBR, UV et bake** Faire lire les reflets de clivage sur quelques grains seulement. Dégrader le brillant local vers la peau mate en gardant les couleurs profondes.
- **Variantes** Cassure sombre translucide localement sur certains grains si source, peau gris terre et lisière de fracture.

## Implantation, états et rendu Unity

- **Placement** Limiter aux intrusions mafiques choisies. Relier les fragments à une exposition parent et paramétrer la patine des faces anciennes.
- **Représentation et collisions** Matériau parent pour bloc et coupe, résumer micro-pics au mip. Le gabbro reste reconnaissable par sa texture même au clay puis en PBR.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `alternate` · mafic-intrusion = `preferred` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Refuser une matrice à texture basaltique uniforme ou une masse métallique. Opposer l’échelle de grains à GEO-010 et GEO-015.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-08](../../../validation/scenarios.md#rg-08), [RG-10](../../../validation/scenarios.md#rg-10). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Nomenclature pétrographique, QAPF/TAS et texture. Rapport de classification à citer. Vérifier les droits de chaque figure. [British Geological Survey — RCS 1, igneous rocks](../../../sources.md#bgs-igneous)
- Échantillon et lame, phases et texture grenue. Réemploi des médias à vérifier. [Open University — S339 17 Gabbro](../../../sources.md#ou-gabbro)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-006](PROMPT.md).
