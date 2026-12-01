---
id: WAT-032
category: 03-rivers-junctions
source_title: "Rivière lente profonde"
english_alias: "Deep slow river"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-032 — Rivière lente profonde

**Alias anglais** Deep slow river · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-032)

Surface peu agitée et absorption selon profondeur; vitesse non nulle, pas de texture bleue opaque.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas d’essai de 3–5 m de large avec une mouille d’environ 1 m et vitesse moyenne faible mesurée. Associer absorption au trajet optique. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Relier amont et aval à des cotes et sections stables. Tuile profonde en centre, marges de visibilité contrôlées. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-031 Rivière droite à courant modéré](../WAT-031-moderate-straight-river/README.md) · [WAT-045 Radier et mouille alternés](../WAT-045-riffle-pool-sequence/README.md) · [WAT-074 Lac profond oligotrophe de référence](../../05-standing-water/WAT-074-deep-oligotrophic-lake-optics/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un courant discret par traceurs et observer la cible de contraste sur deux profondeurs sous éclairage identique. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Régler absorption et diffusion du milieu en conservant géométrie, normal map et lumière. Garder un courant de fond non déduit du shimmer. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Diminuer caustiques et transparence du détail profond selon profondeur et budget.

## Contrôles et livrables

Vérifier lecture du courant lent et atténuation du fond au large. Mesurer un échantillon de vitesse et la ligne sous-marine.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T34](../../../validation/scenarios.md#t34) · [T43](../../../validation/scenarios.md#t43) · [T44](../../../validation/scenarios.md#t44) · [T46](../../../validation/scenarios.md#t46).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
