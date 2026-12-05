---
id: GEO-040
category: 03-metamorphic
priority: P3
---

# GEO-040 — Migmatite

**EN** Migmatite (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Veines claires irrégulières et domaines sombres.
- **Usage** Socle de haut grade alternatif.
- **Parent, composants ou comparateurs** Socle métamorphique de haut grade. Comparer GEO-037 et filon GEO-008.
- **Fiches liées** [GEO-008 Pegmatite granitique](../../01-igneous/GEO-008-granitic-pegmatite/README.md) · [GEO-037 Gneiss rubané](../../03-metamorphic/GEO-037-banded-gneiss/README.md)

## Diagnostic et échelle

Migmatite avec domaines clairs et sombres selon le témoin. Des leucosomes irréguliers peuvent porter quartz/feldspath. La position et la signification des domaines dépendent du faciès.

- **Échelle de production** Témoin 0,32 × 0,22 × 0,15 m, domaines clairs cibles 1–8 cm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher coupe plissée et tranche de migmatite authentiques, avec légende des domaines et échelle.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Construire rubans et poches claires connectés, discontinuités et plis asymétriques sur un volume. Échantillonner une zone où domaines diffus et nets coexistent.
- **PBR, UV et bake** Masques couplés au champ de déformation, grains clairs et sombres séparés. Orienter microrelief de la partie foliée dans son repère.
- **Variantes** Lenticulaire et plissé, avec test continu ou ramifié selon la coupe.

## Implantation, états et rendu Unity

- **Placement** Uniquement profil de haut grade documenté. Continuer les plis au raccord sans aligner les pièces au hasard.
- **Représentation et collisions** LOD garde grandes limites et troncatures, slot partagé si une carte suffit. Collision d’assemblage hôte.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `conditional` · valley-sandstone = `excluded` · carbonate-karst = `excluded` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier que le motif traduit des domaines de roche. Écarter le marbré peint ou une simple veine rectiligne répétée.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-03](../../../validation/scenarios.md#rg-03), [RG-04](../../../validation/scenarios.md#rg-04), [RG-33](../../../validation/scenarios.md#rg-33). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Fabrique, protolithe, schistes et roches recristallisées. Rapport à citer, droits des figures à vérifier. [British Geological Survey — RCS 2, metamorphic rocks](../../../sources.md#bgs-meta)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-040](PROMPT.md).
