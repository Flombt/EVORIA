---
name: evoria-photorealistic-assets
description: >-
  Sélectionner, produire ou contrôler des modèles et textures photoréalistes pour Evoria selon leur licence, échelle, fidélité, LOD, import HDRP et budget.
---

# Assets photoréalistes

Pour préparer ou admettre un asset naturel, appliquer le [standard Model First](../../../docs/art/ASSET_PRODUCTION_STANDARD.md#model-first). En `MODEL_ONLY`, incorporer les textures et conserver les matériaux éditables dans le `.blend`. Appliquer le [standard d’aperçu Blender](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) à toute source .blend livrée.

1. Définis l’usage, les distances d’observation, la taille physique et le niveau de détail visible. Pour un asset tiers, vérifie la page exacte, la version, l’auteur, les obligations d’attribution et les droits sur les sources dans le dépôt. Poly Haven, ambientCG et Unity Asset Store sont des pistes dont les conditions sont à vérifier par ressource. Consigne les éléments de provenance au [registre des assets](../../../docs/ASSET_REGISTER.md).
2. Pour un scan ou une sculpture, contrôle silhouette, points de contact et zones d’ombre avant retopologie. Nettoie le maillage, prépare des UV et bake le relief vers la géométrie de jeu. Sépare couleur intrinsèque et éclairage capturé, puis vérifie les coutures, les normales et les cartes PBR dans la scène d’aperçu Blender. Si une intégration est demandée, vérifier aussi le rendu sous le ciel HDRP de la scène.
3. Compare la densité de texels à la distance minimale d’emploi. Choisis la résolution d’après la taille et la distance d’observation. Pour une qualification Unity demandée, contrôle la compression, les mips, les LOD et la mémoire des cartes importées. Relie la résolution à la lisibilité réelle. [Grille 1K–8K et contrôle d’admission](references/asset-acceptance.md)

## Exemple et validation

Pour un rocher de berge, vérifie au sol ses dimensions, le pivot, la jonction au terrain et la mousse. Compare le scan nettoyé et le modèle au même cadrage. Pour une qualification Player demandée, compare au besoin les résolutions 2K et 4K et inspecte le coût des LOD, l’import et les shaders HDRP. Identifie l’asset comme provisoire jusqu’à satisfaction des critères observés.

Associe `evoria-blender-pipeline` pour la géométrie et l’export, `evoria-shaderlab-materials` pour la réponse de surface et `evoria-github-versioning` si des binaires source entrent dans le dépôt. [Import des assets Unity](https://docs.unity.com/en-us/engine/6000.6/manual/assets-and-media)
