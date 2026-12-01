---
id: WAT-098
category: 07-banks-beds
source_title: "Fond rocheux fissuré"
english_alias: "Fractured bedrock bed"
source_type: "interface"
kind: Bed
priority: V1
status: Planned
---

# WAT-098 — Fond rocheux fissuré

**Alias anglais** Fractured bedrock bed · **Type** Bed · **Priorité** V1 · [Index](../../../index.md#wat-098)

Socle géologique cohérent, petites poches d'eau, caustiques suivant la lumière.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Coupon de socle entre 1 et 4 m. Mesurer fissures utiles, hauteur du fond et petites poches d’eau déconnectées. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lier le socle approuvé et représenter le passage des écoulements sans masquer les fractures. Distinguer une poche indépendante. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-021 Ruisseau à lit rocheux](../../02-streams/WAT-021-bedrock-brook/README.md) · [WAT-123 Caustiques sous-marines](../../09-water-effects/WAT-123-dynamic-underwater-caustics/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer le courant en surface puis en coupe du socle au point de déviation. Montrer la lumière changeant sur les deux pans d’une fissure. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Conserver matériau de roche et profondeur, limiter caustiques aux plans illuminés. Interfaces d’eau différentes selon connexions. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Simplifier détails insuffisants à l’écran via normales, conserver sections de lit et poches structurantes.

## Contrôles et livrables

Vérifier que la fissure n’aspire pas de volume sans puits déclaré. Mesurer niveau et cotes des poches et leur réponse optique.

Dans le `.blend`, prévoir profil de fond ou traversée, références des solides et masque bathymétrique, avec hôte animé. Vérifier coupe, contacts et évolution optique au-dessus du fond selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T12](../../../validation/scenarios.md#t12) · [T25](../../../validation/scenarios.md#t25) · [T43](../../../validation/scenarios.md#t43) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
