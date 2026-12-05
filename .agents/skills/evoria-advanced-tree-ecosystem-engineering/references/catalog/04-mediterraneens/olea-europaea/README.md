# Olivier ancien · TREE_OLIVE_HERO_01

*Olea europaea* · Famille de production mediterraneens. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/10_olivier_ancien/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_OLIVE_HERO_01.md) · [Rapport historique](../../../../../../../docs/validation/trees/TREE_OLIVE_HERO_01.md). [Source botanique](https://www.infoflora.ch/fr/flore/olea-europaea.html)

**État du registre**. Unity Integration. **Présence constatée**. Source locale, prefab à résoudre. Les mesures de chaque version figurent dans son rapport.

- BLEND [TREE_OLIVE_HERO_01.blend](../../../../../../../ASSETS_3D_READY/Trees/TREE_OLIVE_HERO_01.blend) · 166,194,833 octets.
- FBX [TREE_OLIVE_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/Oleaceae/Olea/europaea/TREE_OLIVE_HERO_01.fbx) · 123,291,804 octets · GUID 333f13cad24b44841bb588bd9139b05a.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_OLIVE_ADULT_01 (Planned), TREE_OLIVE_WILD_01 (Planned), TREE_OLIVE_MULTISTEM_01 (Planned), TREE_OLIVE_DEAD_01 (Planned).

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Paysage méditerranéen sec, oliveraie ancienne ou forme sauvage distincte.
- **Gabarit artistique original**. 8 m, diamètre apparent 1,4 m, couronne 11 m; vieux sujet cultivé à port naturel, sans taille récente. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Tronc court massif, torsions, plusieurs axes et couronne ouverte arrondie; développer une silhouette très asymétrique et des volumes creusés. Ne pas confondre olivier sauvage et cultivar domestique.
- **Collet et ancrage**. Racines latérales irrégulières adaptées au substrat, collet noueux et renflements, racines apparentes entre roches sèches, ancrage large sans contreforts tropicaux.
- **Tronc, écorce et bois**. Écorce gris-brun fissurée, fibres torsadées, grosses cavités à parois épaisses, zones de bois argenté sec, contraste bois vivant et bois dégradé; grandes veines géométriques plutôt qu'un bruit uniforme.
- **Feuillage et canopée**. Feuilles opposées étroites lancéolées coriaces, dessus vert grisâtre et dessous argenté, texture de surface fine et réflexion directionnelle non métallique. Petits rameaux très nombreux dans couronne aérée.
- **Organes et accessoires**. Petites fleurs claires en groupes, olives vertes puis violet-noir selon maturation et variété, pédicelles, fruits au sol; éviter de faire toutes les olives noires sur chaque arbre.
- **Microhabitats**. Lichens gris et orangés, mousse localisée si conditions humides, cavités et bois ancien, insectes optionnels; sol sec avec feuilles fines et noyaux, sans fougères humides par défaut.
- **Saisons, météo et fluides**. Persistant avec renouvellement des feuilles, floraison et fruits selon climat; vent sec, reflets argentés au mouvement, pluie temporaire sur bois et feuilles, stress hydrique sans filtre jaune général.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier feuilles opposées, revers argenté diélectrique, stade des fleurs et olives selon cultivar et période. Rechercher `olea_europaea` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Préserver la torsion, les veines et les creux du sujet ancien. Tester le contraste bois vivant/bois dégradé avec la même lumière. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Varier terrain sec, pente ou individu cultivé documenté. Localiser fruits et creux par étendue utile. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T18, T21, T22, T23, T25, T28. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
