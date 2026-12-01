---
id: WAT-139
category: 11-tides-estuaries
source_title: "Chenaux de marée"
english_alias: "Reversing tidal channel"
source_type: "segment"
kind: Reach
priority: Futur
status: Planned
---

# WAT-139 — Chenaux de marée

**Alias anglais** Reversing tidal channel · **Type** Reach · **Priorité** Futur · [Index](../../../index.md#wat-139)

Courant réversible lié au gradient de niveau, transition par courant faible et vérification des ports bidirectionnels.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Chenal d’essai de 5–20 m avec sections et cotes de deux réservoirs. Définir cycle complet signé passant par Q=0. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Deux ports bidirectionnels et règle de débit selon gradient de charge avec déphasage possible. Garder tangentes locales de référence. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-140 Estuaire à mélange eau douce/salée](../WAT-140-freshwater-saltwater-estuary/README.md) · [WAT-143 Cycle vives-eaux/mortes-eaux](../WAT-143-spring-neap-tide-cycle/README.md) · [WAT-152 Courant marin de surface](../../12-marine/WAT-152-marine-surface-current/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer des traceurs convergeant, ralentissant puis repartant dans l’autre sens. Afficher phase lente et une renverse à vitesse locale réelle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ de vitesse signé, niveaux régionaux et limites de réseau dédiées. Séparer rides de vent et advection lors de la renverse. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder le signe et la continuité de la renverse à tous les LOD, réduire les traceurs au loin.

## Contrôles et livrables

Tracer Q et niveaux des deux côtés, tester continuité au zéro et cohérence des signes aux ports.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T16](../../../validation/scenarios.md#t16) · [T52](../../../validation/scenarios.md#t52) · [T53](../../../validation/scenarios.md#t53) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
