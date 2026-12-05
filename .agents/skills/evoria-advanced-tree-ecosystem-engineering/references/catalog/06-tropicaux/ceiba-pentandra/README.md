# Kapokier / fromager · TREE_KAPOK_HERO_01

*Ceiba pentandra* · Famille de production tropicaux. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/16_kapokier/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_KAPOK_HERO_01.md) · Rapport historique à retrouver. [Source botanique](https://powo.science.kew.org/taxon/1166232-2)

**État du registre**. HERO absent du registre au relevé. **Présence constatée**. Fiche ou outils locaux, source HERO à résoudre. Les mesures de chaque version figurent dans son rapport.

- Sources et ressources existantes à résoudre dans leurs emplacements.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Les futures variantes gardent leur identifiant individuel et le même taxon.

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Forêt tropicale, grand arbre émergent, climat saisonnier selon population.
- **Gabarit artistique original**. 42 m, diamètre 1,8 m, couronne 25 m, contreforts hauts de 3 à 5 m; sujet mature. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Fût haut et droit, couronne étendue au-dessus de la canopée, grosses branches relativement étagées; base monumentale et sommet ouvert, silhouette d'émergent distincte du banian.
- **Collet et ancrage**. Contreforts en lames épaisses et hautes à jonction continue avec tronc, se prolongeant au sol en racines étalées; profils non uniformes, bords arrondis et replis, quelques racines secondaires apparentes. Pas de piliers aériens de Ficus.
- **Tronc, écorce et bois**. Écorce grise à verdâtre, assez lisse selon âge, petites épines possibles surtout sur jeunes troncs selon référence, ne pas couvrir le vieux sujet d'épines identiques; cicatrices et stries discrètes.
- **Feuillage et canopée**. Feuilles alternes composées palmées, généralement plusieurs folioles étroites rayonnant d'un pétiole commun; modéliser l'ensemble composé, folioles indépendantes et nervures fines.
- **Organes et accessoires**. Fleurs claires parfois rosées groupées, souvent sur branches défeuillées selon cycle local; capsules pendantes, capsules ouvertes et fibres soyeuses contenant graines; kapok en mèches géométriques/alpha calibrées.
- **Microhabitats**. Épiphytes et lianes selon microclimat, humidité et mousse localisée entre contreforts, feuilles mortes, insectes et nids optionnels; éviter d'occuper chaque branche.
- **Saisons, météo et fluides**. Caduc ou brièvement défeuillé selon région et période, floraison et capsules liées à phénologie; fortes pluies, écoulement entre contreforts, ombre de couronne et rafales tropicales.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier attache des folioles à un pétiole commun et stade des capsules à fibres de kapok. Rechercher `ceiba_pentandra` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Garder silhouette d’émergent et continuité des contreforts en lames. Corriger épaisseur ou raccord local sur une coupe et une vue de dessous. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Évaluer largeur des contreforts, ruissellement et corridors. Épiphytes comme modules ou sockets autorisés. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T16, T18, T23, T25, T32, T41. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
