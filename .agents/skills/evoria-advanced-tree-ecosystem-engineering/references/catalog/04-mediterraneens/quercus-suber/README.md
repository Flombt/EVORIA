# Chêne-liège · TREE_CORK_OAK_HERO_01

*Quercus suber* · Famille de production mediterraneens. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/09_chene_liege/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_CORK_OAK_HERO_01.md) · Rapport historique à retrouver. [Source botanique](https://forest.jrc.ec.europa.eu/media/atlas/Quercus_suber.pdf)

**État du registre**. HERO absent du registre au relevé. **Présence constatée**. Fiche ou outils locaux, source HERO à résoudre. Les mesures de chaque version figurent dans son rapport.

- Sources et ressources existantes à résoudre dans leurs emplacements.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Les futures variantes gardent leur identifiant individuel et le même taxon.

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Forêt méditerranéenne, suberaie, sols adaptés; hors vallée tempérée sauf justification.
- **Gabarit artistique original**. 15 m, diamètre 0,95 m, couronne 14 m; arbre adulte à liège intact. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Tronc ramifié et couronne arrondie irrégulière, silhouette de feuillu persistant méditerranéen; branches noueuses mais pas la copie d'un olivier.
- **Collet et ancrage**. Collet large et racines latérales/obliques suivant sol sec et rocheux, quelques émergences naturelles, aucun tapis humide généralisé.
- **Tronc, écorce et bois**. Écorce épaisse liégeuse en plaques volumineuses, crevasses profondes et texture poreuse; créer géométrie de bordures, relief intermédiaire et pores. Prévoir variante de récolte humaine distincte avec limite irrégulière et surface exposée rouge-brun évoluant avec le temps, jamais présentée comme écorce naturelle standard.
- **Feuillage et canopée**. Petites feuilles persistantes alternes, coriaces ovales, marge parfois dentée, dessus vert sombre et dessous plus clair tomenteux; courbure et épaisseur plus visibles que chez chêne caduc.
- **Organes et accessoires**. Glands et cupules propres à l'espèce, bourgeons, chatons saisonniers; glands et feuilles coriaces sèches au sol.
- **Microhabitats**. Lichens adaptés aux conditions, mousse seulement dans niches humides, liège détaché naturel et bois mort, cavité optionnelle; traces de récolte séparées des blessures naturelles.
- **Saisons, météo et fluides**. Feuillage persistant avec renouvellement progressif; sécheresse et humidité localisée, exposition chaude, pas de défoliation automnale systématique; scénario après pluie pour accentuer la profondeur des fissures.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier feuilles coriaces, revers tomenteux, glands et distinction entre liège intact et récolte documentée. Rechercher `quercus_suber` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Préserver le port du persistant et les vrais volumes du liège. Éprouver une plaque, son bord décollé et les pores à trois échelles en lumière rasante. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Station méditerranéenne adaptée, mousse en niche humide. Placer les attaches sur bois ou blessure selon la variante. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T21, T23, T25, T28, T31, T35. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
