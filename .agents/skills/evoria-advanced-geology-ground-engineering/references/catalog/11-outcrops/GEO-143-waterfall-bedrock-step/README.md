---
id: GEO-143
category: 11-outcrops
priority: P1
---

# GEO-143 — Ledge de cascade (ressaut rocheux)

**EN** Waterfall bedrock step (alias de production). **Type** module terrain. **Priorité** P1. [Statut et profil dans le catalogue](../../../catalog-index.md).

## Données de l’annexe

- **Visuel** Palier et chute, géométrie guidant l'eau.
- **Usage** Cascade principale, interface fluides.
- **Parent, composants ou comparateurs** GEO-141, GEO-140, roche mère du secteur et fluides pour lame.
- **Fiches liées** [GEO-140 Dalle de roche mère](../../11-outcrops/GEO-140-exposed-bedrock-slab/README.md) · [GEO-141 Paroi de ravin](../../11-outcrops/GEO-141-ravine-wall-kit/README.md)

## Diagnostic et échelle

Ressaut rocheux dont la lèvre, le palier et le pied guident l’écoulement. Un ressaut peut être lié au débité ou à l’érosion différentielle, suivant site.

- **Échelle de production** Module cible 3,8 × 2,7 × 1,9 m, lèvre et chenal aux cotes hydro du site. Les dimensions de scène et d’éprouvette sont des cibles ajustables. Les classes nommées suivent la convention indiquée.
- **Preuve à rechercher** Comparer photos de cascades rocheuses USGS et un tracé de sections amont/aval. Relever la vraie arête de séparation et l’échelle du pied.
- **État des preuves** collection ou exemple visuel indiqué, témoin local à qualifier. Les paramètres physiques absents du témoin restent à vérifier. Les propriétés sans objet pour ce type d’asset peuvent être renseignées comme non applicables.

## Construction, variation et surface

- **Blender** Façonner palier et chute avec deux bords irréguliers. Publier sections, courbe de lèvre et volumes d’obstacle, sans intégrer d’eau au mesh.
- **PBR, UV et bake** PBR de roche avec limites mouillées dynamiques. Alterner roughness aux surfaces abritées et immergées, shader fluide garde ses réfractions/reflets.
- **Variantes** Écoulement par lèvre principale et variante avec déviation latérale dans section documentée.

## Implantation, états et rendu Unity

- **Placement** Aligner débit, datum et jonction au ravin. Tester des chemins aval cohérents, valeurs de test identifiées si fournisseur absent.
- **Représentation et collisions** Mesh de roche modulaire et collider de surface simplifié, dissocié du fluide et mousse. LOD protège lèvre et saillies d’eau.
- **Profil de carte** valley-granitic = `preferred` · valley-gneissic = `preferred` · valley-sandstone = `preferred` · carbonate-karst = `preferred` · volcanic-suite = `preferred` · mafic-intrusion = `preferred` · metamorphic-complex = `preferred` · peat-wetland = `excluded`. [Conditions des profils](../../../geology/valley-profiles.md)
- **États** Appliquer uniquement les champs et masques pertinents du [contrat terrain, météo et fluides](../../../environment/contracts.md).

## Validation

Vérifier position de séparation, pas d’eau passant dans le solide ou montant, et raccord stable en variation du niveau.

Vérifier en vue 3D sous le profil d’aperçu adapté. Utiliser le [plateau blanc](../../../validation/white-stage.md) lorsque le contact ou le cadrage d’échelle le justifie. Pour une validation en contexte demandée, choisir les cas pertinents parmi [RG-24](../../../validation/scenarios.md#rg-24), [RG-25](../../../validation/scenarios.md#rg-25), [RG-31](../../../validation/scenarios.md#rg-31), [RG-33](../../../validation/scenarios.md#rg-33), [RG-40](../../../validation/scenarios.md#rg-40). [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first) · [Modules de paroi et de berge](../../../modeling/cliff-and-bank-modules.md) · [Fractures et altération](../../../modeling/fractures-and-weathering.md) · [Contrats de projet](../../../environment/contracts.md) · [Intégration Unity](../../../unity/delivery.md).

## Références

- Descriptions de discontinuités, ouvertures et remplissages. Pour une photo à l’échelle, compléter avec une collection de terrain. [British Geological Survey — Discontinuities and fillings](../../../sources.md#bgs-joints)
- Exemples de ressauts et d’érosion. Citer l’auteur et contrôler les droits des médias par crédit. [USGS Yellowstone Volcano Observatory — Waterfalls and bedrock](../../../sources.md#usgs-waterfall)
- Observation de géométrie structurale et érosion fluviale dans le site étudié. Exemple de processus, à confronter à l’analogue de la vallée. [USGS — Relationship of joints and stream drainage](../../../sources.md#usgs-joint-drain)

Pour engager cette production, utiliser le [prompt de GEO-143](PROMPT.md).
