---
id: WAT-141
category: 11-tides-estuaries
source_title: "Lagune littorale"
english_alias: "Coastal lagoon"
source_type: "plan d'eau"
kind: Reservoir
priority: Futur
status: Planned
---

# WAT-141 — Lagune littorale

**Alias anglais** Coastal lagoon · **Type** Reservoir · **Priorité** Futur · [Index](../../../index.md#wat-141)

Échange par passe, vent et renouvellement dépendant du profil; eau distincte du large.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Emprise protégée avec passe d’essai étroite. Indiquer profondeur, vent modéré par exposition et temps de renouvellement. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Utiliser un port d’échange et niveau régional, prévoir délai d’équilibre et débit éventuellement réversible. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-139 Chenaux de marée](../WAT-139-reversing-tidal-channel/README.md) · [WAT-145 Mer côtière calme](../../12-marine/WAT-145-calm-coastal-sea/README.md) · [WAT-151 Crique abritée](../../12-marine/WAT-151-sheltered-cove/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer un cycle de passe et microvagues de vent à l’intérieur. Cadrer la séparation visuelle entre milieu interne et large. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface calme et profil optique distinct, modèle de passe via gradient et stockage. Qualifier la salinité à l’emplacement. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder la passe visible et la continuité des niveaux; réduire les bandes de vagues en arrière-plan.

## Contrôles et livrables

Mesurer délai et volume échangé et comparer le contraste de surface lagune/extérieur.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T35](../../../validation/scenarios.md#t35) · [T44](../../../validation/scenarios.md#t44) · [T53](../../../validation/scenarios.md#t53).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/coasts-and-marine.md) · [NOAA, marées](../../../sources.md#noaa) · [SHOM, surcote](../../../sources.md#shom). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
