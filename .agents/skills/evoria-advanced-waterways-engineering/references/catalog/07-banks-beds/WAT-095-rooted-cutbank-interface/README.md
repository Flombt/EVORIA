---
id: WAT-095
category: 07-banks-beds
source_title: "Berge érodée à racines"
english_alias: "Rooted cutbank interface"
source_type: "interface"
kind: Bank
priority: V1
status: Planned
---

# WAT-095 — Berge érodée à racines

**Alias anglais** Rooted cutbank interface · **Type** Bank · **Priorité** V1 · [Index](../../../index.md#wat-095)

Sous-cavage plausible, racines du catalogue et zone profonde; support solide distinct de l'eau.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Banc asymétrique avec sous-cavage de 0,1–0,5 m à vérifier. Mesurer portion émergée des racines et profondeur au pied. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Paroi et racines appuyées géologiquement. Réutiliser GEO-145, reporter les zones d’intersection et d’humidité sur les bons côtés. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-145 Berge érodée en coupe](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-145-cutbank-section/README.md) · [WAT-022 Ruisseau sous racines](../../02-streams/WAT-022-brook-under-exposed-roots/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer reflets, petites déviations et montée de cote au pied. Montrer en coupe le sous-cavage et les racines au-dessus. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Profil de berge, colliders solides, masque humide multi-matériau et eau séparée. Prévoir zones non plantables en coupe. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver les grosses racines et le profil, réduire petites surfaces de collision et gouttes.

## Contrôles et livrables

Vérifier connexion géométrie/racine, distance à l’eau et réponse humide après retrait autour du surplomb.

Dans le `.blend`, prévoir profil de berge, emprise et masques de contact réutilisables, avec hôte de démonstration animé. Vérifier coupe de rive avant et après mouillage selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T25](../../../validation/scenarios.md#t25) · [T26](../../../validation/scenarios.md#t26) · [T27](../../../validation/scenarios.md#t27) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../ecology/aquatic-interfaces.md) · [Catalogues EVORIA](../../../sources.md#internal) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
