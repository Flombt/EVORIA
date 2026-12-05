# Hêtre commun · TREE_BEECH_HERO_01

*Fagus sylvatica* · Famille de production feuillus temperes. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/02_hetre_commun/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_BEECH_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_BEECH_HERO_01.md). [Source botanique](https://www.infoflora.ch/fr/flore/fagus-sylvatica.html)

**État du registre**. Visual Review. **Présence constatée**. Source, export et prefab locaux. Les mesures de chaque version figurent dans son rapport.

- BLEND [TREE_BEECH_HERO_01.blend](../../../../../../../ASSETS_3D_READY/Trees/TREE_BEECH_HERO_01.blend) · 124,208,200 octets.
- FBX [TREE_BEECH_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/Fagaceae/Fagus/sylvatica/TREE_BEECH_HERO_01.fbx) · 76,920,764 octets · GUID b9012ce26206c464e8293e5e0242c8aa.
- PREFAB [TREE_BEECH_HERO_01.prefab](../../../../../../../Assets/_Project/Environment/Trees/Fagaceae/Fagus/sylvatica/TREE_BEECH_HERO_01.prefab) · 272,681 octets · GUID a446949a8c4917944bde6e540c8f0a4f.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_BEECH_ADULT_01 (Planned), TREE_BEECH_FOREST_01 (Planned), TREE_BEECH_YOUNG_01 (Planned), TREE_BEECH_ANCIENT_01 (Planned), TREE_BEECH_DEAD_01 (Planned).

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Forêt tempérée humide, sols drainés et sous-bois ombragés.
- **Gabarit artistique original**. 30 m de hauteur, diamètre à 1,30 m de 1,1 m, couronne 18 m; individu mature de clairière. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Fût gris élancé, couronne ovoïde à large dôme irrégulier, étages de branches latérales et rameaux en éventails. Laisser quelques fenêtres dans la couronne et conserver des branches basses plus longues sur le côté ouvert.
- **Collet et ancrage**. Collet évasé à plusieurs côtes, racines obliques et latérales suivant un sol peu profond; trois racines principales visibles sur la pente, ramifications plus fines replongeant dans l'humus. Faire une variante de sol profond sans racines excessivement exposées.
- **Tronc, écorce et bois**. Gris argenté mat, relief discret, cicatrices elliptiques, renflements autour des insertions et stries délicates; quelques taches de lichen sans imiter les profondes crevasses du chêne. Bois clair exposé dans une ancienne blessure localisée.
- **Feuillage et canopée**. Feuilles simples alternes ovales, marge légèrement ondulée, nervures latérales bien lisibles, bord cilié des jeunes feuilles; construire 5 silhouettes, pétioles courts, faces supérieures satinées et inférieures plus douces. Rameaux fins en éventails, bourgeons fuselés pointus.
- **Organes et accessoires**. Faînes triangulaires dans cupules hérissées, bourgeons allongés, fleurs discrètes à saison correcte; cupule ouverte et fermée, faînes au sol en modules séparés.
- **Microhabitats**. Mousse au collet humide, lichen crustacé gris et verdâtre, cavité optionnelle, champignon en console sur bois dégradé, litière de feuilles cuivrées; aucun accessoire obligatoire sur tous les individus.
- **Saisons, météo et fluides**. Printemps vert tendre, été feuillage dense, automne cuivre et brun, hiver branches nues avec possibilité de marcescence localisée sur jeunes individus; neige sur branches horizontales, pluie assombrissant l'écorce lisse.

## Décisions et sortie attendue

- **Références à ouvrir**. Comparer cils et nervures du jeune limbe, bourgeon fuselé et faîne triangulaire dans sa cupule. Rechercher `fagus_sylvatica` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Garder fût élancé et rameaux en éventails si les vues d’hiver le confirment. Traiter localement cicatrices et liaison d’une racine apparente. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Comparer sol profond et pente à trois racines du projet. Attaches des faînes et litière hors collider. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T17, T18, T21, T23, T25, T31, T35. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
