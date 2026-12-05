---
id: GEO-147
category: 12-microhabitats
priority: P1
---

# GEO-147 — Pierre à mousse en plaques

**EN** Rock with patchy moss (alias de production). **Type** assemblage. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Support rocheux réutilisé, mousse séparée et volume proche.
- **Usage** Sous-bois humide, Skill flore.
- **Parent, composants ou comparateurs** GEO-063, GEO-073, mousse déterminée dans compétence flore.
- **Fiches liées** [GEO-063 Bloc anguleux isolé](../../05-forest-boulders/GEO-063-isolated-angular-block/README.md) · [GEO-073 Bloc semi-enterré](../../05-forest-boulders/GEO-073-partly-buried-block/README.md)

## Diagnostic et échelle

La mousse reste un organisme sur une surface de support. Les plaques dépendent du taxon, de l’exposition, des humidités et de la capacité d’ancrage. Raffiner la porosité seulement sur preuve.

- **Échelle de production** Bloc 0,65 × 0,46 × 0,38 m, plaques d’emprise cible 5–22 cm selon taxon. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher macro de plaque et marge, relevé du support et de l’échelle. Consulter la fiche de la mousse retenue et sa photo d’observation.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Garder le rocher complet. Générer surfaces d’appui et masques irréguliers, avec épaisseur réelle des touffes près sans recalculer la botanique.
- **PBR, UV et bake** Roche PBR indépendante, masque de colonisation, Blender kit plaque/Instances du skill flore. Harmoniser lumière de contact, jamais albédo définitivement teinté de vert.
- **Variantes** Plaques épaisses et plages de bord fines conditionnées par le taxon retenu, vue avec et sans organisme.

## Implantation, états et rendu Unity

- **Placement** Sous-bois humide par abri, disponibilité de station et support compatible. Pas de règle universelle d’orientation nord. Distinct de l’état humide de la roche.
- **Représentation et collisions** Instances/mask de mousse avec changement de représentation suivant pixels, collision du bloc seulement. Mesurer les surcoûts alpha.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Désactiver mousse et vérifier la roche intacte, contrôle au ras de la marge et des appuis. Écarter couche verte uniforme.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-17](../../../validation/scenarios.md#rg-17), [RG-26](../../../validation/scenarios.md#rg-26), [RG-27](../../../validation/scenarios.md#rg-27), [RG-39](../../../validation/scenarios.md#rg-39). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)
- Taxon et ressources d’observation. Utiliser l’habitat et les images de l’espèce déterminée. Crédit et licence média à vérifier. [MNHN / INPN — Hypnum cupressiforme](../../../sources.md#inpn-hypnum)

Pour engager cette production, utiliser le [prompt de GEO-147](PROMPT.md).
