---
id: WAT-015
category: 02-streams
source_title: "Ruisseau forestier sinueux"
english_alias: "Winding forest brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-015 — Ruisseau forestier sinueux

**Alias anglais** Winding forest brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-015)

Courbe de faible rayon adaptée au gabarit, vitesse distribuée et berge extérieure plus sollicitée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Tronçon témoin de 8–14 m avec rayon mesuré et marge entre rives. Protéger la section minimale au sommet de courbure. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Associer deux tangentes de pose et une emprise de berge. Prévoir l’espace extérieur selon relief et érosion apparente. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-152 Patch de rive roche-gravier-végétation](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/12-microhabitats/GEO-152-riparian-rock-gravel-vegetation-patch/README.md) · [WAT-016 Virage gauche de ruisseau](../WAT-016-left-brook-bend/README.md) · [WAT-017 Virage droit de ruisseau](../WAT-017-right-brook-bend/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Balayer des sections orientées par spline et mettre en mouvement un champ distribué en largeur. Observer le centre et la berge extérieure simultanément. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh continu ou Custom selon pose. Caler un profil de vitesse latérale et une bande humide sur la rive la plus sollicitée. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier la spline hors gros plans en contrôlant dérive de section et échelle optique.

## Contrôles et livrables

Mesurer le rayon et l’écart de coupe, montrer que les traceurs suivent le chenal dans le virage.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T18](../../../validation/scenarios.md#t18) · [T23](../../../validation/scenarios.md#t23) · [T25](../../../validation/scenarios.md#t25) · [T32](../../../validation/scenarios.md#t32).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
