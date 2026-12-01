---
id: WAT-077
category: 05-standing-water
source_title: "Bras mort de rivière"
english_alias: "River oxbow"
source_type: "plan d'eau"
kind: Reservoir
priority: V2
status: Planned
---

# WAT-077 — Bras mort de rivière

**Alias anglais** River oxbow · **Type** Reservoir · **Priorité** V2 · [Index](../../../index.md#wat-077)

Ancien méandre isolé ou connecté lors de crue, faible courant et végétation de bord.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Ancien méandre avec seuil de reconnexion et profondeur basse. Mesurer échanges fluviaux en état normal et en crue illustrée. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Garder sortie saisonnière selon cote du chenal, ou isoler la mare pendant le bas niveau. Délimiter les habitats des rives. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-034 Méandre de rivière](../../03-rivers-junctions/WAT-034-river-meander/README.md) · [WAT-069 Bassin de rivière latéral](../WAT-069-river-side-pool/README.md) · [WAT-127 Crue de rivière](../../10-hydrologic-states/WAT-127-river-flood/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer une mise en eau transitoire puis des rides locales de plan calme. Observer la même berge avant et après connexion. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Inversion éventuelle des échanges paramétrée et surface statique sur aire isolée. Profil de végétation plausible au niveau. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver seuil et contour, réduire détaillage des échanges avant réapparition de l’eau connectée.

## Contrôles et livrables

Prouver que la cote de reconnexion gouverne le front et que le courant reste faible hors crue.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T09](../../../validation/scenarios.md#t09) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
