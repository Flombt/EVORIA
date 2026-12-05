# Saule blanc · TREE_WHITE_WILLOW_HERO_01

*Salix alba* · Famille de production ripisylves. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/05_saule_blanc/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_WHITE_WILLOW_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_WHITE_WILLOW_HERO_01.md). [Source botanique](https://www.infoflora.ch/fr/flore/salix-alba.html)

**État du registre**. HERO absent du registre au relevé. **Présence constatée**. Fiche ou outils locaux, source HERO à résoudre. Les mesures de chaque version figurent dans son rapport.

- Sources et ressources existantes à résoudre dans leurs emplacements.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_WILLOW_RIVER_01 (Planned), TREE_WILLOW_YOUNG_01 (Planned), TREE_WILLOW_ERODED_BANK_01 (Planned).

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Berges de rivière, plaines alluviales, sols humides.
- **Gabarit artistique original**. 21 m, diamètre 1,0 m, couronne 15 m; arbre riverain naturel non taillé. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Couronne ample et irrégulière, branches principales ascendantes à obliques, rameaux souples; quelques extrémités retombantes sans reproduire automatiquement le saule pleureur horticole. Asymétrie vers l'eau.
- **Collet et ancrage**. Racines étendues dans alluvions; grosses racines exposées par une berge érodée, radicelles visibles en limite humide, une branche racinaire partiellement immergée; prévoir version de berge en coupe et version à sol plat.
- **Tronc, écorce et bois**. Écorce grise à brunâtre fissurée sur arbre mature, jeunes tiges souples brun-jaune ou olivâtres selon référence, bois humide dans petite fracture. Transition mouillé/sec le long de la berge.
- **Feuillage et canopée**. Feuilles alternes étroites lancéolées, fines dents, face inférieure plus pâle et soyeuse; orienter les feuilles sur les rameaux, créer des variations de reflet argenté au vent sans métal.
- **Organes et accessoires**. Chatons mâles et femelles sur individus distincts; choisir sexe du modèle et ne pas afficher les deux arbitrairement; capsules et graines à aigrettes pour variante femelle.
- **Microhabitats**. Mousse et algues près des racines humides selon submersion, lichen au-dessus de l'eau, cavité d'arbre ancien facultative, bois flotté et débris en accessoires séparés.
- **Saisons, météo et fluides**. Caduc; jeune feuillage clair, été argenté, automne jaune, hiver rameaux nus; vent très visible dans extrémités, pluie ruisselant le long du feuillage, variation du niveau d'eau indépendante.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier revers soyeux, feuille étroite et chatons correspondant au sexe du sujet. L’argenté suit l’angle et la matière. Rechercher `salix_alba` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Garder l’architecture naturelle et les rameaux souples. Éprouver les attaches racinaires sur berge avant une variante de terrain, avec géométrie à plat témoin. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Comparer berge érodée et sol plat, noter niveau d’eau et ancrage. Séparer organes et débris des colliders. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T18, T20, T23, T25, T32, T34. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
