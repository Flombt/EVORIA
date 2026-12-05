# Rendu HDRP d’un arbre dans Unity

## Confirmer versions et paramètres

Les preuves historiques des arbres citent Unity `6000.6.2f1` et HDRP `17.6.0`. Le dépôt principal observé déclare `6000.2.13f1` et possède un lock et cache `17.2.0`, avec un manifest demandant `17.6.0`. Relève éditeur, résolution des packages, Render Pipeline Asset, qualité, Frame Settings, volumes, caméra et API. [Compatibilité du dépôt](migration/reuse-and-compatibility.md) · [HDRP Lit 17.2](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.2/manual/lit-material-inspector-reference.html) · [Pipeline Evoria](../../../../docs/GRAPHICS_PIPELINE.md)

| Surface | Point de départ et validation |
|---|---|
| Tronc et racine | HDRP/Lit opaque diélectrique, couleur intrinsèque, mask map et normales. Les reliefs qui modifient contour, parois ou auto-ombre en vue proche sont inscrits dans la géométrie. |
| Feuillage | Alpha clipping et options double face, transmission ou diffusion compatible avec lumière, épaisseur et qualité |
| Écorce et microhabitat | Blending par masques et géométrie où relief porteur. Comparer coût de plusieurs couches. |
| Eau, résine et glace | Interfaces ciblées avec épaisseur locale et ordre de rendu, variations du milieu partagées |
| Effets mobiles | Shader Graph, HLSL ou VFX Graph pour déformation, particules proches et traces, compute pour une tâche parallèle justifiée |

## Vérifier par chemin et plateforme

Pour l’écorce, faire tourner une source directe à faible incidence sur le même cadre et déplacer la caméra autour de la ligne des reflets. Vérifier le mouvement des ombres de fissures et de pelures, puis comparer ciel diffus, ombre de canopée et lune à exposition documentée. Suivre la [calibration d’éclairage](../../evoria-advanced-lighting-engineering/references/asset-calibration.md) et le [standard du tronc](workflows/trunk-bark-standard.md). La pigmentation et les cartes intrinsèques demeurent les témoins à comparer entre scènes.

Pour un déplacement ou un relief apparent piloté par le matériau, vérifier son mode, son amplitude et sa couverture dans les passes couleur, depth, ombres et motion vectors applicables, sur le package résolu. Un relief apparent doit tenir de profil et en mouvement à la portée prévue. Préserver un maillage de proximité pour les volumes qui portent le contour ou l’ombre. Contrôler que les réglages sec, humide et dépôt sont consommés par la variante effectivement rendue. [Modes de déplacement HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Displacement-Mode.html) · [Pluie et séchage](tree-weather-interactions.md)

1. Contrôle le Frame Debugger pour couleur, ombres, profondeur, variants, assignations de profils de diffusion et culling. Pour le vent et le dithering, vérifie que chaque passe teste la même position et couverture utiles. Si HDRP fournit un matériau ou une passe compatible, compare-la à une version ciblée avant d’ajouter un shader spécialisé.
2. Pour les shaders personnalisés, documente coordonnées monde ou relatives à la caméra, tangentes et normales, données d’instance et déformation précédente. Vérifie les règles du graphe et la prévisualisation de profil de diffusion. Compile dans un Player de cible quand un asset est ajouté. [Motion Vectors HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Motion-Vectors.html)
3. Compare DX12 et Metal sur les builds disponibles. Un contrôle Blender ou une compilation HLSL isolée valide un fragment de la chaîne. Consigne les observations en mouvement, le build, la plateforme, les passes et le temps de trame du résultat Unity. Garde un chemin compatible en rastérisation pour l’exploration.

[Shader Graph 17.6](https://docs.unity3d.com/Packages/com.unity.shadergraph@17.6/manual/index.html) · [VFX Graph 17.6](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.6/manual/index.html) · [Transmission](tree-lighting-transmission.md) · [Audit](tree-quality-audit.md)
