---
id: WAT-034
category: 03-rivers-junctions
source_title: "Méandre de rivière"
english_alias: "River meander"
source_type: "segment"
kind: Reach
priority: V2
status: Planned
---

# WAT-034 — Méandre de rivière

**Alias anglais** River meander · **Type** Reach · **Priorité** V2 · [Index](../../../index.md#wat-034)

Courbure large, banc intérieur et rive extérieure plausible; champ de courant orienté le long du chenal.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Longueur témoin de 15–35 m autour d’un coude de grand rayon. Établir le rayon/largeur et mesurer la coupe rive interne et externe. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Deux ports tangents, banc intérieur dans partie justifiée et berge extérieure plus marquée. Laisser place aux zones d’écoulement secondaires. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [GEO-134 Dépôt mixte sable-gravier](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/10-sediments/GEO-134-mixed-sand-and-gravel-deposit/README.md) · [GEO-145 Berge érodée en coupe](../../../../../evoria-advanced-geology-ground-engineering/references/catalog/11-outcrops/GEO-145-cutbank-section/README.md) · [WAT-043 Rivière à banc de gravier](../WAT-043-gravel-bar-river/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Construire spline et sections dissymétriques, animer traceurs et changement de vitesse dans le coude. Observer le banc au ras de la surface et de dessus. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Champ continu suivant l’axe et variations calculées ou illustratives. Une baisse de niveau révèle le banc et laisse le contour de rive intact. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Conserver banc et silhouette du coude avec moins de sections. Réduire le champ de microperturbations.

## Contrôles et livrables

Contrôler l’emprise, la position du banc, la continuité avec les droits et la somme de flux mesurée.

Dans le `.blend`, prévoir source réutilisable, coupe de lit, sens du flux, ports et hôte de terrain compatibles. Vérifier flux traversant les deux coupes d’interface selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T18](../../../validation/scenarios.md#t18) · [T23](../../../validation/scenarios.md#t23) · [T25](../../../validation/scenarios.md#t25) · [T43](../../../validation/scenarios.md#t43).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/rivers-and-junctions.md) · [USGS, mesure de débit](../../../sources.md#usgs) · [USACE, hydraulique](../../../sources.md#hec). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
