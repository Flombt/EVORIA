---
id: WAT-088
category: 06-wetlands
source_title: "Lit humide sans eau libre"
english_alias: "Wet bed with no free water"
source_type: "état"
kind: StateProfile
priority: V1
status: Planned
---

# WAT-088 — Lit humide sans eau libre

**Alias anglais** Wet bed with no free water · **Type** StateProfile · **Priorité** V1 · [Index](../../../index.md#wat-088)

Support saturé, réflexion modifiée et petits films selon masque; pas de volume d'eau fictif.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Support saturé sans profondeur d’eau positive, coupon de 1–3 m. Définir saturation et temps de retour au matériau sec. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** État applicable à un lit hôte, champs humidité et éventuels microfilms avec statut. Aucun port autonome. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-028 Ruisseau temporaire](../../02-streams/WAT-028-ephemeral-brook/README.md) · [WAT-087 Nappe d'eau sur dalle rocheuse](../WAT-087-rock-sheet-runoff/README.md) · [WAT-134 Assèchement progressif](../../10-hydrologic-states/WAT-134-progressive-dry-down/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Observer retrait d’eau, baisse de brillance du support et quelques contacts de film là où la topographie le justifie. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Réponse PBR humide selon masque et état, requête Dry en absence d’eau libre. Éviter les volumes et reflets de lac. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Mettre à jour humidité à pas faible, garder une transition stable du mouillé au sec.

[Exemple de profil d’humidité sans géométrie propre](../../../../assets/examples/WAT-088-wet-bed-state.json)

## Contrôles et livrables

Vérifier en vue 3D que le fond reste identique et que l’humidité revient au niveau prévu. Au stade sans eau libre, consigner profondeur nulle, `hasFreeWater: false` et l’état attendu `Dry`. L’exécution de la requête T58 relève d’une intégration avec fournisseur.

Dans le `.blend`, prévoir profil d’état réutilisable, chronologie et données de transition, avec démo animée sur le même support. Vérifier témoin initial, état modifié et retour lorsque pertinent selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T12](../../../validation/scenarios.md#t12) · [T40](../../../validation/scenarios.md#t40) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
