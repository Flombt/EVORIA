---
id: GEO-025
category: 02-sedimentary
priority: P3
---

# GEO-025 — Marne

**EN** Marl (nom de recherche. Les qualificatifs descriptifs gardent leur portée locale). **Type** lithologie. **Priorité** P3. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Mélange carbonaté et argileux, altération en petits fragments.
- **Usage** Talus sédimentaire compatible.
- **Parent, composants ou comparateurs** Mélange carbonaté et argileux dans un banc distinct.

## Diagnostic et échelle

Assemblage de fraction carbonatée et argileuse. L’écaillage ou désagrégation en fragments fins dépend du banc et du mouillage-séchage. La proportion ne se déduit pas de la fissilité.

- **Échelle de production** Témoin 0,26 × 0,17 × 0,10 m, fragments de talus cibles 5–30 mm. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Prendre frais, fragment humide, écailles de pied et coupe de lit si présente avec largeur mesurée.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Façonner un témoin cohérent avec zones à effritement local autour d’un joint. Préparer un patch d’écailles courtes réutilisable séparément si demandé.
- **PBR, UV et bake** Matériau mat sec, moduler assombrissement et rugosité sur matrice humide. Petites fines au bake, écailles à silhouette en mesh.
- **Variantes** Banc compact, matériau friable en lisière et fines humides en masque.

## Implantation, états et rendu Unity

- **Placement** Talus sédimentaire compatible, fines au pied. Employer une pente cohérente et un test humide sans écoulement duplicatif.
- **Représentation et collisions** Matériau parent et échantillon. Collider global si profil accessible, LOD du patch préserve masse et contact.
- **Profil de carte** valley-granitic = `excluded` · valley-gneissic = `excluded` · valley-sandstone = `conditional` · carbonate-karst = `conditional` · volcanic-suite = `excluded` · mafic-intrusion = `excluded` · metamorphic-complex = `excluded` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier différence avec craie et argilite en coupe. Éviter terre humide uniforme et lamines plaquées.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-02](../../../validation/scenarios.md#rg-02), [RG-10](../../../validation/scenarios.md#rg-10), [RG-26](../../../validation/scenarios.md#rg-26), [RG-30](../../../validation/scenarios.md#rg-30). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Pétrographie et familles](../../../geology/lithologies.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [PBR et optique minérale](../../../materials/pbr-mineral-optics.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Roches clastiques, carbonates, roches siliceuses et termes de classification. Rapport à citer. [British Geological Survey — RCS 3, sediments and sedimentary rocks](../../../sources.md#bgs-sediment)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-025](PROMPT.md).
