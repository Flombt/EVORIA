---
id: WAT-106
category: 08-aquatic-flora
source_title: "Potamot nageant — Potamogeton natans"
english_alias: "Broad leaved pondweed interface"
source_type: "interface flore"
kind: FloraInterface
priority: V2
status: Planned
---

# WAT-106 — Potamot nageant — Potamogeton natans

**Alias anglais** Broad leaved pondweed interface · **Type** FloraInterface · **Priorité** V2 · [Index](../../../index.md#wat-106)

Feuilles flottantes attachées, tiges submergées flexibles et limite de profondeur issue du profil.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc peu profond à cote variable. Relever longueur utile de tige et le profil de profondeur autorisé par le taxon. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Ancrage fond, tige flexible et feuilles attachées en surface. Valider que la distance fond–surface permet la liaison. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [flora-potamogeton-natans · Potamogeton natans](../../../../../evoria-advanced-forest-flora-engineering/references/species/08-aquatic-plants/flora-potamogeton-natans.md) · [WAT-070 Étang forestier](../../05-standing-water/WAT-070-forest-pond/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer flexion en coupe de profil avec vent et courant séparés. Une hausse de cote teste la tension de tige sans décrochage. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Utiliser profil de déformation selon courant et hauteur. Respecter les limites à la pose, garder le matériau botanique réutilisé. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Échantillonner déformation et hauteur pour petits groupes; garder continuité tige/limbe.

## Contrôles et livrables

Tester montée de 2 états et limite de pose, relever points d’attache et de contact des feuilles.

Dans le `.blend`, prévoir démonstration animée et profil d’ancrage, de requête et de réponse d’un modèle botanique de référence. Vérifier coordonnées des attaches et interaction avec la surface ou le flux selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T47](../../../validation/scenarios.md#t47) · [T48](../../../validation/scenarios.md#t48) · [T50](../../../validation/scenarios.md#t50) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
