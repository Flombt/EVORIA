---
id: GEO-148
category: 12-microhabitats
priority: P1
---

# GEO-148 — Pierre à lichens crustacés

**EN** Rock with crustose lichens (alias de production). **Type** assemblage. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Contours et microreliefs, colonies distinctes.
- **Usage** Surface exposée compatible.
- **Parent, composants ou comparateurs** GEO-072 ou GEO-067 et lichen saxicole crustacé identifié.
- **Fiches liées** [GEO-067 Bloc tabulaire](../../05-forest-boulders/GEO-067-tabular-block/README.md) · [GEO-072 Bloc à patine altérée](../../05-forest-boulders/GEO-072-weathering-rind-block/README.md)

## Diagnostic et échelle

Les lichens crustacés adhèrent au substrat, parfois en croûte très fine. Les formes sont liées au taxon et au support. Une espèce foliacée de l’atlas n’est pas un substitut.

- **Échelle de production** Bloc 0,50 × 0,36 × 0,28 m, colonies cibles 1–12 cm à vérifier sur taxon. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Lire BLS morphologie et fiche de l’espèce documentée en roche. Demander photo rapprochée et front de colonie au réglet.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Définir plages à bords irréguliers, zones disjointes et microrelief physiquement attaché. Réserver petit relief géométrique à colonie atteignant la silhouette et justifiée.
- **PBR, UV et bake** Overlay distinct appliqué par masque aux UV du vrai support. Base Color, normal et rugosité propres au thalle. Vérifier transitions et coût decal versus masque.
- **Variantes** Colonie isolée et coexistence de deux morphologies uniquement si sources compatibles.

## Implantation, états et rendu Unity

- **Placement** Trait de station défini par flore, contexte d’illumination et roche adaptés à l’espèce. Éviter saturation de colonies dans chaque face.
- **Représentation et collisions** Masque plutôt que objets par îlot. Collision du seul support, mips préservant contours principaux sans scintillement.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier que l’état désactivé restitue la roche, pas de foliacé et pas de couches opaques épaisses en bord.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-07](../../../validation/scenarios.md#rg-07), [RG-17](../../../validation/scenarios.md#rg-17), [RG-27](../../../validation/scenarios.md#rg-27), [RG-33](../../../validation/scenarios.md#rg-33). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Distinction crustacé, foliacé et autres types. Crédit et licence des photos à vérifier sur la fiche. [British Lichen Society — Lichen Morphology](../../../sources.md#bls-morphology)
- Affinités de substrat et colonisation des roches. Ne pas déduire une espèce du masque visuel. [British Lichen Society — Lowland Rocks](../../../sources.md#bls-rock)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-148](PROMPT.md).
