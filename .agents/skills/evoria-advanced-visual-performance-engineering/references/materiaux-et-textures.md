# Matériaux et textures réutilisables

## Choisir le coût qui contribue à l’image

Mutualiser matériaux et groupes strictement compatibles, en gardant les différences d’organe, d’état ou de milieu réellement visibles. Préserver pigmentation intrinsèque, rugosité, normales, transmission végétale, réfraction et absorption de l’eau. Les masques locaux et les paramètres d’instance conservent les variations physiques et artistiques. [Frontières des données](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#frontières-de-données)

Identifier les couches de shader répétées ou imperceptibles et comparer l’option procédurale au bake selon coût par pixel, mémoire et qualité. En végétation, limiter les cartes largement vides et les plans alpha superposés. Comparer à densité et cadrage équivalents l’overdraw, les silhouettes, la transmission, la couverture et les ombres d’une carte et d’une géométrie étroite. Garder les propriétés utiles dans les variantes rapprochées.

## Dimensionner les textures

Fixer la densité de texels selon taille métrique, point de vue le plus proche utile et projection. Partager les matières répétables de sol, écorce, roche et feuillage à la même échelle physique. Chercher les doublons certains et les ressources sans utilisateur. Conserver en optimisation non destructive la résolution, l’encodage et les espaces colorimétriques qui contribuent à la matière. Traiter toute approximation visible dans une mission distincte.

Pour une carte non compressée, estimer `largeur × hauteur × canaux × octets par canal`. Pour une chaîne 2D complète de mips sur une carte carrée, ajouter environ un tiers. Une RGBA8 de 1K, 2K, 4K ou 8K représente respectivement 4, 16, 64 ou 256 MiB sans mips. Quatre RGBA8 4K représentent 256 MiB sans mips. Additionner les cartes uniques, leurs tuiles, les copies nécessaires et les buffers temporaires dans le périmètre pertinent. Les allocations et la résidence dépendent du moteur, de la compression et des conversions. Le poids compressé sur disque et l’empaquetage dans un `.blend` renseignent le stockage et le transport.

Garder normales, masques et height en données linéaires, l’albédo dans l’espace attendu, et la précision de height utile à la microstructure. Regrouper les masques compatibles avec le shader en vérifiant les encodages. Donner aux atlas des marges adaptées aux mips. Pour une intégration Unity autorisée, vérifier format GPU par cible, canaux, résolution effective des mips et comportement du streaming, y compris les différences avec les atlas et arrays. [Canaux HDRP EVORIA](../../../../docs/art/ASSET_PRODUCTION_STANDARD.md#préparer-les-matériaux-et-leurs-réponses) · [Streaming de mips Unity 6.2](https://docs.unity3d.com/6000.2/Documentation/Manual/TextureStreaming.html)
