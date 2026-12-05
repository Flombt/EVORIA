# Cerisier sauvage / merisier · TREE_WILD_CHERRY_HERO_01

*Prunus avium* · Famille de production feuillus temperes. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/18_cerisier_sauvage/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_WILD_CHERRY_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_WILD_CHERRY_HERO_01.md). [Source botanique](https://www.infoflora.ch/fr/flore/prunus-avium.html)

**État du registre**. Unity Integration. **Présence constatée**. Source locale, prefab à résoudre. Les mesures de chaque version figurent dans son rapport.

- BLEND [TREE_WILD_CHERRY_HERO_01.blend](../../../../../../../ASSETS_3D_READY/Trees/TREE_WILD_CHERRY_HERO_01.blend) · 156,414,442 octets.
- FBX [TREE_WILD_CHERRY_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/Rosaceae/Prunus/avium/TREE_WILD_CHERRY_HERO_01.fbx) · 180,092,588 octets · GUID 8fff1e76def2f0d428a2c9e775d35033.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_WILD_CHERRY_FLOWER_01 (Planned), TREE_WILD_CHERRY_FRUIT_01 (Planned), TREE_WILD_CHERRY_YOUNG_01 (Planned), TREE_WILD_CHERRY_OLD_01 (Planned).

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Lisières et forêt tempérée, sols drainés, clairières.
- **Gabarit artistique original**. 20 m, diamètre 0,65 m, couronne 12 m; arbre adulte sauvage non cultivar ornemental. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Fût relativement droit, couronne ovoïde à pyramidale puis étalée, branches irrégulières, rameaux courts florifères distincts; silhouette élégante et moins dense que hêtre.
- **Collet et ancrage**. Racines obliques et latérales variables, collet plutôt discret, quelques émergences sur pente; prévoir une variante sans grosses racines apparentes.
- **Tronc, écorce et bois**. Écorce jeune brun rouge brillant modéré, lenticelles horizontales et bandes exfoliantes; vieux tronc plus sombre et fissuré par zones, gomme ambrée localisée sur blessure plausible distincte de résine de pin.
- **Feuillage et canopée**. Feuilles simples alternes ovales à pointe allongée, bords dentés, pétiole et petites glandes souvent visibles près de la base du limbe; courbure et couleurs naturelles.
- **Organes et accessoires**. Fleurs blanches à cinq pétales en groupes, étamines et pistil détaillés, boutons fermés et ouverts; cerises petites rouges à noirâtres à maturité, pédoncules et fruits tombés; ne pas confondre merisier et sakura rose double horticole.
- **Microhabitats**. Lichen local, mousse basale en milieu humide, pollinisateurs optionnels en floraison, oiseaux sur perchoirs, pétales et fruits au sol; gomme en module rare.
- **Saisons, météo et fluides**. Caduc; floraison blanche au printemps selon climat, feuillage estival, fructification, automne jaune/orange/rouge variable puis hiver nu; chute de pétales localisée en VFX seulement après validation.

## Décisions et sortie attendue

- **Références à ouvrir**. Comparer rameaux florifères, feuilles simples à glandes proches du limbe et fleurs à cinq pétales. Distinguer d’un cultivar à fleurs doubles. Rechercher `prunus_avium` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Garder fût et lenticelles. Tester continuité des bandes exfoliantes et du bake au collet avant de changer le matériau de fond. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Lisière drainée, variantes floraison et fruit selon calendrier. Drupes et pétales au sol en modules. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T17, T21, T23, T25, T28, T35. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
