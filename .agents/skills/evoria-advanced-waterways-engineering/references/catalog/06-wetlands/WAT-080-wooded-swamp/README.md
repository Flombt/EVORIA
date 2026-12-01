---
id: WAT-080
category: 06-wetlands
source_title: "Marécage boisé"
english_alias: "Wooded swamp"
source_type: "zone"
kind: WetlandZone
priority: V2
status: Planned
---

# WAT-080 — Marécage boisé

**Alias anglais** Wooded swamp · **Type** WetlandZone · **Priorité** V2 · [Index](../../../index.md#wat-080)

Eau entre troncs et racines, niveaux et occlusion cohérents; interactions sans fusionner les assets d'arbres.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc autour de quelques arbres et racines existants, coupon de 5–12 m. Relever relief, profondeur et occlusion réelle des troncs. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Emprise contourne les appuis, végétation chez son propriétaire. Si sortie, relier niveaux au réseau et prévoir les trous dans les solides. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-145 Berge érodée en coupe](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-145-cutbank-section/README.md) · [WAT-079 Marais d'eau douce](../WAT-079-freshwater-marsh/README.md) · [WAT-089 Poche de stagnation derrière obstacle](../WAT-089-obstacle-slackwater-pocket/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer rides et déplacements de reflet entre racines. Observer une coupe avec l’eau qui entoure le bois et un passage sec. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface à emprise masquée, contact humide sur fûts et racines, ombres de canopée. Limiter colliders à ce qui interagit. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Grouper masques et visibilité, réduire rides et volumes sans fusionner les arbres dans une seule ressource.

## Contrôles et livrables

Faire varier la cote et vérifier contact humide, ombre mobile et absence d’eau traversant les troncs.

Dans le `.blend`, prévoir démo éditable, emprise, données de niveau et zones d’humidité ou d’eau libre, avec composant local si prévu. Vérifier comparaison du contour actif et du relief à plusieurs états selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T26](../../../validation/scenarios.md#t26) · [T42](../../../validation/scenarios.md#t42) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [BRGM](../../../sources.md#brgm) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
