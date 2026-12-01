---
id: WAT-047
category: 04-waterfalls
source_title: "Cascade basse sur seuil"
english_alias: "Low bedrock waterfall"
source_type: "chute"
kind: Fall
priority: V1
status: VisualReview
---

# WAT-047 — Cascade basse sur seuil

**Alias anglais** Low bedrock waterfall · **Type** Fall · **Priorité** V1 · [Index](../../../index.md#wat-047)

Lèvre, lame mince, chute courte, impact et écume transitoire; deux ports à altitudes différentes.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc de seuil de 0,25–0,75 m de chute à valider. Mesurer Q, largeur mouillée, épaisseur de lame et aire réceptrice. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lèvre GEO-143, port d’approche et port aval à cotes différentes. Définir zone non connectable pendant le saut et exutoire du bassin. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-143 Ledge de cascade (ressaut rocheux)](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-143-waterfall-bedrock-step/README.md) · [WAT-014 Ruisseau droit en pente douce](../../02-streams/WAT-014-gentle-gradient-brook/README.md) · [WAT-062 Bassin de réception de cascade](../WAT-062-waterfall-plunge-pool/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Segmenter approche, lèvre, lame, impact et reprise. En Solid, faire évoluer réellement les contours, les sections et la forme du pied. Comparer les deux bords et les raccords sur la timeline. Si détachement ou impact change la topologie, isoler un domaine de référence FLIP/APIC. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Mesh animé de lame et shader avec épaisseur, VFX local et sortie raccordée à la surface du bassin. Étiage par profil et largeur active. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Garder arc, zone d’impact et rythme. Réduire brume et finesse de gouttes en premier.

## Contrôles et livrables

Prouver cotes et continuité amont/aval, épaisseur en profil et synchronisation de la lame et du pied au ralenti puis à vitesse réelle.

Dans le `.blend`, prévoir lame 3D éditable, contrôles d’approche, de lèvre et de bassin, effets synchronisés et ports. Vérifier profils de lame et délais d’impact aux instants repères selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T21](../../../validation/scenarios.md#t21) · [T34](../../../validation/scenarios.md#t34) · [T36](../../../validation/scenarios.md#t36) · [T39](../../../validation/scenarios.md#t39) · [T40](../../../validation/scenarios.md#t40) · [T41](../../../validation/scenarios.md#t41) · [T45](../../../validation/scenarios.md#t45) · [T61](../../../validation/scenarios.md#t61).

[Exemple métrique de raccord et d’impact](../../../validation/catalog-checks.md#chute-bassin-et-lit-humide)

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/waterfalls.md) · [APIC et PBF](../../../sources.md#apic) · [Blender](../../../sources.md#blender). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)

## Livraison du banc v1

Les profils nominal et étiage ont des témoins métriques, une source Blender et un composant Unity. La compatibilité avec GEO-143, WAT-014 et WAT-062 est au statut `NotTested`. [Rapport de production](../../../../../../../docs/art/waterways/WAT-047/RAPPORT.md) · [Manifest](../../../../../../../ArtSource/Waterways/WAT-047/manifest.json)

[Observations V2 sur le lot existant](../../../../../../../docs/validation/WATERWAYS_PHYSICS_FIRST.md#wat-047)
