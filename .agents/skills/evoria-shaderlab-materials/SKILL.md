---
name: evoria-shaderlab-materials
description: >-
  Construire ou corriger un matériau de surface Evoria avec HDRP/Lit, Shader Graph ou ShaderLab, notamment les textures PBR, les couches, les détails et leurs réglages d’import.
---

# Matériaux HDRP

1. Examine la surface dans la référence d’éclairage HDRP. Essaie `HDRP/Lit` pour les propriétés communes, Layered Lit si le mélange demandé y est représentable et un Shader Graph ciblé pour un calcul spécifique. Vérifie sur le shader choisi la disponibilité de Height, Detail, Emission, Thickness, Coat et le mode de surface.
2. Contrôle les entrées à l’import. Utilise sRGB pour la couleur perceptuelle, des données linéaires pour les masques et le type Normal Map pour les normales. Dans la Mask Map HDRP, place Metallic en R, Ambient Occlusion en G, Detail Mask en B et Smoothness en A. Inverse la roughness uniquement si la source exprime bien la grandeur opposée. Affiche chaque canal isolé quand le résultat est ambigu. [Mask Map et Detail Map HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/Mask-Map-and-Detail-Map.html)
3. Règle l’échelle réelle du motif, puis ajoute du détail proche et des variations larges si la répétition reste lisible. Utilise la pente, la hauteur ou un masque peint pour le mélange. Réserve le triplanaire aux surfaces qui le justifient et évalue ses lectures supplémentaires. Fusionne les normales avec une méthode cohérente en espace tangent.
4. Pour les végétaux, choisis un cutout cohérent entre ombres et couleur et règle épaisseur et transmission selon la feuille. Pour les sols, l’écorce, la mousse, la boue et la roche, règle la réponse diélectrique et la finesse des détails sous plusieurs angles, dont une lumière rasante.

## Exemple et validation

Pour une roche moussue, calibre d’abord la roche sèche puis ajoute une couche sur les surfaces supérieures humides à partir d’un masque de pente et de variations locales. Compare la limite sèche–humide, la répétition à mi-distance et l’aspect en contre-jour. Si la roche paraît plastique, inspecte la smoothness, les couleurs et les normales en canaux isolés. Valide les mips, le coût GPU si les couches se multiplient et le rendu dans le Player pour repérer un shader ou une variante manquante.

Associe `evoria-hlsl-graphics` lorsqu’un nœud personnalisé est nécessaire, `evoria-photorealistic-assets` pour les textures source et `evoria-art-direction` pour juger l’intégration. [Manuel des matériaux HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)
