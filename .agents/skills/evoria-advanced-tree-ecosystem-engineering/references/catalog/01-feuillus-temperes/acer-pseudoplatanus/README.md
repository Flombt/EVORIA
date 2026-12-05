# Érable sycomore · TREE_SYCAMORE_MAPLE_HERO_01

*Acer pseudoplatanus* · Famille de production feuillus temperes. [Profil structuré](profile.json) · [Mission individuelle](PROMPT.md)

## Sources et présence

[README historique intégral](../../../../../../../EVORIA_Tree_Library/07_erable_sycomore/README.md) · [Fiche botanique du dépôt](../../../../../../../docs/art/trees/TREE_SYCAMORE_MAPLE_HERO_01.md) · Rapport historique à retrouver. [Source botanique](https://www.infoflora.ch/fr/flore/acer-pseudoplatanus.html)

**État du registre**. HERO absent du registre au relevé. **Présence constatée**. Source locale, prefab à résoudre. Les mesures de chaque version figurent dans son rapport.

- BLEND [TREE_SYCAMORE_MAPLE_HERO_01.blend](../../../../../../../ASSETS_3D_READY/Trees/TREE_SYCAMORE_MAPLE_HERO_01.blend) · 117,105,871 octets.
- FBX [TREE_SYCAMORE_MAPLE_HERO_01.fbx](../../../../../../../Assets/_Project/Environment/Trees/Sapindaceae/Acer/pseudoplatanus/Models/TREE_SYCAMORE_MAPLE_HERO_01.fbx) · 101,478,028 octets · GUID 60c8c8031579a8f4b944928d44b4714b.

[Inventaire avec chemins, méthodes et copies](../../../migration/inventory.md). Les futures variantes gardent leur identifiant individuel et le même taxon.

## Anatomie et intention de scène

Les exigences historiques suivantes documentent l’intention. Vérifier les traits sur les sources et mesurer les dimensions du modèle contrôlé.

- **Biome cible original**. Forêt tempérée fraîche, ravins, pentes et lisières.
- **Gabarit artistique original**. 26 m, diamètre 0,95 m, couronne 16 m; mature en clairière. Ces dimensions sont des cibles, pas des limites scientifiques.
- **Silhouette et axes**. Couronne arrondie et étalée, branches principales divergentes et rameaux opposés; silhouette moins noueuse que le chêne, irrégularités dues à la compétition lumineuse.
- **Collet et ancrage**. Collet élargi, racines latérales et obliques sur pente, quelques zones affleurantes au milieu de pierres; éviter de garantir une architecture pivotante universelle.
- **Tronc, écorce et bois**. Écorce jeune grise assez lisse, mature gris-brun se détachant par plaques irrégulières; variations locales ocre sous les plaques, cicatrices et bois exposé ponctuel. Ne pas reproduire le motif tricolore du platane.
- **Feuillage et canopée**. Feuilles opposées à cinq lobes palmés et bords dentés, nervures rayonnantes et long pétiole; créer des lobes et sinus variables, face inférieure plus mate, dégâts d'insectes légers.
- **Organes et accessoires**. Doubles samares ailées attachées en paires, grappes de fleurs verdâtres pendantes, bourgeons opposés; prévoir samares sèches au sol et variante de rotation en chute.
- **Microhabitats**. Lichen en plaques, mousse dans collet humide, champignon sur branche morte, litière de grandes feuilles et samares; taches foliaires optionnelles non diagnostiques.
- **Saisons, météo et fluides**. Caduc; printemps jeunes feuilles, floraison discrète, été feuillage plein, automne souvent jaune à brun selon individu, hiver sans feuilles; pluie sur grandes surfaces foliaires.

## Décisions et sortie attendue

- **Références à ouvrir**. Vérifier feuilles opposées à lobes palmés et samares doubles. Distinguer les plaques gris-brun du motif du platane. Rechercher `acer_pseudoplatanus` dans la base Factory pour les concepts et les métadonnées. [Index visuel](../../../evidence/reference-factory.md).
- **Réemploi**. Préserver les rameaux opposés et la silhouette asymétrique. Échantillonner grain et plaques d’écorce par hauteur. Classer chaque pièce avec sa preuve avant toute correction. [Réemploi par composant](../../../workflows/reuse-modes.md).
- **Matériau**. Séparer pigmentation, normales, AO, rugosité, épaisseur et états. Relier la réponse au matériau et au composant vérifiés. [Contrats matériau et export](../../../workflows/asset-pipeline.md).
- **Placement et attaches**. Comparer ravin frais et lisière. Répartir les samares sur des attaches opposées et contrôler les racines près des rochers. Renseigner largeur, pivot, emprise et sockets depuis l’asset mesuré. Les contraintes et budgets inconnus sont à renseigner lors de l’admission si elle est demandée.
- **Validation**. T17, T19, T21, T23, T25, T39. Reproduire sur la version réellement inspectée. Relever les défauts et leur priorité. [Matrice de validation](../../../validation/scenarios.md).
- **Livraison**. Pour une production autorisée, suivre le [standard Model First](../../../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, livrer le `.blend` éditable avec aperçu, provenance utile, cotes, emprise et attaches. Pour les intégrations ou remises documentaires demandées, utiliser le [guide de revue](../../../workflows/review-handoff.md).
