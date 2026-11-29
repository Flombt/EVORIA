# Instanciation, culling et coût du peuplement

## Comparer les voies disponibles

| Méthode | Rôle et point à vérifier |
|---|---|
| SRP Batcher | Réduit la préparation CPU des draw calls avec matériaux et shaders compatibles. Examiner la raison d’un batch interrompu. |
| GPU Instancing | Regroupe des instances compatibles du même maillage et matériau. Vérifier les propriétés per-instance, le shader et le chemin réellement sélectionné. |
| GPU Resident Drawer HDRP | Utilise BatchRendererGroup pour des Mesh Renderers compatibles. Besoin de compute sur la cible, shader DOTS instancing et variants adéquats. Tester l’éligibilité d’un prefab. |
| BatchRendererGroup explicite | Contrôle du culling et des buffers pour des lots justifiés. Responsabilité de données, passes et cycle de vie accrue. |
| Rendu indirect | Une liste d’instances, arguments et filtres sur GPU aide si calcul et mesure le justifient. Vérifier visibilité dans chaque caméra et coût du dispatch. |
| Arbres Terrain | Chemin de peuplement intégré à comparer avant un système spécialisé. Mesurer support des LOD, matériaux, colliders et vent. |

[Choisir une méthode de draw calls, Unity 6.6](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/reduce-draw-calls/optimizing-draw-calls-choose-method)

## Qualifier GPU Resident Drawer en HDRP 17.6

Dans la documentation du package résolu, activer `Instanced Drawing` dans l’asset HDRP et gérer `BatchRendererGroup Variants` selon le manuel. Teste au moins un `MeshRenderer` avec shader compatible DOTS instancing. Parmi les limitations documentées figurent `MaterialPropertyBlock`, `Animate Cross-fading` actif et certaines options d’éclairage ou callbacks par instance. Contrôle chaque combinaison avant d’adopter un chemin. Le Frame Debugger indique par exemple les `Hybrid Batch Group` pour les lots concernés. Définis un repli et vérifie la prise en charge du calcul sur les cibles. [GPU Resident Drawer HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/gpu-resident-drawer.html) · [Éligibilité HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/make-object-compatible-gpu-rendering.html)

## Mesurer le goulot réel

Rassemble variantes réutilisables de mesh et matériau, avec variations de données adaptées au chemin. Mesure temps CPU main/render, draw calls, SetPass, GPU, triangles et charge des mips. En contre-jour ou dans un couvert, le clipping alpha, le surdessin et les ombres peuvent dominer. Resserre les cards, regroupe les fonctions et réduis le recouvrement. Valide le culling et l’enveloppe de vent pour caméra et ombres. Compare un bosquet et une forêt dense avec mêmes conditions, puis évalue les gains et les pertes sur le Player. [Performance](tree-performance.md) · [LOD](tree-lod-impostors.md)
