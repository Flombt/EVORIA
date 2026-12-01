---
name: evoria-vegetation-engineering
description: >-
  Produire, peupler ou optimiser la végétation naturelle d’Evoria, du sol forestier à la canopée, avec matériaux de feuillage, vent, LOD et instanciation.
---

# Végétation des paysages

Pour les tissus, la transmission lumineuse et les états de surface de la végétation, appliquer le [standard commun de production des assets naturels](../../../docs/art/ASSET_PRODUCTION_STANDARD.md).

1. Pars des couches qui se lisent sur le parcours. Prévois canopée, jeunes arbres, arbustes, fougères et fleurs, couverture de sol, racines et bois mort. Place les plantes riveraines en fonction de la hauteur d’eau et de l’humidité. Fais varier silhouette, échelle, orientation et teinte dans des plages par espèce.
2. Construis d’abord un sujet de référence avec base, racines et ramification crédibles. Contrôle le feuillage dans des vues éclairées, en ombre et à contre-jour. Pour une source Blender à livrer, appliquer l’[aperçu commun](../evoria-advanced-lighting-engineering/references/blender-asset-preview.md) avec `PREVIEW_VEGETATION`. Choisis le mode de découpe, de transmission et de diffusion du modèle HDRP compatible. Harmonise géométrie et matériaux entre variantes et LOD.
3. Donne au vent un champ cohérent dans la vallée avec un mouvement ample lent et des rafales. Ancre les troncs à la base, retarde les branches et ajoute un mouvement secondaire plus rapide sur feuilles, herbes et fleurs. Vérifie que la déformation a une enveloppe compatible avec le culling et reste cohérente dans les ombres et au changement de LOD.
4. Évalue la distribution native du terrain ou des instances partagées avant un chemin spécialisé. Compare LOD maillés, imposteurs et billboards selon la silhouette, la vue au-dessus et la stabilité en mouvement. Mesure l’overdraw du cutout et le coût des ombres, de la géométrie et des instances sur une lisière représentative.

Pour les strates du peuplement, les matériaux, les cartes de vent et les comparaisons d’instanciation, suis le [guide de réalisation et de validation](references/production-and-validation.md). Pour construire une essence identifiable, travailler ses racines, définir ses microhabitats ou qualifier un arbre remarquable, ouvre [Arbres et écosystèmes forestiers](../evoria-advanced-tree-ecosystem-engineering/SKILL.md).

## Exemple et validation

Échantillonne le sous-bois humide à côté d’une clairière. Compare une marche au ras des fougères, un regard vers la canopée et une vue du belvédère. Repère les répétitions, les pieds flottants, les silhouettes qui changent brutalement et les ombres qui pompent. Accepte la densité après comparaison des vues immobiles, en déplacement et des temps de trame.

Associe `evoria-procedural-generation` pour le placement, `evoria-shaderlab-materials` et `evoria-hlsl-graphics` selon la surface et le vent, et `evoria-performance-engineering` pour les mesures. [LOD Group Unity](https://docs.unity.com/en-us/engine/6000.6/manual/analysis/graphics-performance-profiling/lod/lod-group/class-lodgroup)
