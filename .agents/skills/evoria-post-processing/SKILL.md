---
name: evoria-post-processing
description: >-
  Régler ou diagnostiquer le traitement final des images HDRP d’Evoria, dont exposition, tonemapping, couleurs, anti-aliasing, bloom et effets cinématographiques.
---

# Traitement final de l’image

Pour comparer des assets naturels, contrôler l’exposition et les effets de caméra selon le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Fige une scène et un cadrage avec l’exposition fixe et un réglage neutre comme contrôle. Vérifie au préalable qu’éclairage, matériaux et balance des valeurs produisent les contrastes attendus. Contrôle la caméra, le masque, les priorités et les distances de mélange des Volumes.
2. Ajuste l’exposition et sa plage d’adaptation, le tonemapping, puis la balance des blancs et le color grading. Compare ombres, tons moyens et hautes lumières sur une surface neutre et sur le paysage. Garde le bloom, le vignettage et les aberrations suffisamment discrets pour préserver les silhouettes et les couleurs.
3. Compare TAA à résolution native sur un travelling de référence. Si une image scintille ou laisse des traînées, contrôle d’abord la résolution interne, les vecteurs de mouvement, l’alpha cutout, les détails fins et les effets temporels. Change un paramètre à la fois.
4. Prépare des réglages de Volume par contexte (sous-bois, zone ouverte ou pluie) si le besoin le justifie. Pour un profil de capture, règle mise au point, profondeur de champ et flou de mouvement séparément des réglages interactifs. Estime le coût par qualité et vérifie la stabilité au changement de contexte.

## Exemple et validation

Sors du sous-bois vers la prairie en gardant le ciel visible. Compare l’image fixe puis la transition dans les deux sens. Une prairie blanche et un sol noir demandent de vérifier si des valeurs sont écrêtées, puis de comparer exposition, éclairage et tonemapping. Les vues proches, intermédiaires et panoramiques doivent rester lisibles en mouvement. Consigne profil, résolution et coût de la passe étudiée.

Associe `evoria-lighting-atmosphere` pour traiter une cause lumineuse, `evoria-hdrp-rendering` pour les passes et `evoria-visual-quality-audit` pour le contrôle en mouvement. [Manuel HDRP](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@17.6/manual/index.html)
