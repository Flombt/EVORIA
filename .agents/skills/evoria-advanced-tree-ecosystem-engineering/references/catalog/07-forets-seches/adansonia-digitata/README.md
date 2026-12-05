# Baobab africain · TREE_BAOBAB_HERO_01

*Adansonia digitata* · Famille de production forets seches. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/17_baobab_africain/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_BAOBAB_HERO_01.md) · Rapport historique à retrouver. [Source botanique](https://powo.science.kew.org/taxon/558628-1)

**État du registre**. HERO absent du registre au relevé. **Présence constatée**. FBX local, source principale à résoudre. Les mesures de chaque version figurent dans son rapport.

- FBX [TREE_BAOBAB_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/Malvaceae/Adansonia/digitata/Models/TREE_BAOBAB_HERO_01.fbx) · 75,120,220 octets · GUID 1a3b92d124f271a40972296a2d48ec0d.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Les futures variantes gardent leur identifiant individuel et le même taxon.

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Savane et forêts sèches tropicales d'Afrique; climat saisonnier.
- **Gabarit artistique original**. 18 m, diamètre 5 m, couronne 19 m; adulte monumental en forme de bouteille. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Tronc renflé massif et irrégulier, couronne ouverte de grosses branches tortueuses, axes terminaux plus fins évoquant racines en période sans feuilles; proportions non assimilables à un arbre normal gonflé uniformément.
- **Collet et ancrage**. Système étendu dans substrat sec, racines latérales et collet massif, quelques racines apparentes discrètes; pas de contreforts tropicaux hauts copiés du kapokier.
- **Tronc, écorce et bois**. Écorce gris-brun à surface relativement lisse et fibreuse, plis doux, zones cicatrisées et fissures localisées, pas de mosaïque de liège; bois intérieur spécifique sur blessure optionnelle.
- **Feuillage et canopée**. Feuilles composées palmées, souvent cinq à sept folioles chez adulte, pédoncules et pétioles proportionnés; feuilles saisonnières regroupées en extrémités, pas de canopée dense permanente.
- **Organes et accessoires**. Grandes fleurs pendantes blanches, étamines nombreuses et pétales souples, fruits ovoïdes à coque veloutée pendus par pédoncule long; fruit ouvert en accessoire d'étude, saison adaptée.
- **Microhabitats**. Lichens et cavité possible sur vieux individu, nids selon contexte, poussière et débris secs; mousse uniquement si niche crédible et humidité locale, pas de tapis forestier tempéré.
- **Saisons, météo et fluides**. Saison sèche généralement sans feuilles, saison humide avec feuillage; floraison et fructification selon données locales. Pluie assombrissant écorce puis séchage, vent sur grandes folioles, pas de neige par défaut.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier feuilles palmées composées, fleurs pendantes et fruits à coque veloutée au stade et en saison compatibles. Rechercher `adansonia_digitata` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Garder l’axe monumental irrégulier et les branches observées. Vérifier gradients de diamètre et silhouette nue avant correction de fibre. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Port sec saisonnier. Mesurer emprise du collet, points d’attache de fruits et redistribution en saison humide. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T16, T17, T21, T23, T25, T35. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
