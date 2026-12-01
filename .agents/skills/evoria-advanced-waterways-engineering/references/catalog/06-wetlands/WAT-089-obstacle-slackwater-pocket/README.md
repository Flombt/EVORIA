---
id: WAT-089
category: 06-wetlands
source_title: "Poche de stagnation derrière obstacle"
english_alias: "Obstacle slackwater pocket"
source_type: "zone"
kind: WetlandZone
priority: V1
status: Planned
---

# WAT-089 — Poche de stagnation derrière obstacle

**Alias anglais** Obstacle slackwater pocket · **Type** WetlandZone · **Priorité** V1 · [Index](../../../index.md#wat-089)

Faible vitesse derrière un bloc, échanges avec courant principal et dépôt éventuel.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Poche témoin de moins de quelques mètres derrière un bloc. Estimer vitesse propre, débit d’échange et temps de résidence. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Partager le niveau du cours d’eau lorsque connecté. Définir zone de recirculation, échange et matière déposée éventuelle. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-086 Bloc de rivière émoussé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/06-river-stones/GEO-086-rounded-river-boulder/README.md) · [GEO-132 Vase organique](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-132-organic-mud/README.md) · [WAT-116 Remous derrière obstacle](../../09-water-effects/WAT-116-obstacle-eddy/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer traceurs et une feuille libre entrant dans la poche. Observer la différence entre cœur du courant et eau abritée. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ de déviation local, masque de turbulence faible et zones de dépôts GEO en option. La poche reste connectée au débit principal. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Diminuer particules fines à distance, garder l’interface de recirculation lisible et le dépôt au sol.

## Contrôles et livrables

Comparer traces avec/sans obstacle, vérifier retour de quelques traceurs et absence de boucle globale du chenal.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T26](../../../validation/scenarios.md#t26) · [T37](../../../validation/scenarios.md#t37) · [T44](../../../validation/scenarios.md#t44) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
