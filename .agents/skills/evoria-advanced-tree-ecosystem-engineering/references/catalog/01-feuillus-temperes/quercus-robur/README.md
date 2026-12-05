# Chêne pédonculé · TREE_OAK_HERO_01

*Quercus robur* · Famille de production feuillus temperes. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[Rapport d’audit V2](../../../../../../../docs/validation/trees/TREE_OAK_HERO_01_V2_READONLY.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_OAK_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_OAK_HERO_01.md). [Source botanique](https://www.infoflora.ch/fr/flore/quercus-robur.html)

**État du registre**. Visual Review. **Présence constatée**. Source, export et prefab locaux. Les mesures de chaque version figurent dans son rapport.

- BLEND [TREE_OAK_HERO_01.blend](../../../../../../../ASSETS_3D_READY/Trees/TREE_OAK_HERO_01.blend) · 150,910,002 octets.
- FBX [TREE_OAK_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/TREE_OAK_HERO_01.fbx) · 84,713,916 octets · GUID 7077bf8eca8965047950238862a48bdf.
- PREFAB [TREE_OAK_HERO_01.prefab](../../../../../../../Assets/_Project/Environment/Trees/TREE_OAK_HERO_01.prefab) · 75,709 octets · GUID 7d7a120326edaff4585c2ead7890da57.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_OAK_ADULT_01 (Planned), TREE_OAK_YOUNG_01 (Planned), TREE_OAK_HOLLOW_01 (Planned), TREE_OAK_DEAD_01 (Planned).

## Anatomie et intention de scène

Le modèle de la Clairière du Grand Chêne représente un individu vétéran en port libre. La fiche du dépôt vise environ 22 m de haut, un diamètre nominal de 2,25 m et un houppier de 24 à 27 m. Le pied cannelé, les fourches, le bois mort et le creux basal appartiennent à cet individu. Vérifier feuilles alternes lobées à pétiole court et base auriculée, glands à pédoncule long, écorce et attaches sur les sources identifiées. Les dimensions restent des cibles de composition.

## Décisions et sortie attendue

- **Références à ouvrir**. Examiner racine qui plonge, bois de cavité, feuille lobée à oreillettes et gland pédonculé. Rechercher `quercus_robur` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Conserver couronne dissymétrique, charpentières, courbes et collet sculpté. Délimiter tout étirement UV près des fourches en clay et normal map. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Comparer pied avec coupe et vues à hauteur d’œil. Sockets de fourches et creux selon support. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T13, T14, T18, T21, T22, T23, T38, T46. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
