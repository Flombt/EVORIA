# Banian indien · TREE_BANYAN_HERO_01

*Ficus benghalensis* · Famille de production tropicaux. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/14_banian/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_BANYAN_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_BANYAN_HERO_01.md). [Source botanique](https://powo.science.kew.org/taxon/852482-1)

**État du registre**. HERO absent du registre au relevé. **Présence constatée**. Lot de travail distinct. Les mesures de chaque version figurent dans son rapport.

- Sources et ressources existantes à résoudre dans leurs emplacements.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Les futures variantes gardent leur identifiant individuel et le même taxon.

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Biomes tropicaux et subtropicaux, grands arbres à couronne étalée.
- **Gabarit artistique original**. 20 m, couronne 32 m, tronc principal 2 m, emprise variable des piliers; individu mature. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Couronne très large portée par branches horizontales massives et racines-piliers; distinguer le tronc initial des structures secondaires formées par racines. Conserver des espaces de circulation sous la canopée.
- **Collet et ancrage**. Racines aériennes descendantes depuis les branches, fines lorsqu'elles pendent librement, épaississement lorsque certaines atteignent le sol et deviennent piliers; jonctions en haut et au sol, groupes de racines fusionnés optionnels, réseau terrestre ancré. Pas de forêt de cordes uniformes.
- **Tronc, écorce et bois**. Écorce gris-brun relativement lisse, irrégularités et stries localisées, racines jeunes de couleur différente, piliers adultes avec texture mature, variations d'humidité.
- **Feuillage et canopée**. Grandes feuilles alternes simples, coriaces, ovales à elliptiques, marge entière, nervures latérales marquées, surfaces distinctes recto-verso; rameaux attachés et groupes aérés.
- **Organes et accessoires**. Petites figues globuleuses en paires ou groupes axillaires selon références, fruits verdâtres à rouges à maturité; ne pas ajouter de grosses fleurs externes de figuier générique.
- **Microhabitats**. Épiphytes et lianes localisées selon humidité, mousse à la base et cavités, nids optionnels, litière de grandes feuilles; latex à blessure seulement et via profil fluide spécifique.
- **Saisons, météo et fluides**. Persistant ou renouvellement variable selon contexte; pluie tropicale, gouttes retenues, vent sur grandes feuilles, mouvement des racines pendantes libres mais piliers ancrés stables.

## Décisions et sortie attendue

- **Références à ouvrir**. Distinguer racine libre fine, racine ancrée épaissie et pilier adulte. Valider feuilles simples et figues axillaires au stade retenu. Rechercher `ficus_benghalensis` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Réutiliser couronne et piliers réussis. Vérifier la continuité des racines pendantes, leur fusion et le contact au sol avant correction locale. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Mesurer emprise des piliers et voies de traversée sous couvert. Ancrer les piliers et réserver le mouvement aux racines libres. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T16, T18, T23, T25, T32, T40. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
