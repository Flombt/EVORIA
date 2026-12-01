---
id: WAT-062
category: 04-waterfalls
source_title: "Bassin de réception de cascade"
english_alias: "Waterfall plunge pool"
source_type: "transition/bassin"
kind: Reservoir
priority: V1
status: Planned
---

# WAT-062 — Bassin de réception de cascade

**Alias anglais** Waterfall plunge pool · **Type** Reservoir · **Priorité** V1 · [Index](../../../index.md#wat-062)

Jet plongeant, zone d'aération, remous puis sortie calme; mousse évacuée, pas de croissance illimitée.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de cuvette de 2–6 m suivant hauteur de chute et débit. Profiler zone d’aération et profondeur suffisante au point d’impact. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Recevoir jet ou lame sur domaine d’impact et produire sortie calme. Définir cote, emprise et V(niveau). Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-047 Cascade basse sur seuil](../WAT-047-low-bedrock-waterfall/README.md) · [WAT-119 Écume d'impact de chute](../../09-water-effects/WAT-119-waterfall-impact-foam/README.md) · [WAT-120 Bulles submergées](../../09-water-effects/WAT-120-submerged-bubbles/README.md) · [WAT-078 Déversoir naturel de lac](../../05-standing-water/WAT-078-natural-lake-spillway/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer jet plongeant, zone de bulles, recirculation du pied et trajectoire de mousse jusqu’à dissipation. Ajouter une coupe sous la surface. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Pool ou surface locale compatible, VFX de bulles et impact attachés au jet. Distribuer le flux vers l’aval et garder eau claire en périphérie si pertinente. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Éteindre d’abord bulles fines hors cadre puis réduire la densité de brume, garder seuil et remous principaux.

[Gabarit du bassin et raccord avec WAT-047](../../../validation/catalog-checks.md#chute-bassin-et-lit-humide)

## Contrôles et livrables

Mesurer Q entrant/sortant, niveau de régime, durée de vie de l’écume et résidu au bassin. Contrôler le raccord aval.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T21](../../../validation/scenarios.md#t21) · [T36](../../../validation/scenarios.md#t36) · [T37](../../../validation/scenarios.md#t37) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
