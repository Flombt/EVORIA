# Châtaignier commun · TREE_CHESTNUT_HERO_01

*Castanea sativa* · Famille de production feuillus temperes. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/08_chataignier/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_CHESTNUT_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_CHESTNUT_HERO_01.md). [Source botanique](https://www.infoflora.ch/fr/flore/castanea-sativa.html)

**État du registre**. Unity Integration. **Présence constatée**. Source locale, prefab à résoudre. Les mesures de chaque version figurent dans son rapport.

- BLEND [TREE_CHESTNUT_HERO_01.blend](../../../../../../../ASSETS_3D_READY/Trees/TREE_CHESTNUT_HERO_01.blend) · 277,115,579 octets.
- FBX [TREE_CHESTNUT_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/Fagaceae/Castanea/sativa/Models/TREE_CHESTNUT_HERO_01.fbx) · 273,501,564 octets · GUID a48fd979134d09949ab45ef69e9334d0.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_CHESTNUT_FOREST_01 (Planned), TREE_CHESTNUT_ANCIENT_01 (Planned), TREE_CHESTNUT_COPPICE_01 (Planned), TREE_CHESTNUT_YOUNG_01 (Planned).

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Forêt tempérée douce et méditerranéenne humide, sols drainés.
- **Gabarit artistique original**. 25 m, diamètre 1,25 m, couronne 17 m; arbre mature non greffé. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Fût robuste, couronne étendue à branches obliques, vieux individus parfois cannelés et tortueux; prévoir une silhouette de forêt différente de celle d'un arbre de verger.
- **Collet et ancrage**. Collet puissant, racines latérales irrégulières suivant un sol profond ou une pente, arches basses optionnelles; racines émergentes non uniformément réparties.
- **Tronc, écorce et bois**. Écorce jeune relativement lisse, mature brun-gris à sillons longitudinaux souvent spiralés; grandes crêtes géométriques près du pied, microfissures via baking. Bois clair à brun chaud exposé, cavités sur variante âgée.
- **Feuillage et canopée**. Feuilles alternes longues lancéolées, dents régulières marquées, nervures latérales allant vers les dents, pétiole court; courbures naturelles et densité en extrémité de rameaux.
- **Organes et accessoires**. Longs chatons floraux, fleurs femelles localisées, bogues épineuses fermées et ouvertes, châtaignes à coque brune et cicatrice basale; ne pas confondre avec marronnier et feuilles palmées.
- **Microhabitats**. Mousse au pied, lichens, bois dégradé et champignons sur ancien individu, bogues et feuilles mortes au sol, cavité ancienne optionnelle.
- **Saisons, météo et fluides**. Caduc; floraison saisonnière, bogues vertes puis brunes, chute des fruits, feuillage automnal jaune-brun, hiver architecture apparente; vent et pluie adaptés à de longues feuilles.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier feuilles longues à dents marquées, nervures vers les dents, chatons et bogues ouvertes ou fermées par état. Écarter le marronnier. Rechercher `castanea_sativa` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Préserver les sillons spiralés, la hauteur du houppier et les bakes utiles. Contrôler les grandes crêtes au pied avant microfissures. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Comparer arbre libre et variante de forêt sur terrain drainé. Garde les bogues et organes en modules détachables. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T18, T21, T23, T25, T35, T39. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
