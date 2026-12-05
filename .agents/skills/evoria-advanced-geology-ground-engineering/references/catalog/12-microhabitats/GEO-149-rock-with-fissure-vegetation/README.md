---
id: GEO-149
category: 12-microhabitats
priority: P1
---

# GEO-149 — Roche à végétation de fissure

**EN** Rock with fissure vegetation (alias de production). **Type** assemblage. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Fissure géométrique et points d'ancrage.
- **Usage** Sommet et paroi, Skill flore.
- **Parent, composants ou comparateurs** GEO-070/GEO-139, petite poche GEO-110 et végétal de fissure validé par flore.
- **Fiches liées** [GEO-070 Bloc à fissures profondes](../../05-forest-boulders/GEO-070-deeply-fissured-boulder/README.md) · [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md)

## Diagnostic et échelle

Les fissures peuvent retenir des fines et offrir portance, abri et humidité locaux. Choisir une station et un taxon avec support attesté. Pas d’hypothèse commune à toutes les plantes.

- **Échelle de production** Bloc ou module 0,85 × 0,62 × 0,48 m, ouverture cible 2–9 cm adaptée à l’attache. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher fissure naturellement colonisée avec coupe latérale, identifier l’espèce et photographier le point d’attache. Lire la fiche flore locale si elle correspond.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Creuser une fente qui va au-delà du masque, modeler une poche de sédiment non suspendue et publier points d’ancrage et zones interdites.
- **PBR, UV et bake** Roche et sol à échelle cohérente, joints avec vraie ombre. Végétal et réponse vent de flore, matériau minéral en fonction de l’eau partagée.
- **Variantes** Fissure simple ombragée et sortie exposée avec organisme adapté, si prouvé.

## Implantation, états et rendu Unity

- **Placement** Sur sommet ou paroi compatible, contraintes d’orientation et profondeur saine. Contacter les racines sans traversée de plein au point d’ancrage.
- **Représentation et collisions** Garder objets et LOD du végétal séparés. Collider de la masse seulement, contrôler poche et lisière au LOD de la roche.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `conditional`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Désactiver plante pour regarder poche et ancre, tester vue de revers et pas de tiges en sortie d’un pan plein.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-16](../../../validation/scenarios.md#rg-16), [RG-18](../../../validation/scenarios.md#rg-18), [RG-27](../../../validation/scenarios.md#rg-27), [RG-35](../../../validation/scenarios.md#rg-35). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Racines et organismes](../../../ecology/biological-interfaces.md) · [Distribution et ancrage](../../../ecology/placement.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Diversité des sols forestiers européens et facteurs. Crédit EEA et droits spécifiques des documents à contrôler. [EEA/FISE — Characteristics of forest soils](../../../sources.md#fise-soil)
- Collections authentiques, affleurements, lames et carottes. GeoScenic annoncé pour usages non commerciaux. Carottes et lames BGS sous OGL avec mention UKRI prescrite. Consigner le crédit, le droit et l’échelle du média exact. [British Geological Survey — GeoScenic et BRITROCKS](../../../sources.md#bgs-images)

Pour engager cette production, utiliser le [prompt de GEO-149](PROMPT.md).
