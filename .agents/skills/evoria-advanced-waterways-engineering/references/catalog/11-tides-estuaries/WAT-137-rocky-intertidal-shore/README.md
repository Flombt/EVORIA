---
id: WAT-137
category: 11-tides-estuaries
source_title: "Estran rocheux"
english_alias: "Rocky intertidal shore"
source_type: "zone"
kind: WetlandZone
priority: Futur
status: Planned
---

# WAT-137 — Estran rocheux

**Alias anglais** Rocky intertidal shore · **Type** WetlandZone · **Priorité** Futur · [Index](../../../index.md#wat-137)

Roches, cuvettes et ligne d'eau mobile; embruns et algues uniquement si disponibles.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Transect de rochers et cuvettes de 3–10 m au banc. Relever cotes d’isolement et surfaces frappées par les vagues. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Roches approuvées et arêtes du terrain. Champs d’estran, d’embruns et de mare distincts. Algues seulement si l’asset et le milieu correspondent. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-138 Mare de marée isolée](../WAT-138-isolated-tide-pool/README.md) · [WAT-149 Vagues sur côte rocheuse](../../12-marine/WAT-149-rocky-coast-wave-impact/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer vagues contre quelques faces, retrait et poches résiduelles. Découper une vue pour voir la mare se détacher du niveau commun. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Niveau marin, impact local et rétention de cuvettes. Humidité et matériaux soumis à la météo et à la lumière du monde. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Diminuer particules fines et petites cuvettes visibles à distance. Garder la silhouette et la ligne de mer.

## Contrôles et livrables

Vérifier que les cuvettes ne suivent plus la marée après isolement et que la ligne humide respecte les contacts rocheux.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T50](../../../validation/scenarios.md#t50) · [T52](../../../validation/scenarios.md#t52) · [T54](../../../validation/scenarios.md#t54).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
