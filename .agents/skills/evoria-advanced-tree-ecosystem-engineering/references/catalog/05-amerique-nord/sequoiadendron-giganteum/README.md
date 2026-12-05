# Séquoia géant · TREE_GIANT_SEQUOIA_HERO_01

*Sequoiadendron giganteum* · Famille de production amerique nord. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/13_sequoia_geant/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_GIANT_SEQUOIA_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_GIANT_SEQUOIA_HERO_01.md). [Source botanique](https://www.nps.gov/seki/learn/nature/bigtrees.htm)

**État du registre**. Modeling. **Présence constatée**. FBX local, source principale à résoudre. Les mesures de chaque version figurent dans son rapport.

- FBX [TREE_GIANT_SEQUOIA_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/Cupressaceae/Sequoiadendron/giganteum/TREE_GIANT_SEQUOIA_HERO_01.fbx) · 64,681,628 octets · GUID 8d893af799e6ebd4aa5a5ca19badae8c.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_GIANT_SEQUOIA_MATURE_01 (Planned), TREE_GIANT_SEQUOIA_YOUNG_01 (Planned), TREE_GIANT_SEQUOIA_FIRE_SCAR_01 (Planned), TREE_GIANT_SEQUOIA_DEAD_SNAG_01 (Planned).

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Forêt montagnarde de Sierra Nevada, grands bosquets; biome spécifique.
- **Gabarit artistique original**. 65 m, diamètre à hauteur de poitrine 5 m, couronne 23 m; grand adulte, dimensions artistiques non record. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Tronc monumental largement évasé à la base, axe dominant, couronne haute irrégulière, branches très grandes à plusieurs dizaines de mètres. Préserver sensation d'échelle humaine; éviter de reproduire Sequoia sempervirens.
- **Collet et ancrage**. Racines principalement peu profondes et très étendues; collet monumental, ramifications horizontales suggérées, relief exposé local seulement; ne pas inventer pivot géant proportionnel à la hauteur.
- **Tronc, écorce et bois**. Écorce très épaisse, fibreuse, rouge-brun, sillons verticaux profonds; relief géométrique massif puis fibres en textures fines. Cicatrice de feu optionnelle crédible et séparée, bois intérieur différent.
- **Feuillage et canopée**. Petites feuilles écailleuses ou en alène disposées en spirale, appliquées aux rameaux; modéliser groupes de pousses 3D avec détails de proximité, pas longues aiguilles plates.
- **Organes et accessoires**. Cônes ovoïdes ligneux relativement petits par rapport au tronc, écailles organisées, graines et cônes au sol; proportions vérifiées sur référence.
- **Microhabitats**. Bois mort au pied, lichen et mousse selon humidité, cavité de feu sur variante dédiée, branches tombées volumineuses; éviter de couvrir uniformément l'écorce de mousse.
- **Saisons, météo et fluides**. Persistant; neige sur branches, lumière rasante révélant sillons, vent lent de l'axe et plus rapide des rameaux; état de feu historique optionnel, sans simulation d'incendie.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier pousses à petites feuilles écailleuses ou en alène et petits cônes ovoïdes. Distinguer Sequoia sempervirens. Rechercher `sequoiadendron_giganteum` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Garder le rapport d’échelle du fût monumental. Calibrer relief fibreux et silhouette au pied et à l’échelle de la canopée. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Profil Sierra Nevada ou station dûment justifiée. Prévoir emprise racinaire étendue et obstacle de branches tombées selon le lieu. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T16, T18, T21, T24, T35, T41. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
