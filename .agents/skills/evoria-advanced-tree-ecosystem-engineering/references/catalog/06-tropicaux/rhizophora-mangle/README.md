# Palétuvier rouge · TREE_RED_MANGROVE_HERO_01

*Rhizophora mangle* · Famille de production tropicaux. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/15_paletuvier_rouge/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_RED_MANGROVE_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_RED_MANGROVE_HERO_01.md). [Source botanique](https://powo.science.kew.org/taxon/30061148-2)

**État du registre**. HERO absent du registre au relevé. **Présence constatée**. Fiche ou outils locaux, source HERO à résoudre. Les mesures de chaque version figurent dans son rapport.

- Sources et ressources existantes à résoudre dans leurs emplacements.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Les futures variantes gardent leur identifiant individuel et le même taxon.

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Mangrove tropicale intertidale, eau saumâtre ou salée, sédiments.
- **Gabarit artistique original**. 12 m, diamètre 0,38 m, couronne 8 m, emprise des racines 7 m; adulte de bord de chenal. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Couronne compacte irrégulière, tronc mince à moyen, branches pouvant porter des racines aériennes; forêt basse à moyenne selon contexte, pas arbre géant universel.
- **Collet et ancrage**. Racines-échasses arquées partant du tronc et parfois des branches, descendant en oblique, ramifications à la base, ancrage dans vase et immersion variable. Ne pas ajouter par défaut les pneumatophores en crayons typiques d'autres genres. Prévoir trois niveaux d'eau et raccords de berge.
- **Tronc, écorce et bois**. Écorce gris-brun irrégulière, racines exposées différentes selon âge, lignes d'humidité et dépôts localisés, zone de submersion sans texture d'algues uniforme.
- **Feuillage et canopée**. Feuilles opposées coriaces elliptiques à marge entière, dessus vert plus brillant, revers plus clair; stipules et pointes selon référence, variation d'orientation vers lumière.
- **Organes et accessoires**. Petites fleurs pâles à quatre pétales, propagules allongées issues de germination sur l'arbre, pendantes et attachées de façon correcte; modules flottants séparés.
- **Microhabitats**. Biofilm, algues et organismes fixés comme accessoires selon durée de submersion et salinité; crabes et faune en points d'attache seulement. Éviter la mousse de forêt tempérée généralisée.
- **Saisons, météo et fluides**. Persistant; variations de précipitations et salinité, marées pilotées par système d'eau, racines immergées changeant de rugosité, tempêtes et flexion du feuillage sans déplacer les ancrages.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier une propagule pendante, les feuilles opposées et les échasses du genre. Les pneumatophores en crayons demandent une autre justification taxonomique. Rechercher `rhizophora_mangle` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Préserver axes et racines-échasses fonctionnelles. Réexaminer chaque ancrage et segment immergé avant d’étendre le réseau. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Trois niveaux d’eau en station saumâtre ou saline, avec biofilm local et test des collisions à la berge. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T18, T20, T23, T25, T34, T40. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
