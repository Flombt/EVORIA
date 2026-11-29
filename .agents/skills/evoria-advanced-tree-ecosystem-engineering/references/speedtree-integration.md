# SpeedTree et autres chemins de production

## Choisir à partir du besoin

SpeedTree peut fournir graphes de génération, déclinaisons, vent et LOD préparés pour Unity, selon la version d’export et l’importeur. Utilise-le lorsque ce chemin répond à l’anatomie, aux données de vent, au contrôle du LOD et au budget. Consulte l’importeur intégré Unity 6.6, l’extension et les réglages acceptés. Le lock d’Evoria ne fixe aucun package SpeedTree, ni un Modeler installé. L’importeur natif et le Modeler externe se vérifient séparément. [Import SpeedTree Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/creating-environments/script-terrain/terrain-trees/speed-tree/speed-tree)

| Chemin | Épreuve discriminante |
|---|---|
| SpeedTree | Import d’une essence test avec version au clair. Examiner matériaux HDRP, données de vent, réglages de LOD et options de billboards visibles dans la cible. |
| Blender avec Geometry Nodes | Construire courbes, maillages, pivots et LOD adaptés aux besoins des racines et jonctions. Tester le contrôle artistique sur une variante. |
| Asset tiers ou scan | Vérifier provenance, droits, format et budget. Préparer retopologie, matériaux, LOD et vent si absents. |
| Mixte | Réserver la génération au volume répétable et les racines, blessures ou habitats de gros plan au travail dédié. Conserver des repères partagés. |

## Particularités de la chaîne

1. Vérifie les versions et options SpeedTree dans la documentation de l’exporteur effectivement disponible. À l’import, observe la prévisualisation du vent et son réglage, l’assignation de matériaux, le nombre de submeshes et les seuils automatisés. Les guides Modeler 10 éclairent son export sans qualifier une installation locale. [Import Unity dans le manuel SpeedTree Modeler 10](https://docs.unity.com/en-us/speedtree-modeler/10/import-to-unity)
2. Compare l’asset SpeedTree à une voie Blender sur un plan témoin. Mesure silhouette, tronc, découpe du feuillage, motion vectors, culling, ombres et changements de LOD. Vérifie DX12 et Metal lorsque disponibles.
3. Contrôle les conditions de licence du Modeler et de chaque ressource avant de choisir ou transférer. Demande autorisation de toute dépense. Pour un besoin hors de ce périmètre, propose une méthode Blender ou à partir du projet existant.

[LOD](tree-lod-impostors.md) · [Rendu HDRP](tree-hdrp-rendering.md) · [Assets et licence](../../evoria-photorealistic-assets/SKILL.md)
