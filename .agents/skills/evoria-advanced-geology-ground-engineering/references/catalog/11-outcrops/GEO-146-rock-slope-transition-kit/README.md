---
id: GEO-146
category: 11-outcrops
priority: P1
---

# GEO-146 — Talus rocheux de transition

**EN** Rock-slope transition kit (alias de production). **Type** module terrain. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Assemblage roche mère, fragments et sol.
- **Usage** Pied du sommet.
- **Parent, composants ou comparateurs** Socle GEO-139, dépôt GEO-135/GEO-136, sol GEO-113, GEO-110.
- **Fiches liées** [GEO-110 Horizon A organo-minéral](../../08-forest-soils/GEO-110-organo-mineral-a-horizon/README.md) · [GEO-113 Horizon C altéré](../../08-forest-soils/GEO-113-weathered-c-horizon/README.md) · [GEO-135 Dépôt colluvial](../../10-sediments/GEO-135-colluvial-deposit/README.md) · [GEO-136 Éboulis grossier](../../10-sediments/GEO-136-coarse-talus-scree/README.md) · [GEO-139 Affleurement rocheux fracturé](../../11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md)

## Diagnostic et échelle

Raccord graduel du socle en place vers fragments déplacés et sol. La pente, la taille et la densité de clastes changent en travers de la transition.

- **Échelle de production** Kit témoin 3,5 × 2,5 × 1,6 m, clastes selon pente parent et module. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Chercher pied de versant sous un socle identifiable, coupe et photo suivant la pente avec échelle des fragments.
- **État des preuves** référentiel consulté, spécimen individuel à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Employer deux à trois pièces complémentaires, avec socle continu, groupes de fragments et poches de sol à relief réel. Garder masques de reprise pour les bords.
- **PBR, UV et bake** Matières homogènes avec les parents. Effacer coutures par hauteur et détail de sol plutôt que teinte de ruban. Normales cohérentes entre pièces.
- **Variantes** Transition abrupte près d’une rupture et variante diffuse à pied plus couvert.

## Implantation, états et rendu Unity

- **Placement** Pied du sommet, chemin haut et transition vers matrice, partie hors trajet selon pentes. Profils futurs selon même logique de débit.
- **Représentation et collisions** Culling par module, collider d’enveloppe compatible avec terrain et grosses pièces si réellement utiles. Contrôle LOD aux interfaces.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Rejouer les contacts à plusieurs pentes, refuser talus uniforme et discontinuité de collisions au raccord.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-14](../../../validation/scenarios.md#rg-14), [RG-15](../../../validation/scenarios.md#rg-15), [RG-21](../../../validation/scenarios.md#rg-21), [RG-35](../../../validation/scenarios.md#rg-35), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Dépôts superficiels et contexte géomorphologique. Document de classification à citer. [British Geological Survey — RCS 4, superficial deposits](../../../sources.md#bgs-deposits)
- Exemples cartographiés de colluvions et terrasses. Figures ou photos selon crédit USGS. [USGS Bulletin 2123 — Surficial Geology](../../../sources.md#usgs-colluvium)
- Coupes et photos de pied de versant boisé, provenance et barres d’échelle par figure. Ne pas assimiler toute colluvion à un glissement. [USGS Bulletin 2059-B — Landslides in Colluvium](../../../sources.md#usgs-slope-photo)

Pour engager cette production, utiliser le [prompt de GEO-146](PROMPT.md).
