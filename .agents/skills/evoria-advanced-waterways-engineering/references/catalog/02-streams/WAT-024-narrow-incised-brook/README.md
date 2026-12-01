---
id: WAT-024
category: 02-streams
source_title: "Ruisseau encaissé étroit"
english_alias: "Narrow incised brook"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-024 — Ruisseau encaissé étroit

**Alias anglais** Narrow incised brook · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-024)

Berges abruptes, faible largeur, ombrage prononcé; animation lisible même avec lumière indirecte.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupe asymétrique de 0,25–0,65 m de large à tester, talus abrupts. Documenter la perte de section liée à leur inclinaison. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Fixer le thalweg et l’emprise des deux parois avec interfaces GEO. Prévoir les sorties de raccord avec section stable. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-141 Paroi de ravin](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-141-ravine-wall-kit/README.md) · [WAT-092 Berge rocheuse](../../07-banks-beds/WAT-092-rocky-bank-interface/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Construire coupe et socle, puis observer les mouvements en vue haute et au ras sous ombre de canopée. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Faire lire les vitesses et le reflet indirect par normales dynamiques. Éclairage et acquisition de profondeur cohérents avec la passe. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier rives et collisions loin du joueur, conserver contour et contraste à petite échelle.

## Contrôles et livrables

Vérifier que le tronçon reste lisible sous diffuse, lune ou couvert, avec mesures de cote et sans couler dans les rives.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T04](../../../validation/scenarios.md#t04) · [T25](../../../validation/scenarios.md#t25) · [T42](../../../validation/scenarios.md#t42).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
