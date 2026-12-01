---
id: WAT-074
category: 05-standing-water
source_title: "Lac profond oligotrophe de référence"
english_alias: "Deep oligotrophic lake optics"
source_type: "profil/plan d'eau"
kind: OpticalProfile
priority: Futur
status: Planned
---

# WAT-074 — Lac profond oligotrophe de référence

**Alias anglais** Deep oligotrophic lake optics · **Type** OpticalProfile · **Priorité** Futur · [Index](../../../index.md#wat-074)

Eau claire, forte profondeur optique, fond invisible au-delà des conditions plausibles; valider données réelles.

[Standard WAT V2](../../../production/physics-first.md) · [Inspection dans la vue 3D](../../../validation/viewport.md)

## Gabarit, comportement et conditions de pose

**Cas de départ.** Cas d’eau claire mesuré ou documenté. Créer une rampe de cibles à 0,25 m, 2 m, 8 m et plus suivant le site; donner paramètres et domaine spectral. Les chiffres proposés constituent des paramètres d’essai, à confirmer selon le site et le profil hôte.

**Interfaces et déformation.** Profil optique partagé appliqué à un bassin de démo à bathymétrie réelle ou banc explicite. Aucune connexion propre au matériau. Revalider après toute modification des dimensions, des cotes ou du modèle hors du gabarit essayé.

**Supports et fiches associées.** [WAT-067 Bassin miroir forestier](../WAT-067-forest-mirror-pool/README.md) · [WAT-072 Lac moyen](../WAT-072-medium-lake/README.md) · [WAT-075 Lac trouble riche en particules](../WAT-075-turbid-lake-optics/README.md). Les liens servent au calage et indiquent des supports ou des voisins possibles. Identifier le fournisseur, le statut et les dépendances effectivement requises avant production.

## Animation Blender et préparation de l’intégration

**Blender.** Animer vagues légères et montrer cibles dans plusieurs profondeurs, en plongée et depuis l’air. Même exposition entre comparaisons. [Animation dans le .blend](../../../animation/blender-and-runtime.md)

**Piste pour une mission Unity distincte.** Absorption et diffusion différenciées, distance de transparence contrôlée et volume sous-marin. Comparer à l’eau trouble sans changer géométrie. [Intégration et requêtes](../../../unity/hdrp-and-queries.md) · [Optique](../../../optics/water-optics.md)

**Niveaux de détail.** Limiter calculs profonds et réflexion interne aux vues où ils comptent. Garder l’atténuation globale.

## Contrôles et livrables

Mesurer le contraste des cibles et le déplacement de reflets. Le fond devient imperceptible au-delà de la plage de visibilité retenue.

Dans le `.blend`, prévoir profil optique versionné et démonstration sur hôte existant avec cibles à plusieurs profondeurs. Vérifier contrastes mesurés à géométrie et exposition constantes selon la [validation viewport](../../../validation/viewport.md). **Scénarios** [T40](../../../validation/scenarios.md#t40) · [T43](../../../validation/scenarios.md#t43) · [T44](../../../validation/scenarios.md#t44) · [T46](../../../validation/scenarios.md#t46).

**Guide et sources de départ.** [Méthode de la famille](../../../modeling/standing-water-and-wetlands.md) · [USACE, bilans et seuils](../../../sources.md#weir) · [IAPWS](../../../sources.md#iapws) · [USACE, vagues](../../../sources.md#waves). Associer une observation authentique adaptée à la référence et conserver sa provenance. [Provenance](../../../assets-reference-factory.md)

[Ouvrir le prompt de production](PROMPT.md)
