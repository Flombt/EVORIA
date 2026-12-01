---
id: WAT-048
category: 04-waterfalls
source_title: "Cascade de 2 à 4 m"
english_alias: "Two to four metre waterfall"
source_type: "chute"
kind: Fall
priority: V1
status: Planned
---

# WAT-048 — Cascade de 2 à 4 m

**Alias anglais** Two to four metre waterfall · **Type** Fall · **Priorité** V1 · [Index](../../../index.md#wat-048)

Rideau discontinu, gravité et accélération, bassin récepteur dimensionné; simulation locale de référence.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Hauteur 2–4 m selon annexe. Prendre 3 m comme cas témoin. Relever la distance de chute, Q et couverture de la lèvre. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Caler lèvre, bassin profond, descente, sortie et emprise d’embruns. Changer de gabarit au-delà de la hauteur validée. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-062 Bassin de réception de cascade](../WAT-062-waterfall-plunge-pool/README.md) · [WAT-122 Brume de cascade](../../09-water-effects/WAT-122-waterfall-mist/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Simuler un domaine de référence 3D à débit stable, inclure air entraîné, rupture des lames et impact. Montrer trois quarts et profil latéral. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Utiliser lame par bandes volumétriques, normales advectées, FX d’impact et brume. Un cache local est un choix mesuré et passe T56. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier la lame et réduire volumes à moyenne distance, réserver particules fines au pied proche.

## Contrôles et livrables

Comparer chute réelle à l’enveloppe balistique indicative, mesurer temps d’arrivée et garder une sortie de bassin stable.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T24](../../../validation/scenarios.md#t24) · [T36](../../../validation/scenarios.md#t36) · [T56](../../../validation/scenarios.md#t56) · [T61](../../../validation/scenarios.md#t61).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
