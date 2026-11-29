# Intégration caméra dans HDRP

## Confirmer la configuration utilisée

La référence actuelle est Unity `6000.6.2f1`, HDRP, Shader Graph et Visual Effect Graph `17.6.0` et Input System `1.19.0`. Recontrôle `ProjectVersion.txt`, le manifest, le lock et la documentation du package. Pour l’essai, note `Render Pipeline Asset` et Quality, `Frame Settings` par caméra, couches de Volume et point d’ancrage, API graphique, culling mask, ratio interne/externe et options d’historique. Le masque de Volume sélectionne des overrides et le culling mask des objets rendus. [Version de l’éditeur](https://unity.com/releases/editor/whats-new/6000.6.2f1) · [Frame Settings HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Frame-Settings.html) · [Pipeline Evoria](../../../../docs/GRAPHICS_PIPELINE.md)

| Besoin de perception | Choix de départ | Vérification |
|---|---|---|
| Exposition, profondeur de champ, flou et lentille native | Volume avec override approprié et profils de caméra | Priorité, poids, distance de fondu, point de mesure et effet réel en vue Game |
| Brouillard et pluie | Global Volume, Local Volumetric Fog et effets VFX dans le monde | Entrée/sortie, accumulation dans les historiques, ombres et coût des zones denses |
| Immersion | Water natif et ses capacités Underwater si adaptées | Masque et profondeur, transparents, rendus au-dessus et au-dessous |
| Distorsion, masques et matières | HDRP/Lit ou Shader Graph, code ShaderLab/HLSL ciblé si nécessaire | Buffers, espace des UV et disponibilité des matériaux/variantes dans le Player |
| Traitement personnalisé délimité | Custom Pass ou Custom Post Process selon buffers et ordre requis. Compute Shader seulement pour un état parallèle réellement consommé. | Vérifier accès/ordre couleur, profondeur ou vecteurs, ressources et durée de vie. |

[Shader Graph 17.6](https://docs.unity3d.com/Packages/com.unity.shadergraph@17.6/manual/index.html) · [VFX Graph 17.6](https://docs.unity3d.com/Packages/com.unity.visualeffectgraph@17.6/manual/index.html) · [Rendu HDRP Evoria](../../evoria-hdrp-rendering/SKILL.md)

## Vérifier le point d’injection et l’image temporelle

1. Choisis le point d’injection d’après ce que la passe doit lire. Identifie opaque, transparents, color pyramid, depth et motion dans la documentation et le Frame Debugger. Une passe ne lit pas et n’écrit pas le même buffer couleur dans des conditions qui créent une boucle. Prépare une source distincte ou la ressource HDRP supportée. Efface, réutilise et libère les buffers au cycle de vie choisi. [Points d’injection HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Custom-Pass-Injection-Points.html)
2. Utilise les UV et l’échelle du RTHandle du viewport courant. Avec résolution dynamique ou DLSS, vérifie l’échelle des entrées propres à la caméra et les étapes avant/après upscaling. Calibre lens et effets plein écran au ratio final. [Post-processing personnalisé et résolution dynamique](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/custom-post-processing-dynamic-resolution-dlss.html)
3. Vérifie TAA, vecteurs de mouvement et reprojection sur panorama, gouttes rapides, feuillage et ligne d’eau. Water 17.6 a des limites de vecteurs de mouvement qui peuvent donner des traînées avec l’anti-aliasing temporel. Compare grossissement, ghosting et rejet d’historique après changement de mode. Calibre un repli compatible avant d’ajouter une nouvelle couche. [Anti-aliasing HDRP 17.6](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Anti-Aliasing.html) · [Capacités Water](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/water-capabilities-of-the-water-system.html)
4. Qualifie Windows DX12 et macOS Apple Silicon Metal si disponibles. Note effets et variantes réellement présents. Garder un chemin HDRP rastérisé lisible pour les profils jouables. Utilise le Frame Debugger pour l’ordre et le Profiler pour les coûts, avec les mêmes paramètres de caméra.

[Vision humaine](human-vision.md) · [Lentille physique](physical-camera-optics.md) · [Performances](camera-performance.md)
