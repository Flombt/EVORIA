---
id: WAT-005
category: 01-sources
source_title: "Source de cuvette rocheuse"
english_alias: "Bedrock bowl spring"
source_type: "source"
kind: Source
priority: V1
status: Planned
---

# WAT-005 — Source de cuvette rocheuse

**Alias anglais** Bedrock bowl spring · **Type** Source · **Priorité** V1 · [Index](../../../index.md#wat-005)

Remplissage lent d'une dépression avec seuil de trop-plein; ondulations locales et niveau stable à l'équilibre.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cuvette témoin d’aire variable, 1–3 m de diamètre et un seuil au-dessus du fond. Tabuler V(niveau) à partir de la coupe. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Entrée d’émergence, stockage et un port après lèvre de trop-plein. Déclarer la courbe de décharge, l’exutoire et l’état initial. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-066 Bassin de source clair](../../05-standing-water/WAT-066-clear-spring-pool/README.md) · [WAT-078 Déversoir naturel de lac](../../05-standing-water/WAT-078-natural-lake-spillway/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer remplissage, déclenchement du seuil et régime stable. Garder une vue rapprochée pendant la lecture à vitesse réelle des rides près de l’émergence. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Surface Pool à tester et petit déversoir raccordé à un champ court. Comparer variante sous seuil et juste au-dessus avec le même support. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver le seuil et la silhouette mouillée. Réduire les rides de l’apport hors champ.

## Contrôles et livrables

Tracer V(t) et le volume sortant. Le débordement débute à la cote et se stabilise à apport constant.

Dans le `.blend`, prévoir module et apport documentés, ancrages d’émergence et port de collecte selon le cas. Vérifier bilan source–collecte et contacts du support selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T09](../../../validation/scenarios.md#t09) · [T35](../../../validation/scenarios.md#t35) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/sources-and-streams.md) · [BRGM](../../../sources.md#brgm) · [USGS, mesure de débit](../../../sources.md#usgs). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
