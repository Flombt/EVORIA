---
id: WAT-068
category: 05-standing-water
source_title: "Bassin rocheux naturel"
english_alias: "Natural rock basin"
source_type: "plan d'eau"
kind: Reservoir
priority: V1
status: Planned
---

# WAT-068 — Bassin rocheux naturel

**Alias anglais** Natural rock basin · **Type** Reservoir · **Priorité** V1 · [Index](../../../index.md#wat-068)

Cuvette en roche, limites de niveau, profondeur variable, contacts mouillés sur les bords.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cuvette de roc témoin de 1–4 m. Échantillonner variations de profondeur, poche profonde et seuil le plus bas. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Lier emprise et fonds GEO, délimiter le niveau maximum par relief, sortie éventuelle. Marquer contacts selon hauteur. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-139 Affleurement rocheux fracturé](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-139-jointed-bedrock-outcrop/README.md) · [WAT-066 Bassin de source clair](../WAT-066-clear-spring-pool/README.md) · [WAT-078 Déversoir naturel de lac](../WAT-078-natural-lake-spillway/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer une faible montée de cote et les rides sur la roche mouillée. Observer coupe et bande de contact lors du retrait. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Pool ou mesh découpé par emprise avec masque humide temporel et matériau GEO séparé. Des seuils différents définissent des variantes. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver silhouette de bord aux changements de résolution. Diminuer rides fines et caustiques lointaines.

## Contrôles et livrables

Comparer contour d’eau aux intersections géométriques aux niveaux bas/haut et humidité après retour.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T08](../../../validation/scenarios.md#t08) · [T25](../../../validation/scenarios.md#t25) · [T43](../../../validation/scenarios.md#t43) · [T50](../../../validation/scenarios.md#t50).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
