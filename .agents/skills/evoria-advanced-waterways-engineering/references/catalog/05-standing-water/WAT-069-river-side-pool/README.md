---
id: WAT-069
category: 05-standing-water
source_title: "Bassin de rivière latéral"
english_alias: "River side pool"
source_type: "plan d'eau"
kind: Reservoir
priority: V2
status: Planned
---

# WAT-069 — Bassin de rivière latéral

**Alias anglais** River side pool · **Type** Reservoir · **Priorité** V2 · [Index](../../../index.md#wat-069)

Connexion au chenal par une entrée étroite, échanges et remous localisés; niveau commun si connecté.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Bassin latéral de 3–8 m avec passe d’essai de 0,3–1 m. Caler l’échange selon cotes et stockage au lieu d’un fort courant partout. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Port d’échange bidirectionnel si relié au chenal. La zone de mélange reste près de la passe et la cote compatible avec la charge. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-031 Rivière droite à courant modéré](../../03-rivers-junctions/WAT-031-moderate-straight-river/README.md) · [WAT-089 Poche de stagnation derrière obstacle](../../06-wetlands/WAT-089-obstacle-slackwater-pocket/README.md) · [WAT-116 Remous derrière obstacle](../../09-water-effects/WAT-116-obstacle-eddy/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer entrants, recirculation du bord et volume presque stationnaire au fond du bassin. Garder le chenal visible dans la vue 3D. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Même niveau moyen conditionné par connexion. Couche locale de courant et volume avec une requête sélectionnant bon corps. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire détail dans zone isolée. Garder mouvement et transparence lisibles à l’ouverture.

## Contrôles et livrables

Mesurer débit net pendant équilibrage et absence de rupture au port. Tester les échanges après variation de cote fluviale.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T19](../../../validation/scenarios.md#t19) · [T37](../../../validation/scenarios.md#t37) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
