# Mélèze d'Europe · TREE_LARCH_HERO_01

*Larix decidua* · Famille de production coniferes montagnards. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/12_meleze_europe/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_LARCH_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_LARCH_HERO_01.md). [Source botanique](https://www.infoflora.ch/fr/flore/larix-decidua.html)

**État du registre**. Unity Integration. **Présence constatée**. Source locale, prefab à résoudre. Les mesures de chaque version figurent dans son rapport.

- BLEND [TREE_LARCH_HERO_01.blend](../../../../../../../ASSETS_3D_READY/Trees/TREE_LARCH_HERO_01.blend) · 132,720,675 octets.
- FBX [TREE_LARCH_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/Pinaceae/Larix/decidua/TREE_LARCH_HERO_01.fbx) · 97,902,732 octets · GUID d5c1a1944174f48439ff531f70d2650a.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_LARCH_YOUNG_01 (Planned), TREE_LARCH_SLOPE_01 (Planned).

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Forêt montagnarde lumineuse et froide, terrains drainés.
- **Gabarit artistique original**. 29 m, diamètre 0,75 m, couronne 11 m; adulte de pente. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Axe droit, couronne conique aérée, branches horizontales à obliques et extrémités parfois pendantes; rameaux courts et longs distincts, silhouette légère même en été.
- **Collet et ancrage**. Racines d'ancrage variables selon pente et profondeur, quelques latérales exposées entre pierres et litière d'aiguilles; prévoir variante inclinée avec ancrage asymétrique.
- **Tronc, écorce et bois**. Écorce adulte brun-gris à crevasses et plaques, intérieur rougeâtre localisé, jeune bois plus lisse; détail des petites protubérances des rameaux courts.
- **Feuillage et canopée**. Aiguilles souples fines vert clair en touffes sur rameaux courts, aiguilles isolées sur pousses longues; construire rosettes anatomiques, ne pas utiliser faisceaux de deux du pin.
- **Organes et accessoires**. Petits cônes ovoïdes dressés ou orientés sur rameaux selon référence, écailles et cônes persistants, bourgeons et structures reproductrices saisonnières.
- **Microhabitats**. Lichen sur bois et branches, mousse dans zones abritées, aiguilles tombées formant tapis, petits cônes et bois sec.
- **Saisons, météo et fluides**. Conifère caduc: printemps nouvelles aiguilles tendres, été vert, automne jaune doré, chute puis couronne nue en hiver; conserver cônes persistants selon référence. Neige révèle branches et silhouette.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier rosettes sur rameaux courts, aiguilles isolées sur pousses longues, cônes et chute hivernale des aiguilles. Rechercher `larix_decidua` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Garder port aéré, rameaux courts/longs et contact racinaire. Pour une variante froide, travailler asymétrie et végétation de bordure selon station. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Comparer été/hiver avec neige partielle. Qualifier les variantes de pente et de couvert avant placement alpin. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T17, T19, T24, T35, T36, T45. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
