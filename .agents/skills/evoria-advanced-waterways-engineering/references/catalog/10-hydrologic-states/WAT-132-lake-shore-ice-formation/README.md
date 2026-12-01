---
id: WAT-132
category: 10-hydrologic-states
source_title: "Gel de bordure de lac"
english_alias: "Lake shore ice formation"
source_type: "état"
kind: StateProfile
priority: V2
status: Planned
---

# WAT-132 — Gel de bordure de lac

**Alias anglais** Lake shore ice formation · **Type** StateProfile · **Priorité** V2 · [Index](../../../index.md#wat-132)

Glace progressive sur zones favorables, phase solide et surface liquide séparées; pas de gel instantané universel.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de berges abritées avec température, niveau et épaisseur de glace déclarées. Choisir la vitesse de formation ou un time-lapse étiqueté. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Glace et eau liquide séparées, fournir limites de phase et substrat. Exposer zone de glace au consommateur dans les tests. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-067 Bassin miroir forestier](../../05-standing-water/WAT-067-forest-mirror-pool/README.md) · [WAT-076 Lac de montagne](../../05-standing-water/WAT-076-mountain-lake/README.md) · [WAT-133 Dégel et plaques flottantes](../WAT-133-ice-breakup-and-drifting-floes/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer une avancée progressive du bord au large et quelques ondulations au-delà. Gros plan du bord à vitesse réelle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Données de phase des fluides, matériau de glace et eau sous-jacente. Bornes de collision selon produit et contrôle de query. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Réduire tessellation et diffusion lointaine, conserver limites de phase et surface liquide visible.

## Contrôles et livrables

Mesurer position du front et transitions d’optique, vérifier le retour de la requête près du bord et absence de gel universel.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T35](../../../validation/scenarios.md#t35) · [T46](../../../validation/scenarios.md#t46) · [T51](../../../validation/scenarios.md#t51) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../hydrology/network-and-states.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec) · [USACE, stabilité](../../../sources.md#cfl). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
