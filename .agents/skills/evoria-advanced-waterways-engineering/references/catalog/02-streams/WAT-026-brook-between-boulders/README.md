---
id: WAT-026
category: 02-streams
source_title: "Ruisseau entre blocs"
english_alias: "Brook between boulders"
source_type: "segment"
kind: Reach
priority: V1
status: Planned
---

# WAT-026 — Ruisseau entre blocs

**Alias anglais** Brook between boulders · **Type** Reach · **Priorité** V1 · [Index](../../../index.md#wat-026)

Courant se séparant autour des blocs et se rejoignant; champ vectoriel sans intersection solide.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon de 4–8 m, deux chenaux locaux autour d’un bloc partiellement immergé. Mesurer A1 et A2 au passage étroit. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Un port par bout. À l’intérieur, partager le débit selon sections et pertes, puis réunir les veines. Ancrer les volumes GEO. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-086 Bloc de rivière émoussé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-086-rounded-river-boulder/README.md) · [WAT-116 Remous derrière obstacle](../../09-water-effects/WAT-116-obstacle-eddy/README.md) · [WAT-118 Mousse de surface advectée](../../09-water-effects/WAT-118-advected-surface-foam/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer traceurs, séparation, sillage et recombinaison. Mettre un repère de position de bloc et comparer une coupe sans obstacle. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ déflecté ou solveur local si utile, foam seulement sur zones d’agitation, substrat mouillé au contact du bloc. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Substituer un champ précalculé validé au solveur local si l’obstacle est fixe. Réduire mousse de loin.

## Contrôles et livrables

Mesurer Q1+Q2 et vérifier une distance de sécurité entre trajectoires et surface solide au niveau maximal.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T05](../../../validation/scenarios.md#t05) · [T07](../../../validation/scenarios.md#t07) · [T26](../../../validation/scenarios.md#t26) · [T37](../../../validation/scenarios.md#t37).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
