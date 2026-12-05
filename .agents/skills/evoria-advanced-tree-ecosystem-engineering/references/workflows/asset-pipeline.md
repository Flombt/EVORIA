# Du modèle éditable au prefab HDRP

Suivre le [standard Model First](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). Pour `MODEL_ONLY`, appliquer la construction, les matériaux et l’aperçu au `.blend`. Les étapes d’export, d’import et de qualification HDRP s’appliquent au périmètre explicitement demandé.

## Construire et corriger

Procède par silhouette métrique nue, collet et axes, branches, rameaux, feuilles/aiguilles, organes, microhabitats, UV et bake, matériau, contrôle studio, LOD et import. Les parties conservées ont leur preuve. Pour une source historique, utilise ses collections et méthodes ; pour une nouvelle ressource, sépare guides, high poly, maillage de jeu, racines, feuillage, accessoires, colliders, export et revue. Le [pipeline Blender](../blender-tree-pipeline.md) complète les opérations existantes.

Appliquer le [standard du tronc, de l’écorce et des appuis](trunk-bark-standard.md) avant de bloquer les axes et à la revue de chaque échelle de relief. Les contrôles de la matière ligneuse couvrent notamment les parois réellement visibles, la continuité d’UV aux raccords et deux incidences rasantes à cadrage fixe.

- Vérifier hauteur, diamètre à 1,30 m sur tronc adapté (sinon expliquer la mesure), hauteur et emprise du houppier, branches maîtresses, âge, compétition et asymétries. Pour les racines, confirmer support, érosion, profondeur utile et continuité entre fibres du collet et celles des racines. Garde des variantes de substrat et d’exposition quand les preuves les justifient.
- Traiter en géométrie les cavités inspectables, les écorces décollées et les fissures qui modifient silhouette, profondeur ou auto-ombre. Orienter UV, matière et fibres sur les fourches. Les mousses, racines adventives, lichens et champignons sont localisés selon support et microclimat.
- Construire unités de feuilles recto-verso, bourgeons, rameaux courts/longs, cônes, fruits ou autres organes à l’échelle. Contraindre chaque pétiole à son attache, préserver nervures utiles et phyllotaxie. Réserver les cartes alpha aux distances mesurées. Faire correspondre leurs mips, seuils et ombres à la silhouette.
- Vérifier les bakes dans la même triangulation, les mêmes UV et la même base tangentielle que l’export. Contrôler cage, marges de mips, coutures et densité aux raccords. Réutiliser espaces de couleur, conventions de données et matériaux compatibles. Comparer les résolutions candidates au cadrage réel et justifier un atlas plus dense par un gain visuel et son coût mémoire.

## Lumière, vent et conditions du monde

L’arbre possède épaisseur, normale, rugosité, distribution de pigments, attaches et déformation. Le [standard commun](../../../../../docs/art/ASSET_PRODUCTION_STANDARD.md) garde la Base Color intrinsèque. Vérifie au moins deux directions dans le [studio de calibration](../../../evoria-advanced-lighting-engineering/references/asset-calibration.md). Pour la conversion roughness/smoothness, double face, transmission native et Mask Map, lire les catégories d’import de la version HDRP. Mesurer face/dos à exposition fixe, garder le contrôle sous source occultée puis sous aube, midi et lune. Réserver l’émission aux sources identifiées.

Le vent commun fournit amplitude, direction et variation spatiale/temps. Conserver l’ancrage, transmettre les déformations du tronc aux branches puis aux terminaisons, différencier phases des individus. Tester passes visibles, ombres, profondeur, motion vectors applicables, transitions de LOD et bounds. Les états météo, fluide et saison sont lus via les [contrats](data-contracts.md). Le feuillage du mélèze varie avec sa phénologie. La neige et la pluie utilisent masques par exposition et données de station.

## Export, import et vérification sur demande

Exporter une liste explicite de collections runtime et inspecter quelques modules représentatifs. Évaluer les instances et modifiers lorsque nécessaire dans une copie, préserver les données de source. Contrôler tableaux d’UV, canaux et sémantique du vent, normals, tangentes, positions et bind transforms. La capsule de tronc et les colliders de racines utiles doivent être plus légers que le maillage proche. Vérifier l’étalon à 1 m et le pivot au collet dans les deux outils. Garde les accessoires et l’HDRI de présentation dans la scène d’[aperçu Blender](../../../evoria-advanced-lighting-engineering/references/blender-asset-preview.md). Exporte la liste autorisée depuis la scène source.

Dans Unity utiliser les points d’entrée de production identifiés par la fiche, et confirmer les dossiers hérités pour les assets existants. La présence d’un .cs ou d’un FBX indique un chemin à tester. Pour déclarer le prefab autonome, instancier dans une scène d’essai, vérifier réouverture, références, matériaux, surfaces, collision à hauteur de joueur et réaction dans les profils lumière pris en charge. Qualifier [Unity HDRP et les versions](../migration/reuse-and-compatibility.md). Vérifier que les modifications de version conservent le GUID. [Vues et mesures](review-handoff.md)
