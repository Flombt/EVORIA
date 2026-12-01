---
id: WAT-124
category: 09-water-effects
source_title: "Front de mélange de turbidité"
english_alias: "Turbidity mixing front"
source_type: "effet"
kind: Effect
priority: V2
status: Planned
---

# WAT-124 — Front de mélange de turbidité

**Alias anglais** Turbidity mixing front · **Type** Effect · **Priorité** V2 · [Index](../../../index.md#wat-124)

Transition advectée entre deux eaux, dispersion et absorption; mélange conservatif approché.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas de deux concentrations et deux débits mesurables, par exemple Q1/Q2=1/2. Définir métrique de concentration ou profil optique calibré. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Associer aux ports de confluence et champ de transport. Les deux eaux partagent surface et fond et peuvent mélanger leur traceur. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-039 Confluence en Y](../../03-rivers-junctions/WAT-039-y-confluence/README.md) · [WAT-040 Confluence latérale en T](../../03-rivers-junctions/WAT-040-lateral-t-confluence/README.md) · [WAT-075 Lac trouble riche en particules](../../05-standing-water/WAT-075-turbid-lake-optics/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer le front qui s’étend et s’oriente après mélange. Observer en dessus et en coupe avec cible de profondeur. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Transport/dispersion simplifiés, mélange massique selon flux, absorption et diffusion bornées. Modifier les matériaux par profil et non par eau dupliquée. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Échantillonner le champ sur grille réduite hors gros plan et lisser les transitions d’optique.

## Contrôles et livrables

Conserver `Σ Q·C` dans le cas stable sans perte, vérifier déplacement et absence de couture transparente.

Dans le `.blend`, prévoir profil d’effet exposant son domaine, ses entrées, ancrages, émission ou mouvement et durée de vie, avec démo animée. Vérifier observable propre à l’effet et essai désactivé selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T06](../../../validation/scenarios.md#t06) · [T37](../../../validation/scenarios.md#t37) · [T44](../../../validation/scenarios.md#t44) · [T58](../../../validation/scenarios.md#t58).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/surface-effects.md) · [IAPWS](../../../sources.md#iapws) · [Pope et Fry](../../../sources.md#pope) · [Unity HDRP](../../../sources.md#unity). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
