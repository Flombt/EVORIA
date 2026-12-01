---
id: WAT-066
category: 05-standing-water
source_title: "Bassin de source clair"
english_alias: "Clear spring pool"
source_type: "plan d'eau"
kind: Reservoir
priority: V1
status: Planned
---

# WAT-066 — Bassin de source clair

**Alias anglais** Clear spring pool · **Type** Reservoir · **Priorité** V1 · [Index](../../../index.md#wat-066)

Alimentation et sortie définies, rides concentriques au point d'arrivée; équilibre de niveau.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cuvette de 1–3 m au cas témoin. En équilibre par exemple Qin=Qout=0,006 m³/s, profondeur et fond mesurés. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Domaine d’apport au pied de la source, sortie fixe ou seuil, courbe de stock. Marquer section et débit de chaque connexion. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-005 Source de cuvette rocheuse](../../01-sources/WAT-005-bedrock-bowl-spring/README.md) · [WAT-078 Déversoir naturel de lac](../WAT-078-natural-lake-spillway/README.md) · [WAT-113 Rides capillaires de surface](../../09-water-effects/WAT-113-capillary-surface-ripples/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Créer rides concentriques sur l’apport et mesurer leur décroissance. Observer fond témoin fixe à deux profondeurs. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Pool clair à faible mouvement, déformation localisée et contrôle d’absorption séparé. Composant de niveau avec sortie paramétrée. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Limiter les petites rides à l’emprise visible. Garder sortie et surface continue.

## Contrôles et livrables

Prouver l’équilibre entrée/sortie, le rayon et l’atténuation des rides et la visibilité cohérente au fond.

Dans le `.blend`, prévoir emprise, bathymétrie, niveau et relation volume–cote, connexions ou isolation justifiée. Vérifier calme à point de vue fixe, évolution de cote ou bilan observé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T03](../../../validation/scenarios.md#t03) · [T08](../../../validation/scenarios.md#t08) · [T09](../../../validation/scenarios.md#t09) · [T35](../../../validation/scenarios.md#t35) · [T43](../../../validation/scenarios.md#t43).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
