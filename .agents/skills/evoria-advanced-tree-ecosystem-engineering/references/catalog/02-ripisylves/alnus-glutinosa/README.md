# Aulne glutineux · TREE_BLACK_ALDER_HERO_01

*Alnus glutinosa* · Famille de production ripisylves. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/06_aulne_glutineux/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_BLACK_ALDER_HERO_01.md) · Rapport historique à retrouver. [Source botanique](https://www.infoflora.ch/fr/flore/alnus-glutinosa.html)

**État du registre**. HERO absent du registre au relevé. **Présence constatée**. Fiche ou outils locaux, source HERO à résoudre. Les mesures de chaque version figurent dans son rapport.

- Sources et ressources existantes à résoudre dans leurs emplacements.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Variantes du registre à préserver — TREE_ALDER_WETLAND_01 (Planned), TREE_ALDER_RIVER_01 (Planned), TREE_ALDER_YOUNG_01 (Planned).

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Ripisylve, sols engorgés, bassin humide, eaux douces.
- **Gabarit artistique original**. 19 m, diamètre 0,65 m, couronne 10 m; adulte de bord de bassin. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Fût plutôt droit ou plusieurs axes sur variante, silhouette ovoïde à conique irrégulière, branches assez fines et couronne moins massive qu'un chêne. Créer une base adaptée aux berges.
- **Collet et ancrage**. Réseau latéral dans sol humide, racines exposées dans la boue; nodules de symbiose Frankia possibles sur module racinaire de coupe, non sur tronc. Pas de racines-échasses de palétuvier génériques.
- **Tronc, écorce et bois**. Écorce jeune lisse gris-brun puis sombre et fissurée en petites plaques avec l'âge; bois frais exposé pouvant évoluer vers des tons orangés après coupe, sans teinte orange permanente sur tout le tronc.
- **Feuillage et canopée**. Feuilles alternes arrondies à obovales, apex souvent échancré ou obtus, marges dentées, nervures visibles; jeune feuillage parfois collant, variations mates/satinées. Rameaux à bourgeons pédonculés.
- **Organes et accessoires**. Chatons mâles allongés, structures femelles plus petites puis infrutescences ligneuses sombres persistantes ressemblant à de petits cônes; elles ne sont pas des cônes de conifères.
- **Microhabitats**. Mousse basale, dépôts humides sur racines, lichen local, débris végétaux et infrutescences tombées, cavité ou champignon seulement si état ancien plausible.
- **Saisons, météo et fluides**. Caduc; bourgeons et chatons de fin hiver/printemps selon climat, feuilles vertes pouvant tomber sans grand spectacle automnal; crues et humidité du pied, gel localisé sans modifier automatiquement le tronc.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier limbes obovales à apex souvent échancré et infrutescences ligneuses. Bois fraîchement coupé et écorce adulte se traitent séparément. Rechercher `alnus_glutinosa` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Garder la silhouette légère et les courbures locales. Sur coupe, examiner racines latérales en milieu engorgé avant tout volume supplémentaire. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Tester bord de bassin et alluvion. Garder les nodules possibles sur module racinaire documenté. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T18, T20, T21, T23, T25, T34. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
