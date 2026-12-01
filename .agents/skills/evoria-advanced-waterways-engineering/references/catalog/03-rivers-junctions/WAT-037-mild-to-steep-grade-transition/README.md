---
id: WAT-037
category: 03-rivers-junctions
source_title: "Transition faible vers forte pente"
english_alias: "Mild to steep grade transition"
source_type: "transition"
kind: Transition
priority: V1
status: Planned
---

# WAT-037 — Transition faible vers forte pente

**Alias anglais** Mild to steep grade transition · **Type** Transition · **Priorité** V1 · [Index](../../../index.md#wat-037)

Raccord progressif du fond et de la surface; pas de marche sauf seuil choisi.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Profil spline sur 4–10 m avec deux pentes nominales et rayon de transition. Mesurer cote et continuité de la dérivée. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ports fixés à des pentes documentées, fond et surface raccordés simultanément. Traiter un seuil comme chute dédiée si présent. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-014 Ruisseau droit en pente douce](../../02-streams/WAT-014-gentle-gradient-brook/README.md) · [WAT-038 Transition pente vers plat](../WAT-038-steep-to-flat-grade-transition/README.md) · [WAT-047 Cascade basse sur seuil](../../04-waterfalls/WAT-047-low-bedrock-waterfall/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Échantillonner une coupe longitudinale adoucie. Animer traceurs et profondeur en suivant les sections et conditions aux limites. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh d’eau sur spline inclinée, régime et niveau issus du profil. Distinguer vitesse normalisée et transport réel aux extrémités. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Contrôler la perte d’angle au LOD par profils et échantillons choisis.

## Contrôles et livrables

Mesurer les pentes et la hauteur du fond, vérifier la continuité de la surface au changement et aux ports.

Dans le `.blend`, prévoir deux profils ou classes d’extrémité et méthode de raccord contrôlée. Vérifier mesures des deux extrémités et absence de couture selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T04](../../../validation/scenarios.md#t04) · [T20](../../../validation/scenarios.md#t20) · [T24](../../../validation/scenarios.md#t24) · [T32](../../../validation/scenarios.md#t32).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
