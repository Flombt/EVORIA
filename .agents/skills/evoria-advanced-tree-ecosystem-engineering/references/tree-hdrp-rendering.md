# Rendu HDRP d’un arbre dans Unity

## Confirmer versions et paramètres

Le projet résout Unity `6000.6.2f1`, HDRP, Shader Graph et Visual Effect Graph `17.6.0`. Relève Render Pipeline Asset effectif, qualité, Frame Settings, résolution, scène d’éclairage et API. Pour une configuration, vérifie `ProjectVersion.txt`, manifest, lock et le manuel du package. [Unity 6.6](https://unity.com/releases/editor/whats-new/6000.6.2f1) · [HDRP Lit 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/lit-material-inspector-reference.html) · [Pipeline Evoria](../../../../docs/GRAPHICS_PIPELINE.md)

| Surface | Point de départ et validation |
|---|---|
| Tronc et racine | HDRP/Lit opaque avec albédo, mask map et normales, relief ou géométrie selon la silhouette |
| Feuillage | Alpha clipping et options double face, transmission ou diffusion compatible avec lumière, épaisseur et qualité |
| Écorce et microhabitat | Blending par masques et géométrie où relief porteur. Comparer coût de plusieurs couches. |
| Eau, résine et glace | Interfaces ciblées avec épaisseur locale et ordre de rendu, variations du milieu partagées |
| Effets mobiles | Shader Graph, HLSL ou VFX Graph pour déformation, particules proches et traces, compute pour une tâche parallèle justifiée |

## Vérifier par chemin et plateforme

1. Contrôle le Frame Debugger pour couleur, ombres, profondeur, variants, assignations de profils de diffusion et culling. Pour le vent et le dithering, vérifie que chaque passe teste la même position et couverture utiles. Si HDRP fournit un matériau ou une passe compatible, compare-la à une version ciblée avant d’ajouter un shader spécialisé.
2. Pour les shaders personnalisés, documente coordonnées monde ou relatives à la caméra, tangentes et normales, données d’instance et déformation précédente. Vérifie les règles du graphe et la prévisualisation de profil de diffusion. Compile dans un Player de cible quand un asset est ajouté. [Motion Vectors HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Motion-Vectors.html)
3. Compare DX12 et Metal sur les builds disponibles. Un logiciel d’authoring ou une compilation HLSL isolée valide un fragment de la chaîne. L’acceptation de l’asset exige captures des zones étudiées, mouvement, plateforme et temps de trame. Garde un chemin compatible en rastérisation pour l’exploration.

[Shader Graph 17.6](https://docs.unity3d.com/Packages/com.unity.shadergraph@17.6/manual/index.html) · [VFX Graph 17.6](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.6/manual/index.html) · [Transmission](tree-lighting-transmission.md) · [Audit](tree-quality-audit.md)
