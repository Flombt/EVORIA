---
id: WAT-125
category: 10-hydrologic-states
source_title: "Étiage"
english_alias: "Seasonal low flow"
source_type: "état"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-125 — Étiage

**Alias anglais** Seasonal low flow · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-125)

Baisse progressive de débit et niveau, bancs exposés, végétation et bande humide cohérentes.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Courbe de baisse d’apport sur un chenal hôte, deux débits et sections. Documenter niveau minimal et zones émergées. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Consommer débit de base et sélectionner les gabarits bas compatibles. Hydrologie maintient sortie, bain résiduel et masque d’humidité. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-043 Rivière à banc de gravier](../../03-rivers-junctions/WAT-043-gravel-bar-river/README.md) · [WAT-126 Débit normal de référence](../WAT-126-baseline-discharge/README.md) · [WAT-134 Assèchement progressif](../WAT-134-progressive-dry-down/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer baisse de cote et apparition d’un banc précédemment noyé. Lire à vitesse réelle le filet restant et le retrait près des clastes. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Interpoler volumes, section et bande de rive. Garder l’étiage distinct du fond sec. Ajuster vitesse selon section et Q, pas par facteur arbitraire. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Espacer calculs du niveau mais lisser le bord et conserver état du banc.

## Contrôles et livrables

Mesurer évolution Q/niveau, surface émergée et humidité qui persiste après baisse.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T11](../../../validation/scenarios.md#t11) · [T12](../../../validation/scenarios.md#t12) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
